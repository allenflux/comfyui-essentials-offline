"""图像处理、批量拼接、缩放、切块、调色、直方图匹配与滤镜节点集合。

离线稳定性与防 OOM 核心改造：
1. 延迟导入 kornia、torchvision、PIL、comfy.model_management，确保零冷启动耗时且 CPU-only 容器安全加载。
2. 所有存在尺寸/批次/通道放大风险的节点均前置 `_offline_memory.check_allocation` 内存与显存预检，
   超预算时主动优雅拒绝，杜绝容器 OOM Killer。
3. 离线回退实现：
   - `ImageApplyLUT+`：未安装 `colour-science` 时使用内置 `_cube_lut.read_iridas_cube` 纯 NumPy 解析与三线性插值。
   - `ImageSmartSharpen+`：未安装 `cv2` 时自动回退到 `kornia.filters.bilateral_blur`。
   - `ImageHistogramMatch+`：移除推理期 `requires_grad=True` 显存泄漏；未安装 `skimage` 时回退到纯 NumPy 精确分位数匹配。
   - `ImageSeamCarving+`：`carve.py` 内置纯 NumPy 向量化回退，不依赖 `numba`。
4. 稳定性 bug 修复：
   - 修复 `ImageComposite+` 越界裁剪时的 3D/4D 切片越界崩溃并支持负坐标偏移。
   - 优化 `ImageBatchMultiple+` 单次 `torch.cat`、`ImageRandomTransform+` 避免整批 pre-repeat、
     `ImageCompositeFromMaskBatch+` 单通道 mask 缩放，显著降低峰值内存。
   - 修复 `ImageToDevice+` 无 CUDA 时调用 `torch.cuda.empty_cache()`、`ImagePreviewFromLatent+` `image=None` 崩溃、
     `ImageColorMatchAdobe+` 零方差除零、`NoiseFromImage+` 纯色图除零与 `noise_size==0` 崩溃。
"""

import math
import os
import random
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
import comfy.utils
import folder_paths
from nodes import MAX_RESOLUTION, SaveImage
from node_helpers import pillow

from .utils import max_, min_
from ._offline_memory import check_allocation, checked_mul, tensor_bytes


def _resolve_device(device_choice):
    """将节点的 device 选项解析为实际 torch.device（延迟导入 comfy.model_management）。"""
    import comfy.model_management

    if device_choice == "gpu":
        return comfy.model_management.get_torch_device()
    if device_choice == "auto":
        return comfy.model_management.intermediate_device()
    return torch.device("cpu")


"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    Image analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""


class ImageEnhanceDifference:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image1": ("IMAGE",),
                "image2": ("IMAGE",),
                "exponent": ("FLOAT", {"default": 0.75, "min": 0.00, "max": 1.00, "step": 0.05}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image analysis"

    def execute(self, image1, image2, exponent):
        check_allocation(tensor_bytes(image1) * 2, image1.device, "ImageEnhanceDifference+")
        if image1.shape[1:] != image2.shape[1:]:
            image2 = comfy.utils.common_upscale(
                image2.permute([0, 3, 1, 2]),
                image1.shape[2],
                image1.shape[1],
                upscale_method="bicubic",
                crop="center",
            ).permute([0, 2, 3, 1])

        diff_image = image1 - image2
        diff_image = torch.pow(diff_image, exponent)
        diff_image = torch.clamp(diff_image, 0, 1)
        return (diff_image,)


"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    Batch tools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""


class ImageBatchMultiple:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image_1": ("IMAGE",),
                "method": (["nearest-exact", "bilinear", "area", "bicubic", "lanczos"], {"default": "lanczos"}),
            },
            "optional": {
                "image_2": ("IMAGE",),
                "image_3": ("IMAGE",),
                "image_4": ("IMAGE",),
                "image_5": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image batch"

    def execute(self, image_1, method, image_2=None, image_3=None, image_4=None, image_5=None):
        extras = [img for img in (image_2, image_3, image_4, image_5) if img is not None]
        if not extras:
            return (image_1,)

        _, target_h, target_w, target_c = image_1.shape
        total_b = image_1.shape[0] + sum(img.shape[0] for img in extras)
        # 一次性预检全部图像缩放与拼接总内存，并用单次 torch.cat 避免原版 4 次重复拷贝
        est_bytes = checked_mul(total_b, target_h, target_w, target_c, image_1.element_size(), 2)
        check_allocation(est_bytes, image_1.device, "ImageBatchMultiple+")

        batches = [image_1]
        for img in extras:
            if image_1.shape[1:3] != img.shape[1:3]:
                img = comfy.utils.common_upscale(
                    img.movedim(-1, 1), target_w, target_h, method, "center"
                ).movedim(1, -1)
            if img.device != image_1.device:
                img = img.to(image_1.device)
            batches.append(img)

        return (torch.cat(batches, dim=0),)


class ImageExpandBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "size": ("INT", {"default": 16, "min": 1, "step": 1}),
                "method": (["expand", "repeat all", "repeat first", "repeat last"],),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image batch"

    def execute(self, image, size, method):
        orig_size = image.shape[0]
        if orig_size == size:
            return (image,)
        if size <= 1:
            return (image[:size],)

        # size 在 INPUT_TYPES 中无硬上限，必须在分配前预检目标批次内存防止瞬间 OOM
        est_bytes = checked_mul(size, *image.shape[1:], image.element_size())
        if "expand" not in method:
            est_bytes = int(est_bytes * 1.5)
        check_allocation(est_bytes, image.device, "ImageExpandBatch+")

        if "expand" in method:
            out = torch.empty([size] + list(image.shape)[1:], dtype=image.dtype, device=image.device)
            if size < orig_size:
                scale = (orig_size - 1) / (size - 1)
                for i in range(size):
                    out[i] = image[min(round(i * scale), orig_size - 1)]
            else:
                scale = orig_size / size
                for i in range(size):
                    out[i] = image[min(math.floor((i + 0.5) * scale), orig_size - 1)]
        elif "all" in method:
            out = image.repeat([math.ceil(size / orig_size)] + [1] * (len(image.shape) - 1))[:size]
        elif "first" in method:
            if size < orig_size:
                out = image[:size]
            else:
                out = torch.cat([image[:1].repeat(size - orig_size, 1, 1, 1), image], dim=0)
        elif "last" in method:
            if size < orig_size:
                out = image[:size]
            else:
                out = torch.cat((image, image[-1:].repeat((size - orig_size, 1, 1, 1))), dim=0)
        else:
            out = image

        return (out,)


class ImageFromBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "start": ("INT", {"default": 0, "min": 0, "step": 1}),
                "length": ("INT", {"default": -1, "min": -1, "step": 1}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image batch"

    def execute(self, image, start, length):
        if length < 0:
            length = image.shape[0]
        start = min(start, image.shape[0] - 1)
        length = min(image.shape[0] - start, length)
        return (image[start : start + length],)


class ImageListToBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    INPUT_IS_LIST = True
    CATEGORY = "essentials/image batch"

    def execute(self, image):
        if not image:
            raise ValueError("ImageListToBatch+ received an empty image list")

        target_h, target_w = image[0].shape[1:3]
        target_c = image[0].shape[3]
        total_b = sum(img.shape[0] for img in image)
        est_bytes = checked_mul(total_b, target_h, target_w, target_c, image[0].element_size(), 2)
        check_allocation(est_bytes, image[0].device, "ImageListToBatch+")

        out = []
        for img in image:
            if img.shape[1:3] != (target_h, target_w):
                img = comfy.utils.common_upscale(
                    img.permute([0, 3, 1, 2]), target_w, target_h, upscale_method="bicubic", crop="center"
                ).permute([0, 2, 3, 1])
            out.append(img)

        return (torch.cat(out, dim=0),)


class ImageBatchToList:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    OUTPUT_IS_LIST = (True,)
    FUNCTION = "execute"
    CATEGORY = "essentials/image batch"

    def execute(self, image):
        return ([image[i].unsqueeze(0) for i in range(image.shape[0])],)


"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    Image manipulation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""


class ImageCompositeFromMaskBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image_from": ("IMAGE",),
                "image_to": ("IMAGE",),
                "mask": ("MASK",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, image_from, image_to, mask):
        if mask.dim() == 2:
            mask = mask.unsqueeze(0)
        frames = mask.shape[0]
        _, h, w, c = image_from.shape

        # 预检帧对齐与混合输出所需内存
        est_bytes = checked_mul(frames, h, w, c, image_from.element_size(), 3)
        check_allocation(est_bytes, image_from.device, "ImageCompositeFromMaskBatch+")

        if h != image_to.shape[1] or w != image_to.shape[2]:
            image_to = comfy.utils.common_upscale(
                image_to.permute([0, 3, 1, 2]), w, h, upscale_method="bicubic", crop="center"
            ).permute([0, 2, 3, 1])

        if frames < image_from.shape[0]:
            image_from = image_from[:frames]
        elif frames > image_from.shape[0]:
            image_from = torch.cat(
                (image_from, image_from[-1].unsqueeze(0).repeat(frames - image_from.shape[0], 1, 1, 1)), dim=0
            )

        # 单通道缩放遮罩，再利用 broadcasting 混合，省去原版 3 通道 mask 复制的 3 倍内存
        if h != mask.shape[1] or w != mask.shape[2]:
            mask = comfy.utils.common_upscale(
                mask.unsqueeze(1), w, h, upscale_method="bicubic", crop="center"
            ).permute([0, 2, 3, 1])
        else:
            mask = mask.unsqueeze(3)

        mask = mask.to(image_from.device)
        image_to = image_to.to(image_from.device)
        out = mask * image_to + (1.0 - mask) * image_from
        return (out,)


class ImageComposite:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "destination": ("IMAGE",),
                "source": ("IMAGE",),
                "x": ("INT", {"default": 0, "min": -MAX_RESOLUTION, "max": MAX_RESOLUTION, "step": 1}),
                "y": ("INT", {"default": 0, "min": -MAX_RESOLUTION, "max": MAX_RESOLUTION, "step": 1}),
                "offset_x": ("INT", {"default": 0, "min": -MAX_RESOLUTION, "max": MAX_RESOLUTION, "step": 1}),
                "offset_y": ("INT", {"default": 0, "min": -MAX_RESOLUTION, "max": MAX_RESOLUTION, "step": 1}),
            },
            "optional": {
                "mask": ("MASK",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, destination, source, x, y, offset_x, offset_y, mask=None):
        batch = source.shape[0]
        dst_h, dst_w, dst_c = destination.shape[1], destination.shape[2], destination.shape[3]
        src_h, src_w = source.shape[1], source.shape[2]

        # 预检输出画布批次与遮罩所需内存
        est_bytes = checked_mul(batch, dst_h, dst_w, dst_c, destination.element_size(), 2) + checked_mul(
            batch, src_h, src_w, 4
        )
        check_allocation(est_bytes, destination.device, "ImageComposite+")

        if mask is None:
            mask = torch.ones((batch, src_h, src_w, 1), dtype=source.dtype, device=source.device)
        else:
            if mask.dim() == 2:
                mask = mask.unsqueeze(0)
            if mask.shape[1:3] != (src_h, src_w):
                mask = F.interpolate(
                    mask.unsqueeze(1), size=(src_h, src_w), mode="bicubic", align_corners=False
                ).permute([0, 2, 3, 1])
            else:
                mask = mask.unsqueeze(-1)
            if mask.shape[0] > batch:
                mask = mask[:batch]
            elif mask.shape[0] < batch:
                mask = torch.cat((mask, mask[-1:].repeat((batch - mask.shape[0], 1, 1, 1))), dim=0)
            mask = mask.to(destination.device)

        if destination.shape[0] > batch:
            destination = destination[:batch]
        elif destination.shape[0] < batch:
            destination = torch.cat(
                (destination, destination[-1:].repeat((batch - destination.shape[0], 1, 1, 1))), dim=0
            )

        if not isinstance(x, list):
            x = [x]
        if not isinstance(y, list):
            y = [y]
        if len(x) < batch:
            x = x + [x[-1]] * (batch - len(x))
        if len(y) < batch:
            y = y + [y[-1]] * (batch - len(y))

        x = [i + offset_x for i in x]
        y = [i + offset_y for i in y]

        source = source.to(destination.device)
        output = []
        for i in range(batch):
            d = destination[i].clone()
            s = source[i]
            m = mask[i]

            # 修复原版对 3D 张量使用 4D 切片的越界崩溃，同时正确支持负坐标与右侧/底部裁剪
            dx1 = max(0, x[i])
            dy1 = max(0, y[i])
            dx2 = min(dst_w, x[i] + src_w)
            dy2 = min(dst_h, y[i] + src_h)

            if dx1 < dx2 and dy1 < dy2:
                sx1 = dx1 - x[i]
                sy1 = dy1 - y[i]
                sx2 = sx1 + (dx2 - dx1)
                sy2 = sy1 + (dy2 - dy1)
                s_crop = s[sy1:sy2, sx1:sx2, :]
                m_crop = m[sy1:sy2, sx1:sx2, :]
                d[dy1:dy2, dx1:dx2, :] = s_crop * m_crop + d[dy1:dy2, dx1:dx2, :] * (1.0 - m_crop)

            output.append(d)

        return (torch.stack(output),)


class ImageResize:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "width": ("INT", {"default": 512, "min": 0, "max": MAX_RESOLUTION, "step": 1}),
                "height": ("INT", {"default": 512, "min": 0, "max": MAX_RESOLUTION, "step": 1}),
                "interpolation": (["nearest", "bilinear", "bicubic", "area", "nearest-exact", "lanczos"],),
                "method": (["stretch", "keep proportion", "fill / crop", "pad"],),
                "condition": (["always", "downscale if bigger", "upscale if smaller", "if bigger area", "if smaller area"],),
                "multiple_of": ("INT", {"default": 0, "min": 0, "max": 512, "step": 1}),
            }
        }

    RETURN_TYPES = ("IMAGE", "INT", "INT")
    RETURN_NAMES = ("IMAGE", "width", "height")
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(
        self,
        image,
        width,
        height,
        method="stretch",
        interpolation="nearest",
        condition="always",
        multiple_of=0,
        keep_proportion=False,
    ):
        b, oh, ow, c = image.shape
        x = y = x2 = y2 = 0
        pad_left = pad_right = pad_top = pad_bottom = 0

        if keep_proportion:
            method = "keep proportion"

        if multiple_of > 1:
            width = width - (width % multiple_of)
            height = height - (height % multiple_of)

        if method == "keep proportion" or method == "pad":
            if width == 0 and oh < height:
                width = MAX_RESOLUTION
            elif width == 0 and oh >= height:
                width = ow

            if height == 0 and ow < width:
                height = MAX_RESOLUTION
            elif height == 0 and ow >= width:
                height = oh

            ratio = min(width / ow, height / oh)
            new_width = max(1, round(ow * ratio))
            new_height = max(1, round(oh * ratio))

            if method == "pad":
                pad_left = max(0, (width - new_width) // 2)
                pad_right = max(0, width - new_width - pad_left)
                pad_top = max(0, (height - new_height) // 2)
                pad_bottom = max(0, height - new_height - pad_top)

            width = new_width
            height = new_height
        elif method.startswith("fill"):
            width = width if width > 0 else ow
            height = height if height > 0 else oh

            ratio = max(width / ow, height / oh)
            new_width = max(1, round(ow * ratio))
            new_height = max(1, round(oh * ratio))
            x = (new_width - width) // 2
            y = (new_height - height) // 2
            x2 = x + width
            y2 = y + height
            if x2 > new_width:
                x -= x2 - new_width
            if x < 0:
                x = 0
            if y2 > new_height:
                y -= y2 - new_height
            if y < 0:
                y = 0
            width = new_width
            height = new_height
        else:
            width = width if width > 0 else ow
            height = height if height > 0 else oh

        should_resize = (
            "always" in condition
            or ("downscale if bigger" == condition and (oh > height or ow > width))
            or ("upscale if smaller" == condition and (oh < height or ow < width))
            or ("bigger area" in condition and (oh * ow > height * width))
            or ("smaller area" in condition and (oh * ow < height * width))
        )

        if should_resize:
            padded_w = width + pad_left + pad_right
            padded_h = height + pad_top + pad_bottom
            # 在真正插值/pad 前预检目标张量内存，高分辨率放大超限时立即优雅拦截
            est_bytes = checked_mul(b, max(height, padded_h), max(width, padded_w), c, image.element_size(), 2)
            check_allocation(est_bytes, image.device, "ImageResize+")

            outputs = image.permute(0, 3, 1, 2)

            if interpolation == "lanczos":
                outputs = comfy.utils.lanczos(outputs, width, height)
            else:
                outputs = F.interpolate(outputs, size=(height, width), mode=interpolation)

            if method == "pad":
                if pad_left > 0 or pad_right > 0 or pad_top > 0 or pad_bottom > 0:
                    outputs = F.pad(outputs, (pad_left, pad_right, pad_top, pad_bottom), value=0)

            outputs = outputs.permute(0, 2, 3, 1)

            if method.startswith("fill"):
                if x > 0 or y > 0 or x2 > 0 or y2 > 0:
                    outputs = outputs[:, y:y2, x:x2, :]
        else:
            outputs = image

        if multiple_of > 1 and (outputs.shape[2] % multiple_of != 0 or outputs.shape[1] % multiple_of != 0):
            out_w = outputs.shape[2]
            out_h = outputs.shape[1]
            cx = (out_w % multiple_of) // 2
            cy = (out_h % multiple_of) // 2
            cx2 = out_w - ((out_w % multiple_of) - cx)
            cy2 = out_h - ((out_h % multiple_of) - cy)
            outputs = outputs[:, cy:cy2, cx:cx2, :]

        outputs = torch.clamp(outputs, 0, 1)
        return (outputs, outputs.shape[2], outputs.shape[1])


class ImageFlip:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "axis": (["x", "y", "xy"],),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, image, axis):
        check_allocation(tensor_bytes(image), image.device, "ImageFlip+")
        dim = ()
        if "y" in axis:
            dim += (1,)
        if "x" in axis:
            dim += (2,)
        return (torch.flip(image, dim),)


class ImageCrop:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "width": ("INT", {"default": 256, "min": 0, "max": MAX_RESOLUTION, "step": 8}),
                "height": ("INT", {"default": 256, "min": 0, "max": MAX_RESOLUTION, "step": 8}),
                "position": (
                    [
                        "top-left",
                        "top-center",
                        "top-right",
                        "right-center",
                        "bottom-right",
                        "bottom-center",
                        "bottom-left",
                        "left-center",
                        "center",
                    ],
                ),
                "x_offset": ("INT", {"default": 0, "min": -99999, "step": 1}),
                "y_offset": ("INT", {"default": 0, "min": -99999, "step": 1}),
            }
        }

    RETURN_TYPES = ("IMAGE", "INT", "INT")
    RETURN_NAMES = ("IMAGE", "x", "y")
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, image, width, height, position, x_offset, y_offset):
        _, oh, ow, _ = image.shape
        width = max(1, min(ow, width)) if width > 0 else ow
        height = max(1, min(oh, height)) if height > 0 else oh

        x = 0
        y = 0
        if "center" in position:
            x = round((ow - width) / 2)
            y = round((oh - height) / 2)
        if "top" in position:
            y = 0
        if "bottom" in position:
            y = oh - height
        if "left" in position:
            x = 0
        if "right" in position:
            x = ow - width

        x += x_offset
        y += y_offset

        x2 = min(ow, x + width)
        y2 = min(oh, y + height)
        x = max(0, min(x, ow - 1))
        y = max(0, min(y, oh - 1))
        x2 = max(x + 1, x2)
        y2 = max(y + 1, y2)

        return (image[:, y:y2, x:x2, :], x, y)


class ImageTile:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "rows": ("INT", {"default": 2, "min": 1, "max": 256, "step": 1}),
                "cols": ("INT", {"default": 2, "min": 1, "max": 256, "step": 1}),
                "overlap": ("FLOAT", {"default": 0, "min": 0, "max": 0.5, "step": 0.01}),
                "overlap_x": ("INT", {"default": 0, "min": 0, "max": MAX_RESOLUTION // 2, "step": 1}),
                "overlap_y": ("INT", {"default": 0, "min": 0, "max": MAX_RESOLUTION // 2, "step": 1}),
            }
        }

    RETURN_TYPES = ("IMAGE", "INT", "INT", "INT", "INT")
    RETURN_NAMES = ("IMAGE", "tile_width", "tile_height", "overlap_x", "overlap_y")
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, image, rows, cols, overlap, overlap_x, overlap_y):
        b, h, w, c = image.shape
        tile_h = h // rows
        tile_w = w // cols
        if tile_h <= 0 or tile_w <= 0:
            raise ValueError(f"ImageTile+: image size ({w}x{h}) is smaller than grid ({cols}x{rows})")

        h = tile_h * rows
        w = tile_w * cols
        overlap_h = min(tile_h // 2, int(tile_h * overlap) + overlap_y)
        overlap_w = min(tile_w // 2, int(tile_w * overlap) + overlap_x)

        if rows == 1:
            overlap_h = 0
        if cols == 1:
            overlap_w = 0

        # 预检所有切块拼接后的总内存（rows * cols 最高可达 65536）
        est_bytes = checked_mul(b, rows, cols, tile_h + overlap_h, tile_w + overlap_w, c, image.element_size(), 2)
        check_allocation(est_bytes, image.device, "ImageTile+")

        tiles = []
        for i in range(rows):
            for j in range(cols):
                y1 = i * tile_h
                x1 = j * tile_w
                if i > 0:
                    y1 -= overlap_h
                if j > 0:
                    x1 -= overlap_w
                y2 = y1 + tile_h + overlap_h
                x2 = x1 + tile_w + overlap_w
                if y2 > h:
                    y2 = h
                    y1 = y2 - tile_h - overlap_h
                if x2 > w:
                    x2 = w
                    x1 = x2 - tile_w - overlap_w
                tiles.append(image[:, y1:y2, x1:x2, :])

        tiles = torch.cat(tiles, dim=0)
        return (tiles, tile_w + overlap_w, tile_h + overlap_h, overlap_w, overlap_h)


class ImageUntile:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "tiles": ("IMAGE",),
                "overlap_x": ("INT", {"default": 0, "min": 0, "max": MAX_RESOLUTION // 2, "step": 1}),
                "overlap_y": ("INT", {"default": 0, "min": 0, "max": MAX_RESOLUTION // 2, "step": 1}),
                "rows": ("INT", {"default": 2, "min": 1, "max": 256, "step": 1}),
                "cols": ("INT", {"default": 2, "min": 1, "max": 256, "step": 1}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, tiles, overlap_x, overlap_y, rows, cols):
        tile_h, tile_w = tiles.shape[1:3]
        tile_h -= overlap_y
        tile_w -= overlap_x
        if tile_h <= 0 or tile_w <= 0:
            raise ValueError("ImageUntile+: overlap must be smaller than tile dimensions")
        if tiles.shape[0] < rows * cols:
            raise ValueError(f"ImageUntile+: expected at least {rows * cols} tiles, got {tiles.shape[0]}")

        out_w = cols * tile_w
        out_h = rows * tile_h
        c = tiles.shape[3]
        # 预检重组大图及羽化遮罩所需内存
        est_bytes = checked_mul(out_h, out_w, c, tiles.element_size()) + checked_mul(
            tile_h + overlap_y, tile_w + overlap_x, c, tiles.element_size(), 2
        )
        check_allocation(est_bytes, tiles.device, "ImageUntile+")

        out = torch.zeros((1, out_h, out_w, c), device=tiles.device, dtype=tiles.dtype)

        for i in range(rows):
            for j in range(cols):
                y1 = i * tile_h
                x1 = j * tile_w
                if i > 0:
                    y1 -= overlap_y
                if j > 0:
                    x1 -= overlap_x
                y2 = y1 + tile_h + overlap_y
                x2 = x1 + tile_w + overlap_x
                if y2 > out_h:
                    y2 = out_h
                    y1 = y2 - tile_h - overlap_y
                if x2 > out_w:
                    x2 = out_w
                    x1 = x2 - tile_w - overlap_x

                mask = torch.ones((1, tile_h + overlap_y, tile_w + overlap_x), device=tiles.device, dtype=tiles.dtype)
                if i > 0 and overlap_y > 0:
                    mask[:, :overlap_y, :] *= torch.linspace(
                        0, 1, overlap_y, device=tiles.device, dtype=tiles.dtype
                    ).unsqueeze(1)
                if j > 0 and overlap_x > 0:
                    mask[:, :, :overlap_x] *= torch.linspace(
                        0, 1, overlap_x, device=tiles.device, dtype=tiles.dtype
                    ).unsqueeze(0)

                mask = mask.unsqueeze(-1)
                tile = tiles[i * cols + j] * mask
                out[:, y1:y2, x1:x2, :] = out[:, y1:y2, x1:x2, :] * (1.0 - mask) + tile

        return (out,)


class ImageSeamCarving:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "width": ("INT", {"default": 512, "min": 1, "max": MAX_RESOLUTION, "step": 1}),
                "height": ("INT", {"default": 512, "min": 1, "max": MAX_RESOLUTION, "step": 1}),
                "energy": (["backward", "forward"],),
                "order": (["width-first", "height-first"],),
            },
            "optional": {
                "keep_mask": ("MASK",),
                "drop_mask": ("MASK",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    CATEGORY = "essentials/image manipulation"
    FUNCTION = "execute"

    def execute(self, image, width, height, energy, order, keep_mask=None, drop_mask=None):
        import torchvision.transforms.v2 as T
        from .carve import seam_carving

        b, h, w, c = image.shape
        max_h = max(h, height)
        max_w = max(w, width)
        # 预检输出图像批次与 DP 能量/父指针矩阵内存
        est_bytes = checked_mul(b, height, width, c, 4) + checked_mul(max_h, max_w, 4, 6)
        check_allocation(est_bytes, torch.device("cpu"), "ImageSeamCarving+")

        img = image.detach().cpu().permute([0, 3, 1, 2])

        if keep_mask is not None:
            if keep_mask.dim() == 2:
                keep_mask = keep_mask.unsqueeze(0)
            keep_mask = keep_mask.detach().cpu().unsqueeze(1)
            if keep_mask.shape[2] != img.shape[2] or keep_mask.shape[3] != img.shape[3]:
                keep_mask = F.interpolate(keep_mask, size=(img.shape[2], img.shape[3]), mode="bilinear", align_corners=False)

        if drop_mask is not None:
            if drop_mask.dim() == 2:
                drop_mask = drop_mask.unsqueeze(0)
            drop_mask = drop_mask.detach().cpu().unsqueeze(1)
            if drop_mask.shape[2] != img.shape[2] or drop_mask.shape[3] != img.shape[3]:
                drop_mask = F.interpolate(drop_mask, size=(img.shape[2], img.shape[3]), mode="bilinear", align_corners=False)

        out = []
        for i in range(img.shape[0]):
            km = T.ToPILImage()(keep_mask[min(i, keep_mask.shape[0] - 1)]) if keep_mask is not None else None
            dm = T.ToPILImage()(drop_mask[min(i, drop_mask.shape[0] - 1)]) if drop_mask is not None else None
            resized = seam_carving(
                T.ToPILImage()(img[i]),
                size=(width, height),
                energy_mode=energy,
                order=order,
                keep_mask=km,
                drop_mask=dm,
            )
            out.append(T.ToTensor()(resized))

        out = torch.stack(out).permute([0, 2, 3, 1])
        return (out,)


class ImageRandomTransform:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFFFFFFFFFF}),
                "repeat": ("INT", {"default": 1, "min": 1, "max": 256, "step": 1}),
                "variation": ("FLOAT", {"default": 0.1, "min": 0.0, "max": 1.0, "step": 0.05}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, image, seed, repeat, variation):
        import torchvision.transforms.v2 as T

        b, h, w, c = image.shape
        # 预检 repeat 倍扩增后批次内存，并省去原版提前 repeat 一份完整输入的冗余拷贝
        est_bytes = checked_mul(b, repeat, h, w, c, image.element_size(), 2)
        check_allocation(est_bytes, image.device, "ImageRandomTransform+")

        src = image.permute([0, 3, 1, 2])
        distortion = 0.2 * variation
        rotation = 5 * variation
        brightness = 0.5 * variation
        contrast = 0.5 * variation
        saturation = 0.5 * variation
        hue = 0.2 * variation
        scale = 0.5 * variation

        torch.manual_seed(seed)

        transforms = T.Compose(
            [
                T.RandomPerspective(distortion_scale=distortion, p=0.5),
                T.RandomRotation(degrees=rotation, interpolation=T.InterpolationMode.BILINEAR, expand=True),
                T.ColorJitter(brightness=brightness, contrast=contrast, saturation=saturation, hue=(-hue, hue)),
                T.RandomHorizontalFlip(p=0.5),
                T.RandomResizedCrop(
                    (h, w),
                    scale=(max(0.01, 1 - scale), 1 + scale),
                    ratio=(w / h, w / h),
                    interpolation=T.InterpolationMode.BICUBIC,
                ),
            ]
        )

        out = []
        for _ in range(repeat):
            for img_i in src:
                out.append(transforms(img_i.unsqueeze(0)))

        out = torch.cat(out, dim=0).permute([0, 2, 3, 1]).clamp(0, 1)
        return (out,)


class RemBGSession:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "model": (
                    [
                        "u2net: general purpose",
                        "u2netp: lightweight general purpose",
                        "u2net_human_seg: human segmentation",
                        "u2net_cloth_seg: cloths Parsing",
                        "silueta: very small u2net",
                        "isnet-general-use: general purpose",
                        "isnet-anime: anime illustrations",
                        "sam: general purpose",
                    ],
                ),
                "providers": (["CPU", "CUDA", "ROCM", "DirectML", "OpenVINO", "CoreML", "Tensorrt", "Azure"],),
            },
        }

    RETURN_TYPES = ("REMBG_SESSION",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, model, providers):
        try:
            from rembg import new_session, remove
        except ImportError as exc:
            raise RuntimeError(
                "RemBGSession+ requires optional package 'rembg' (and offline u2net/isnet ONNX weights under U2NET_HOME)."
            ) from exc

        model_name = model.split(":")[0]

        class Session:
            def __init__(self, m_name, prov):
                self.session = new_session(m_name, providers=[prov + "ExecutionProvider"])

            def process(self, image):
                return remove(image, session=self.session)

        return (Session(model_name, providers),)


class TransparentBGSession:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mode": (["base", "fast", "base-nightly"],),
                "use_jit": ("BOOLEAN", {"default": True}),
            },
        }

    RETURN_TYPES = ("REMBG_SESSION",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, mode, use_jit):
        try:
            from transparent_background import Remover
        except ImportError as exc:
            raise RuntimeError(
                "TransparentBGSession+ requires optional package 'transparent_background' and local InSPyReNet weights."
            ) from exc

        class Session:
            def __init__(self, m, jit_flag):
                self.session = Remover(mode=m, jit=jit_flag)

            def process(self, image):
                return self.session.process(image)

        return (Session(mode, use_jit),)


class ImageRemoveBackground:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "rembg_session": ("REMBG_SESSION",),
                "image": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("IMAGE", "MASK")
    FUNCTION = "execute"
    CATEGORY = "essentials/image manipulation"

    def execute(self, rembg_session, image):
        import torchvision.transforms.v2 as T

        check_allocation(tensor_bytes(image) * 2, torch.device("cpu"), "ImageRemoveBackground+")

        imgs = image.detach().cpu().permute([0, 3, 1, 2])
        output = []
        for img in imgs:
            pil_img = T.ToPILImage()(img)
            pil_img = rembg_session.process(pil_img)
            output.append(T.ToTensor()(pil_img))

        output = torch.stack(output, dim=0).permute([0, 2, 3, 1])
        mask = output[:, :, :, 3] if output.shape[3] == 4 else torch.ones_like(output[:, :, :, 0])
        return (output, mask)


"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    Image processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""


class ImageDesaturate:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "factor": ("FLOAT", {"default": 1.00, "min": 0.00, "max": 1.00, "step": 0.05}),
                "method": (["luminance (Rec.709)", "luminance (Rec.601)", "average", "lightness"],),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def execute(self, image, factor, method):
        check_allocation(tensor_bytes(image) * 2, image.device, "ImageDesaturate+")

        if method == "luminance (Rec.709)":
            grayscale = 0.2126 * image[..., 0] + 0.7152 * image[..., 1] + 0.0722 * image[..., 2]
        elif method == "luminance (Rec.601)":
            grayscale = 0.299 * image[..., 0] + 0.587 * image[..., 1] + 0.114 * image[..., 2]
        elif method == "average":
            grayscale = image.mean(dim=3)
        else:
            grayscale = (torch.max(image, dim=3)[0] + torch.min(image, dim=3)[0]) / 2

        grayscale = (1.0 - factor) * image + factor * grayscale.unsqueeze(-1)
        return (torch.clamp(grayscale, 0, 1),)


class PixelOEPixelize:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "downscale_mode": (["contrast", "bicubic", "nearest", "center", "k-centroid"],),
                "target_size": ("INT", {"default": 128, "min": 0, "max": MAX_RESOLUTION, "step": 8}),
                "patch_size": ("INT", {"default": 16, "min": 4, "max": 32, "step": 2}),
                "thickness": ("INT", {"default": 2, "min": 1, "max": 16, "step": 1}),
                "color_matching": ("BOOLEAN", {"default": True}),
                "upscale": ("BOOLEAN", {"default": True}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def execute(self, image, downscale_mode, target_size, patch_size, thickness, color_matching, upscale):
        import torchvision.transforms.v2 as T

        try:
            from pixeloe.pixelize import pixelize
        except ImportError as exc:
            raise RuntimeError("PixelOEPixelize+ requires optional package 'pixeloe'.") from exc

        check_allocation(tensor_bytes(image) * 2, torch.device("cpu"), "PixelOEPixelize+")

        img_np = image.detach().mul(255).clamp(0, 255).byte().cpu().numpy()
        output = []
        for img in img_np:
            res = pixelize(
                img,
                mode=downscale_mode,
                target_size=target_size,
                patch_size=patch_size,
                thickness=thickness,
                contrast=1.0,
                saturation=1.0,
                color_matching=color_matching,
                no_upscale=not upscale,
            )
            output.append(T.ToTensor()(res))

        return (torch.stack(output, dim=0).permute([0, 2, 3, 1]),)


class ImagePosterize:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "threshold": ("FLOAT", {"default": 0.50, "min": 0.00, "max": 1.00, "step": 0.05}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def execute(self, image, threshold):
        check_allocation(tensor_bytes(image) * 2, image.device, "ImagePosterize+")
        out = image.mean(dim=3, keepdim=True)
        out = (out > threshold).float().repeat(1, 1, 1, 3)
        return (out,)


# 源自 https://github.com/yoonsikp/pycubelut/blob/master/pycubelut.py (MIT license)
class ImageApplyLUT:
    @classmethod
    def INPUT_TYPES(s):
        # 排序保证跨 PYTHONHASHSEED 下 /object_info schema 一致
        return {
            "required": {
                "image": ("IMAGE",),
                "lut_file": (sorted(folder_paths.get_filename_list("luts")),),
                "gamma_correction": ("BOOLEAN", {"default": True}),
                "clip_values": ("BOOLEAN", {"default": True}),
                "strength": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.1}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def execute(self, image, lut_file, gamma_correction, clip_values, strength):
        lut_file_path = folder_paths.get_full_path("luts", lut_file)
        if not lut_file_path or not Path(lut_file_path).exists():
            print(f"Could not find LUT file: {lut_file_path}")
            return (image,)

        check_allocation(tensor_bytes(image) * 2, torch.device("cpu"), "ImageApplyLUT+")

        # 优先兼容已安装的 colour-science；离线精简环境自动回退到内置纯 NumPy 解析器
        try:
            from colour.io.luts.iridas_cube import read_LUT_IridasCube

            lut = read_LUT_IridasCube(lut_file_path)
        except ImportError:
            from ._cube_lut import read_iridas_cube

            lut = read_iridas_cube(lut_file_path)

        device = image.device
        lut.name = lut_file

        if clip_values:
            if lut.domain[0].max() == lut.domain[0].min() and lut.domain[1].max() == lut.domain[1].min():
                lut.table = np.clip(lut.table, lut.domain[0, 0], lut.domain[1, 0])
            elif len(lut.table.shape) == 2:  # 3x1D
                for dim in range(3):
                    lut.table[:, dim] = np.clip(lut.table[:, dim], lut.domain[0, dim], lut.domain[1, dim])
            else:  # 3D
                for dim in range(3):
                    lut.table[:, :, :, dim] = np.clip(lut.table[:, :, :, dim], lut.domain[0, dim], lut.domain[1, dim])

        is_non_default_domain = not np.array_equal(lut.domain, np.array([[0.0, 0.0, 0.0], [1.0, 1.0, 1.0]]))
        dom_scale = (lut.domain[1] - lut.domain[0]) if is_non_default_domain else None

        out = []
        for img in image:
            lut_img = img.detach().cpu().numpy().astype(np.float32, copy=True)

            if is_non_default_domain:
                lut_img = lut_img * dom_scale + lut.domain[0]
            if gamma_correction:
                lut_img = np.clip(lut_img, 0.0, None) ** (1.0 / 2.2)
            lut_img = lut.apply(lut_img)
            if gamma_correction:
                lut_img = np.clip(lut_img, 0.0, None) ** 2.2
            if is_non_default_domain:
                lut_img = (lut_img - lut.domain[0]) / dom_scale

            lut_tensor = torch.from_numpy(np.asarray(lut_img, dtype=np.float32)).to(device)
            if strength < 1.0:
                lut_tensor = strength * lut_tensor + (1.0 - strength) * img
            out.append(lut_tensor)

        return (torch.stack(out),)


# 源自 https://github.com/Jamy-L/Pytorch-Contrast-Adaptive-Sharpening/
class ImageCAS:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "amount": ("FLOAT", {"default": 0.8, "min": 0, "max": 1, "step": 0.05}),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    CATEGORY = "essentials/image processing"
    FUNCTION = "execute"

    def execute(self, image, amount):
        check_allocation(tensor_bytes(image) * 4, image.device, "ImageCASharpening+")

        epsilon = 1e-5
        img = F.pad(image.permute([0, 3, 1, 2]), pad=(1, 1, 1, 1))

        a = img[..., :-2, :-2]
        b = img[..., :-2, 1:-1]
        c = img[..., :-2, 2:]
        d = img[..., 1:-1, :-2]
        e = img[..., 1:-1, 1:-1]
        f = img[..., 1:-1, 2:]
        g = img[..., 2:, :-2]
        h = img[..., 2:, 1:-1]
        i = img[..., 2:, 2:]

        cross = (b, d, e, f, h)
        mn = min_(cross)
        mx = max_(cross)

        diag = (a, c, g, i)
        mn2 = min_(diag)
        mx2 = max_(diag)
        mx = mx + mx2
        mn = mn + mn2

        inv_mx = torch.reciprocal(mx + epsilon)
        amp = inv_mx * torch.minimum(mn, (2 - mx))

        amp = torch.sqrt(amp.clamp(min=0))
        w = -amp * (amount * (1 / 5 - 1 / 8) + 1 / 8)
        div = torch.reciprocal(1 + 4 * w)

        output = ((b + d + f + h) * w + e) * div
        output = output.clamp(0, 1).permute([0, 2, 3, 1])
        return (output,)


class ImageSmartSharpen:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "noise_radius": ("INT", {"default": 7, "min": 1, "max": 25, "step": 1}),
                "preserve_edges": ("FLOAT", {"default": 0.75, "min": 0.0, "max": 1.0, "step": 0.05}),
                "sharpen": ("FLOAT", {"default": 5.0, "min": 0.0, "max": 25.0, "step": 0.5}),
                "ratio": ("FLOAT", {"default": 0.5, "min": 0.0, "max": 1.0, "step": 0.1}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    CATEGORY = "essentials/image processing"
    FUNCTION = "execute"

    def execute(self, image, noise_radius, preserve_edges, sharpen, ratio):
        import kornia

        try:
            import cv2
        except ImportError:
            cv2 = None

        check_allocation(tensor_bytes(image) * 3, image.device, "ImageSmartSharpen+")

        output = []
        sigma_color = max(1.0 - preserve_edges, 0.05) if preserve_edges > 0 else 1e-4

        for img in image:
            if noise_radius > 1:
                sigma = 0.3 * ((noise_radius - 1) * 0.5 - 1) + 0.8
                if cv2 is not None:
                    blurred_np = cv2.bilateralFilter(img.detach().cpu().numpy(), noise_radius, sigma_color, sigma)
                    blurred = torch.from_numpy(blurred_np).to(img.device)
                else:
                    # 离线无 cv2 时自动使用基础镜像自带的 kornia 双边滤波
                    k = noise_radius if noise_radius % 2 == 1 else noise_radius + 1
                    blurred = (
                        kornia.filters.bilateral_blur(
                            img.permute(2, 0, 1).unsqueeze(0),
                            (k, k),
                            float(sigma_color),
                            (float(sigma), float(sigma)),
                        )
                        .squeeze(0)
                        .permute(1, 2, 0)
                    )
            else:
                blurred = img

            if sharpen > 0:
                sharpened = kornia.enhance.sharpness(img.permute(2, 0, 1), sharpen).permute(1, 2, 0)
            else:
                sharpened = img

            mixed = torch.clamp(ratio * sharpened + (1.0 - ratio) * blurred, 0, 1)
            output.append(mixed)

        return (torch.stack(output),)


class ExtractKeyframes:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "threshold": ("FLOAT", {"default": 0.85, "min": 0.00, "max": 1.00, "step": 0.01}),
            }
        }

    RETURN_TYPES = ("IMAGE", "STRING")
    RETURN_NAMES = ("KEYFRAMES", "indexes")
    FUNCTION = "execute"
    CATEGORY = "essentials"

    def execute(self, image, threshold):
        window_size = 2
        variations = torch.sum(torch.abs(image[1:] - image[:-1]), dim=[1, 2, 3])
        threshold_val = torch.quantile(variations.float(), threshold).item()

        keyframes = []
        for i in range(image.shape[0] - window_size + 1):
            window = image[i : i + window_size]
            variation = torch.sum(torch.abs(window[-1] - window[0])).item()
            if variation > threshold_val:
                keyframes.append(i + window_size - 1)

        return (image[keyframes], ",".join(map(str, keyframes)))


class ImageColorMatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "reference": ("IMAGE",),
                "color_space": (["LAB", "YCbCr", "RGB", "LUV", "YUV", "XYZ"],),
                "factor": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.05}),
                "device": (["auto", "cpu", "gpu"],),
                "batch_size": ("INT", {"default": 0, "min": 0, "max": 1024, "step": 1}),
            },
            "optional": {
                "reference_mask": ("MASK",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def execute(self, image, reference, color_space, factor, device, batch_size, reference_mask=None):
        import comfy.model_management
        import kornia

        target_device = _resolve_device(device)
        out_device = comfy.model_management.intermediate_device()

        if batch_size == 0 or batch_size > image.shape[0]:
            batch_size = image.shape[0]

        # 预检单块色彩空间转换工作集与最终汇总输出
        chunk_bytes = checked_mul(batch_size, *image.shape[1:], image.element_size(), 3) + tensor_bytes(reference) * 2
        check_allocation(chunk_bytes, target_device, "ImageColorMatch+ work")
        check_allocation(tensor_bytes(image), out_device, "ImageColorMatch+ output")

        image_nchw = image.permute([0, 3, 1, 2])
        reference_nchw = reference.permute([0, 3, 1, 2]).to(target_device)

        if reference_mask is not None:
            assert reference_mask.ndim == 3, f"Expected reference_mask to have 3 dimensions, but got {reference_mask.ndim}"
            assert (
                reference_mask.shape[0] == reference_nchw.shape[0]
            ), f"Frame count mismatch: reference_mask has {reference_mask.shape[0]} frames, but reference has {reference_nchw.shape[0]}"
            reference_mask = (reference_mask.unsqueeze(1).to(target_device) > 0.5).float()
            if reference_mask.shape[2:] != reference_nchw.shape[2:]:
                reference_mask = comfy.utils.common_upscale(
                    reference_mask,
                    reference_nchw.shape[3],
                    reference_nchw.shape[2],
                    upscale_method="bicubic",
                    crop="center",
                )

        if color_space == "LAB":
            reference_nchw = kornia.color.rgb_to_lab(reference_nchw)
        elif color_space == "YCbCr":
            reference_nchw = kornia.color.rgb_to_ycbcr(reference_nchw)
        elif color_space == "LUV":
            reference_nchw = kornia.color.rgb_to_luv(reference_nchw)
        elif color_space == "YUV":
            reference_nchw = kornia.color.rgb_to_yuv(reference_nchw)
        elif color_space == "XYZ":
            reference_nchw = kornia.color.rgb_to_xyz(reference_nchw)

        reference_mean, reference_std = self.compute_mean_std(reference_nchw, reference_mask)

        output = []
        for chunk in torch.split(image_nchw, batch_size, dim=0):
            chunk = chunk.to(target_device)
            if color_space == "LAB":
                chunk_cs = kornia.color.rgb_to_lab(chunk)
            elif color_space == "YCbCr":
                chunk_cs = kornia.color.rgb_to_ycbcr(chunk)
            elif color_space == "LUV":
                chunk_cs = kornia.color.rgb_to_luv(chunk)
            elif color_space == "YUV":
                chunk_cs = kornia.color.rgb_to_yuv(chunk)
            elif color_space == "XYZ":
                chunk_cs = kornia.color.rgb_to_xyz(chunk)
            else:
                chunk_cs = chunk

            image_mean, image_std = self.compute_mean_std(chunk_cs)
            matched = torch.nan_to_num((chunk_cs - image_mean) / image_std.clamp(min=1e-6)) * torch.nan_to_num(
                reference_std
            ) + reference_mean
            matched = factor * matched + (1.0 - factor) * chunk_cs

            if color_space == "LAB":
                matched = kornia.color.lab_to_rgb(matched)
            elif color_space == "YCbCr":
                matched = kornia.color.ycbcr_to_rgb(matched)
            elif color_space == "LUV":
                matched = kornia.color.luv_to_rgb(matched)
            elif color_space == "YUV":
                matched = kornia.color.yuv_to_rgb(matched)
            elif color_space == "XYZ":
                matched = kornia.color.xyz_to_rgb(matched)

            output.append(matched.permute([0, 2, 3, 1]).clamp(0, 1).to(out_device))

        return (torch.cat(output, dim=0),)

    def compute_mean_std(self, tensor, mask=None):
        if mask is not None:
            masked_tensor = tensor * mask
            mask_sum = torch.clamp(mask.sum(dim=[2, 3], keepdim=True), min=1e-6)
            mean = torch.nan_to_num(masked_tensor.sum(dim=[2, 3], keepdim=True) / mask_sum)
            std = torch.sqrt(
                torch.nan_to_num(((masked_tensor - mean) ** 2 * mask).sum(dim=[2, 3], keepdim=True) / mask_sum)
            )
        else:
            mean = tensor.mean(dim=[2, 3], keepdim=True)
            std = tensor.std(dim=[2, 3], keepdim=True)
        return mean, std


class ImageColorMatchAdobe(ImageColorMatch):
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "reference": ("IMAGE",),
                "color_space": (["RGB", "LAB"],),
                "luminance_factor": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 2.0, "step": 0.05}),
                "color_intensity_factor": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 2.0, "step": 0.05}),
                "fade_factor": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.05}),
                "neutralization_factor": ("FLOAT", {"default": 0.0, "min": 0.0, "max": 1.0, "step": 0.05}),
                "device": (["auto", "cpu", "gpu"],),
            },
            "optional": {
                "reference_mask": ("MASK",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def analyze_color_statistics(self, image, mask=None):
        import kornia

        l, a, b = kornia.color.rgb_to_lab(image).chunk(3, dim=1)
        if mask is not None:
            mask = F.interpolate(mask, size=image.shape[2:], mode="nearest")
            mask = (mask > 0.5).float()
            num_pixels = mask.sum().clamp(min=1e-6)
            mean_l = (l * mask).sum() / num_pixels
            mean_a = (a * mask).sum() / num_pixels
            mean_b = (b * mask).sum() / num_pixels
            std_l = torch.sqrt(((l - mean_l) ** 2 * mask).sum() / num_pixels)
            var_ab = ((a - mean_a) ** 2 + (b - mean_b) ** 2) * mask
            std_ab = torch.sqrt(var_ab.sum() / num_pixels)
        else:
            mean_l = l.mean()
            std_l = l.std()
            mean_a = a.mean()
            mean_b = b.mean()
            std_ab = torch.sqrt(a.var() + b.var())
        return mean_l, std_l, mean_a, mean_b, std_ab

    def apply_color_transformation(self, image, source_stats, dest_stats, L, C, N):
        import kornia

        l, a, b = kornia.color.rgb_to_lab(image).chunk(3, dim=1)
        src_mean_l, src_std_l, src_mean_a, src_mean_b, src_std_ab = source_stats
        dest_mean_l, dest_std_l, dest_mean_a, dest_mean_b, dest_std_ab = dest_stats

        # 防止纯色图方差为 0 产生 NaN/Inf
        l_new = (l - dest_mean_l) * (src_std_l / dest_std_l.clamp(min=1e-6)) * L + src_mean_l
        a = a - N * dest_mean_a
        b = b - N * dest_mean_b
        scale_ab = (src_std_ab / dest_std_ab.clamp(min=1e-6)) * C
        a_new = a * scale_ab
        b_new = b * scale_ab

        lab_new = torch.cat([l_new, a_new, b_new], dim=1)
        return kornia.color.lab_to_rgb(lab_new)

    def execute(
        self,
        image,
        reference,
        color_space,
        luminance_factor,
        color_intensity_factor,
        fade_factor,
        neutralization_factor,
        device,
        reference_mask=None,
    ):
        import comfy.model_management

        target_device = _resolve_device(device)
        check_allocation(
            tensor_bytes(image) * 4 + tensor_bytes(reference) * 2,
            target_device,
            "ImageColorMatchAdobe+",
        )

        image_t = image.permute(0, 3, 1, 2).to(target_device)
        reference_t = reference.permute(0, 3, 1, 2).to(target_device)

        if reference_mask is not None:
            if reference_mask.ndim == 2:
                reference_mask = reference_mask.unsqueeze(0).unsqueeze(0)
            elif reference_mask.ndim == 3:
                reference_mask = reference_mask.unsqueeze(1)
            reference_mask = reference_mask.to(target_device)

        source_stats = self.analyze_color_statistics(reference_t, reference_mask)
        dest_stats = self.analyze_color_statistics(image_t)

        transformed = self.apply_color_transformation(
            image_t,
            source_stats,
            dest_stats,
            luminance_factor,
            color_intensity_factor,
            neutralization_factor,
        )

        result = fade_factor * transformed + (1.0 - fade_factor) * image_t
        result = torch.nan_to_num(result).permute(0, 2, 3, 1).clamp(0, 1).to(comfy.model_management.intermediate_device())
        return (result,)


class ImageHistogramMatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "reference": ("IMAGE",),
                "method": (["pytorch", "skimage"],),
                "factor": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.05}),
                "device": (["auto", "cpu", "gpu"],),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image processing"

    def execute(self, image, reference, method, factor, device):
        import comfy.model_management

        target_device = _resolve_device(device)
        check_allocation(tensor_bytes(image) * 3 + tensor_bytes(reference), target_device, "ImageHistogramMatch+")

        if "pytorch" in method:
            from .histogram_matching import Histogram_Matching

            # 推理阶段严禁开启 requires_grad=True（原版会导致显存/内存暴涨数倍）
            with torch.no_grad():
                image_t = image.permute([0, 3, 1, 2]).to(target_device)
                reference_t = reference.permute([0, 3, 1, 2]).to(target_device)[0].unsqueeze(0)
                hm = Histogram_Matching(differentiable=True)
                out = [hm(img_i.unsqueeze(0), reference_t) for img_i in image_t]
                out = torch.cat(out, dim=0)
                out = factor * out + (1.0 - factor) * image_t
                out = out.permute([0, 2, 3, 1]).clamp(0, 1)
        else:
            try:
                from skimage.exposure import match_histograms

                matched_np = match_histograms(
                    image.detach().cpu().numpy(), reference.detach().cpu().numpy(), channel_axis=3
                )
            except ImportError:
                # 离线无 scikit-image 时使用内置纯 NumPy 精确 CDF 分位数匹配
                from .histogram_matching import match_histograms_numpy

                matched_np = match_histograms_numpy(
                    image.detach().cpu().numpy(), reference.detach().cpu().numpy(), channel_axis=3
                )
            out = torch.from_numpy(matched_np).to(target_device)
            out = (factor * out + (1.0 - factor) * image.to(target_device)).clamp(0, 1)

        return (out.to(comfy.model_management.intermediate_device()),)


"""
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    Utilities
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""


class ImageToDevice:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "device": (["auto", "cpu", "gpu"],),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image utils"

    def execute(self, image, device):
        target_device = _resolve_device(device)
        check_allocation(tensor_bytes(image), target_device, "ImageToDevice+")
        out = image.clone().to(target_device)
        # CPU-only 环境安全守卫：仅当 CUDA 可用时清理显存缓存
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        return (out,)


class GetImageSize:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("INT", "INT", "INT")
    RETURN_NAMES = ("width", "height", "count")
    FUNCTION = "execute"
    CATEGORY = "essentials/image utils"

    def execute(self, image):
        return (image.shape[2], image.shape[1], image.shape[0])


class ImageRemoveAlpha:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image utils"

    def execute(self, image):
        if image.shape[3] == 4:
            image = image[..., :3]
        return (image,)


class ImagePreviewFromLatent(SaveImage):
    def __init__(self):
        self.output_dir = folder_paths.get_temp_directory()
        self.type = "temp"
        self.prefix_append = "_temp_" + "".join(random.choice("abcdefghijklmnopqrstupvxyz") for _ in range(5))
        self.compress_level = 1

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "latent": ("LATENT",),
                "vae": ("VAE",),
                "tile_size": ("INT", {"default": 0, "min": 0, "max": 4096, "step": 64}),
            },
            "optional": {
                "image": (["none"], {"image_upload": False}),
            },
            "hidden": {
                "prompt": "PROMPT",
                "extra_pnginfo": "EXTRA_PNGINFO",
            },
        }

    RETURN_TYPES = ("IMAGE", "MASK", "INT", "INT")
    RETURN_NAMES = ("IMAGE", "MASK", "width", "height")
    FUNCTION = "execute"
    CATEGORY = "essentials/image utils"

    def execute(self, latent, vae, tile_size, prompt=None, extra_pnginfo=None, image=None, filename_prefix="ComfyUI"):
        from PIL import Image, ImageOps

        mask = torch.zeros((64, 64), dtype=torch.float32, device="cpu")
        if image and isinstance(image, str) and image.startswith("clipspace"):
            image_path = folder_paths.get_annotated_filepath(image)
            if not os.path.exists(image_path):
                raise ValueError("Clipspace image does not exist anymore, select 'none' in the image field.")

            img = pillow(Image.open, image_path)
            img = pillow(ImageOps.exif_transpose, img)
            if img.mode == "I":
                img = img.point(lambda i: i * (1 / 255))
            rgb = img.convert("RGB")
            arr = np.array(rgb).astype(np.float32) / 255.0
            image = torch.from_numpy(arr)[None,]
            if "A" in img.getbands():
                alpha = np.array(img.getchannel("A")).astype(np.float32) / 255.0
                mask = 1.0 - torch.from_numpy(alpha)
            ui = {
                "filename": os.path.basename(image_path),
                "subfolder": os.path.dirname(image_path),
                "type": "temp",
            }
        else:
            if tile_size > 0:
                tile_size = max(tile_size, 320)
                image = vae.decode_tiled(latent["samples"], tile_x=tile_size // 8, tile_y=tile_size // 8)
            else:
                image = vae.decode(latent["samples"])
            ui = self.save_images(image, filename_prefix, prompt, extra_pnginfo)

        return {**ui, "result": (image, mask, image.shape[2], image.shape[1])}


class NoiseFromImage:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "noise_strenght": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.01}),
                "noise_size": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.01}),
                "color_noise": ("FLOAT", {"default": 0.2, "min": 0.0, "max": 1.0, "step": 0.01}),
                "mask_strength": ("FLOAT", {"default": 0.5, "min": 0.0, "max": 1.0, "step": 0.01}),
                "mask_scale_diff": ("FLOAT", {"default": 0.0, "min": 0.0, "max": 1.0, "step": 0.01}),
                "mask_contrast": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 100.0, "step": 0.1}),
                "saturation": ("FLOAT", {"default": 2.0, "min": 0.0, "max": 100.0, "step": 0.1}),
                "contrast": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 100.0, "step": 0.1}),
                "blur": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 10.0, "step": 0.1}),
            },
            "optional": {
                "noise_mask": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "execute"
    CATEGORY = "essentials/image utils"

    def execute(
        self,
        image,
        noise_size,
        color_noise,
        mask_strength,
        mask_scale_diff,
        mask_contrast,
        noise_strenght,
        saturation,
        contrast,
        blur,
        noise_mask=None,
    ):
        import torchvision.transforms.v2 as T

        # 预检 fine_noise / coarse_noise / 遮罩与变形临时张量所需内存
        check_allocation(tensor_bytes(image) * 5, image.device, "NoiseFromImage+")

        torch.manual_seed(0)

        elastic_alpha = max(image.shape[1], image.shape[2])
        elastic_sigma = elastic_alpha / 400.0 * noise_size

        blur_size = int(6 * blur + 1)
        if blur_size % 2 == 0:
            blur_size += 1

        if noise_mask is None:
            noise_mask = image

        if mask_contrast != 1:
            noise_mask = T.ColorJitter(contrast=(mask_contrast, mask_contrast))(
                noise_mask.permute([0, 3, 1, 2])
            ).permute([0, 2, 3, 1])

        if noise_mask.shape[1:3] != image.shape[1:3]:
            noise_mask = F.interpolate(
                noise_mask.permute([0, 3, 1, 2]),
                size=(image.shape[1], image.shape[2]),
                mode="bicubic",
                align_corners=False,
            ).permute([0, 2, 3, 1])

        if noise_mask.shape[0] > image.shape[0]:
            noise_mask = noise_mask[: image.shape[0]]
        elif noise_mask.shape[0] < image.shape[0]:
            noise_mask = torch.cat(
                (noise_mask, noise_mask[-1:].repeat((image.shape[0] - noise_mask.shape[0], 1, 1, 1))), dim=0
            )

        noise_mask = noise_mask.mean(dim=3).unsqueeze(-1)

        imgs = image.clone().permute([0, 3, 1, 2])
        if color_noise > 0:
            noise_delta = torch.normal(torch.zeros_like(imgs), std=color_noise)
            # 避免纯色图 max==min 时除以 0 产生全 NaN
            span = (imgs.max() - imgs.min()).clamp(min=1e-6)
            noise_delta *= (imgs - imgs.min()) / span
            imgs = (imgs + noise_delta).clamp(0, 1)

        fine_noise = []
        for n in imgs:
            avg_color = n.mean(dim=[1, 2])
            if elastic_sigma > 0:
                tmp_noise = T.ElasticTransform(alpha=elastic_alpha, sigma=elastic_sigma, fill=avg_color.tolist())(n)
            else:
                tmp_noise = n
            if blur > 0:
                tmp_noise = T.GaussianBlur(blur_size, blur)(tmp_noise)
            tmp_noise = T.ColorJitter(contrast=(contrast, contrast), saturation=(saturation, saturation))(tmp_noise)
            fine_noise.append(tmp_noise)

        del imgs

        fine_noise = torch.stack(fine_noise, dim=0).permute([0, 2, 3, 1])

        mask_scale_diff = min(mask_scale_diff, 0.99)
        if mask_scale_diff > 0:
            coarse_noise = F.interpolate(
                fine_noise.permute([0, 3, 1, 2]), scale_factor=1.0 - mask_scale_diff, mode="area"
            )
            coarse_noise = F.interpolate(
                coarse_noise, size=(fine_noise.shape[1], fine_noise.shape[2]), mode="bilinear", align_corners=False
            ).permute([0, 2, 3, 1])
        else:
            coarse_noise = fine_noise

        output = (1.0 - noise_mask) * coarse_noise + noise_mask * fine_noise

        if mask_strength < 1:
            noise_mask = torch.nan_to_num(noise_mask.clamp(min=0).pow(mask_strength)).clamp(0, 1)
        output = noise_mask * output + (1.0 - noise_mask) * image

        output = (output * noise_strenght + image * (1.0 - noise_strenght)).clamp(0, 1)
        return (output,)


IMAGE_CLASS_MAPPINGS = {
    "ImageEnhanceDifference+": ImageEnhanceDifference,
    "ImageBatchMultiple+": ImageBatchMultiple,
    "ImageExpandBatch+": ImageExpandBatch,
    "ImageFromBatch+": ImageFromBatch,
    "ImageListToBatch+": ImageListToBatch,
    "ImageBatchToList+": ImageBatchToList,
    "ImageCompositeFromMaskBatch+": ImageCompositeFromMaskBatch,
    "ImageComposite+": ImageComposite,
    "ImageCrop+": ImageCrop,
    "ImageFlip+": ImageFlip,
    "ImageRandomTransform+": ImageRandomTransform,
    "ImageRemoveAlpha+": ImageRemoveAlpha,
    "ImageRemoveBackground+": ImageRemoveBackground,
    "ImageResize+": ImageResize,
    "ImageSeamCarving+": ImageSeamCarving,
    "ImageTile+": ImageTile,
    "ImageUntile+": ImageUntile,
    "RemBGSession+": RemBGSession,
    "TransparentBGSession+": TransparentBGSession,
    "ImageApplyLUT+": ImageApplyLUT,
    "ImageCASharpening+": ImageCAS,
    "ImageDesaturate+": ImageDesaturate,
    "PixelOEPixelize+": PixelOEPixelize,
    "ImagePosterize+": ImagePosterize,
    "ImageColorMatch+": ImageColorMatch,
    "ImageColorMatchAdobe+": ImageColorMatchAdobe,
    "ImageHistogramMatch+": ImageHistogramMatch,
    "ImageSmartSharpen+": ImageSmartSharpen,
    "GetImageSize+": GetImageSize,
    "ImageToDevice+": ImageToDevice,
    "ImagePreviewFromLatent+": ImagePreviewFromLatent,
    "NoiseFromImage+": NoiseFromImage,
}

IMAGE_NAME_MAPPINGS = {
    "ImageEnhanceDifference+": "🔧 Image Enhance Difference",
    "ImageBatchMultiple+": "🔧 Images Batch Multiple",
    "ImageExpandBatch+": "🔧 Image Expand Batch",
    "ImageFromBatch+": "🔧 Image From Batch",
    "ImageListToBatch+": "🔧 Image List To Batch",
    "ImageBatchToList+": "🔧 Image Batch To List",
    "ImageCompositeFromMaskBatch+": "🔧 Image Composite From Mask Batch",
    "ImageComposite+": "🔧 Image Composite",
    "ImageCrop+": "🔧 Image Crop",
    "ImageFlip+": "🔧 Image Flip",
    "ImageRandomTransform+": "🔧 Image Random Transform",
    "ImageRemoveAlpha+": "🔧 Image Remove Alpha",
    "ImageRemoveBackground+": "🔧 Image Remove Background",
    "ImageResize+": "🔧 Image Resize",
    "ImageSeamCarving+": "🔧 Image Seam Carving",
    "ImageTile+": "🔧 Image Tile",
    "ImageUntile+": "🔧 Image Untile",
    "RemBGSession+": "🔧 RemBG Session",
    "TransparentBGSession+": "🔧 InSPyReNet TransparentBG",
    "ImageApplyLUT+": "🔧 Image Apply LUT",
    "ImageCASharpening+": "🔧 Image Contrast Adaptive Sharpening",
    "ImageDesaturate+": "🔧 Image Desaturate",
    "PixelOEPixelize+": "🔧 Pixelize",
    "ImagePosterize+": "🔧 Image Posterize",
    "ImageColorMatch+": "🔧 Image Color Match",
    "ImageColorMatchAdobe+": "🔧 Image Color Match Adobe",
    "ImageHistogramMatch+": "🔧 Image Histogram Match",
    "ImageSmartSharpen+": "🔧 Image Smart Sharpen",
    "GetImageSize+": "🔧 Get Image Size",
    "ImageToDevice+": "🔧 Image To Device",
    "ImagePreviewFromLatent+": "🔧 Image Preview From Latent",
    "NoiseFromImage+": "🔧 Noise From Image",
}
