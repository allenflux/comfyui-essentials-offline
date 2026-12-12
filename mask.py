"""遮罩处理与批处理节点（MaskBlur+、MaskBatch+、MaskExpandBatch+、TransitionMask+ 等）。

离线稳定性与防 OOM 改造：
- 延迟导入 torchvision、scipy、PIL、comfy.model_management，消除冷启动开销并修复原版缺失 import comfy.model_management。
- `MaskExpandBatch+` 与 `MaskBatch+` 直接操作单通道遮罩，消除原版强行扩充到 3 通道 RGB 造成的 3 倍内存浪费，并前置 check_allocation。
- `TransitionMask+` 在分配所有转场帧前预检总内存，修复 `transition <= 1` 除零崩溃，并把 circle meshgrid 提到循环外预计算。
- 修复 `MaskBoundingBox+` 空全零遮罩崩溃以及 `MaskFromColor+` CUDA 设备不匹配崩溃。
"""

import math
import random
import numpy as np
import torch
import comfy.utils
import folder_paths
from nodes import SaveImage, MAX_RESOLUTION
from .utils import AnyType
from ._offline_memory import check_allocation, checked_mul, tensor_bytes

any = AnyType("*")


class MaskBlur:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "amount": ("INT", {"default": 6, "min": 0, "max": 256, "step": 1}),
                "device": (["auto", "cpu", "gpu"],),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, mask, amount, device):
        if amount == 0:
            return (mask,)

        import comfy.model_management
        import torchvision.transforms.v2 as T

        if device == "gpu":
            target_device = comfy.model_management.get_torch_device()
        elif device == "cpu":
            target_device = torch.device("cpu")
        else:
            target_device = mask.device

        # 预检目标设备高斯模糊输出与工作缓冲所需内存
        check_allocation(tensor_bytes(mask) * 2, target_device, "MaskBlur+")

        if device == "gpu":
            mask = mask.to(target_device)
        elif device == "cpu":
            mask = mask.to("cpu")

        if amount % 2 == 0:
            amount += 1

        if mask.dim() == 2:
            mask = mask.unsqueeze(0)

        mask = T.functional.gaussian_blur(mask.unsqueeze(1), amount).squeeze(1)

        if device in ("gpu", "cpu"):
            mask = mask.to(comfy.model_management.intermediate_device())

        return (mask,)


class MaskFlip:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "axis": (["x", "y", "xy"],),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, mask, axis):
        if mask.dim() == 2:
            mask = mask.unsqueeze(0)

        check_allocation(tensor_bytes(mask), mask.device, "MaskFlip+")
        dim = ()
        if "y" in axis:
            dim += (1,)
        if "x" in axis:
            dim += (2,)
        mask = torch.flip(mask, dims=dim)
        return (mask,)


class MaskPreview(SaveImage):
    def __init__(self):
        self.output_dir = folder_paths.get_temp_directory()
        self.type = "temp"
        self.prefix_append = "_temp_" + "".join(random.choice("abcdefghijklmnopqrstupvxyz") for _ in range(5))
        self.compress_level = 4

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {"mask": ("MASK",)},
            "hidden": {"prompt": "PROMPT", "extra_pnginfo": "EXTRA_PNGINFO"},
        }

    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, mask, filename_prefix="ComfyUI", prompt=None, extra_pnginfo=None):
        preview = mask.reshape((-1, 1, mask.shape[-2], mask.shape[-1])).movedim(1, -1).expand(-1, -1, -1, 3)
        return self.save_images(preview, filename_prefix, prompt, extra_pnginfo)


class MaskBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask1": ("MASK",),
                "mask2": ("MASK",),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask batch"

    def execute(self, mask1, mask2):
        if mask1.dim() == 2:
            mask1 = mask1.unsqueeze(0)
        if mask2.dim() == 2:
            mask2 = mask2.unsqueeze(0)

        h, w = mask1.shape[1], mask1.shape[2]
        total_b = mask1.shape[0] + mask2.shape[0]
        # 预检缩放 mask2 与合并后总遮罩的内存
        est_bytes = checked_mul(total_b, h, w, mask1.element_size(), 2)
        check_allocation(est_bytes, mask1.device, "MaskBatch+")

        if mask1.shape[1:] != mask2.shape[1:]:
            # 直接对单通道 (B, 1, H, W) 上采样，避免原版 expand(-1, 3, -1, -1) 的 3 倍内存浪费
            mask2 = comfy.utils.common_upscale(
                mask2.unsqueeze(1), w, h, upscale_method="bicubic", crop="center"
            ).squeeze(1)

        if mask2.device != mask1.device:
            mask2 = mask2.to(mask1.device)

        return (torch.cat((mask1, mask2), dim=0),)


class MaskExpandBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "size": ("INT", {"default": 16, "min": 1, "step": 1}),
                "method": (["expand", "repeat all", "repeat first", "repeat last"],),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask batch"

    def execute(self, mask, size, method):
        if mask.dim() == 2:
            mask = mask.unsqueeze(0)

        orig_size = mask.shape[0]
        if orig_size == size:
            return (mask,)
        if size <= 1:
            return (mask[:size],)

        # 直接在单通道 3D 遮罩上扩展，避免原版扩为 3 通道调用 ImageExpandBatch 造成 3 倍内存占用
        h, w = mask.shape[1], mask.shape[2]
        est_bytes = checked_mul(size, h, w, mask.element_size())
        if "all" in method or "first" in method or "last" in method:
            est_bytes = int(est_bytes * 1.5)
        check_allocation(est_bytes, mask.device, "MaskExpandBatch+")

        if "expand" in method:
            out = torch.empty((size, h, w), dtype=mask.dtype, device=mask.device)
            if size < orig_size:
                scale = (orig_size - 1) / (size - 1)
                for i in range(size):
                    out[i] = mask[min(round(i * scale), orig_size - 1)]
            else:
                scale = orig_size / size
                for i in range(size):
                    out[i] = mask[min(math.floor((i + 0.5) * scale), orig_size - 1)]
        elif "all" in method:
            out = mask.repeat(math.ceil(size / orig_size), 1, 1)[:size]
        elif "first" in method:
            if size < orig_size:
                out = mask[:size]
            else:
                out = torch.cat((mask[:1].repeat(size - orig_size, 1, 1), mask), dim=0)
        elif "last" in method:
            if size < orig_size:
                out = mask[:size]
            else:
                out = torch.cat((mask, mask[-1:].repeat(size - orig_size, 1, 1)), dim=0)
        else:
            out = mask

        return (out,)


class MaskBoundingBox:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "padding": ("INT", {"default": 0, "min": 0, "max": 4096, "step": 1}),
                "blur": ("INT", {"default": 0, "min": 0, "max": 256, "step": 1}),
            },
            "optional": {
                "image_optional": ("IMAGE",),
            },
        }

    RETURN_TYPES = ("MASK", "IMAGE", "INT", "INT", "INT", "INT")
    RETURN_NAMES = ("MASK", "IMAGE", "x", "y", "width", "height")
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, mask, padding, blur, image_optional=None):
        import torchvision.transforms.v2 as T

        if mask.dim() == 2:
            mask = mask.unsqueeze(0)

        b, h, w = mask.shape
        channels = image_optional.shape[3] if image_optional is not None else 3
        check_allocation(
            checked_mul(b, h, w, channels + 1, mask.element_size(), 2),
            mask.device,
            "MaskBoundingBox+",
        )

        if image_optional is None:
            image_optional = mask.unsqueeze(3).repeat(1, 1, 1, 3)

        if image_optional.shape[1:3] != mask.shape[1:3]:
            image_optional = comfy.utils.common_upscale(
                image_optional.permute([0, 3, 1, 2]), w, h, upscale_method="bicubic", crop="center"
            ).permute([0, 2, 3, 1])

        if image_optional.shape[0] < b:
            image_optional = torch.cat(
                (image_optional, image_optional[-1].unsqueeze(0).repeat(b - image_optional.shape[0], 1, 1, 1)),
                dim=0,
            )
        elif image_optional.shape[0] > b:
            image_optional = image_optional[:b]

        if blur > 0:
            if blur % 2 == 0:
                blur += 1
            mask = T.functional.gaussian_blur(mask.unsqueeze(1), blur).squeeze(1)

        _, y, x = torch.where(mask)
        # 修复原版空遮罩（全 0）调用 x.min() 抛 RuntimeError 崩溃的问题
        if x.numel() == 0 or y.numel() == 0:
            return (mask, image_optional, 0, 0, w, h)

        x1 = max(0, x.min().item() - padding)
        x2 = min(w, x.max().item() + 1 + padding)
        y1 = max(0, y.min().item() - padding)
        y2 = min(h, y.max().item() + 1 + padding)

        mask = mask[:, y1:y2, x1:x2]
        image_optional = image_optional[:, y1:y2, x1:x2, :]
        return (mask, image_optional, x1, y1, x2 - x1, y2 - y1)


class MaskFromColor:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "red": ("INT", {"default": 255, "min": 0, "max": 255, "step": 1}),
                "green": ("INT", {"default": 255, "min": 0, "max": 255, "step": 1}),
                "blue": ("INT", {"default": 255, "min": 0, "max": 255, "step": 1}),
                "threshold": ("INT", {"default": 0, "min": 0, "max": 127, "step": 1}),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, image, red, green, blue, threshold):
        check_allocation(tensor_bytes(image) * 2, image.device, "MaskFromColor+")

        temp = (torch.clamp(image, 0, 1.0) * 255.0).round().to(torch.int)
        # 修复原版 color 默认建在 CPU 导致 CUDA 输入报错的问题
        color = torch.tensor([red, green, blue], device=image.device, dtype=torch.int)
        lower_bound = (color - threshold).clamp(min=0).view(1, 1, 1, 3)
        upper_bound = (color + threshold).clamp(max=255).view(1, 1, 1, 3)
        mask = (temp >= lower_bound) & (temp <= upper_bound)
        mask = mask.all(dim=-1).float()
        return (mask,)


class MaskFromSegmentation:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "segments": ("INT", {"default": 6, "min": 1, "max": 16, "step": 1}),
                "remove_isolated_pixels": ("INT", {"default": 0, "min": 0, "max": 32, "step": 1}),
                "remove_small_masks": ("FLOAT", {"default": 0.0, "min": 0.0, "max": 1.0, "step": 0.01}),
                "fill_holes": ("BOOLEAN", {"default": False}),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, image, segments, remove_isolated_pixels, fill_holes, remove_small_masks):
        from PIL import Image
        import scipy.ndimage

        h, w = image.shape[1], image.shape[2]
        # 预检最多 segments 层输出遮罩 + 量化图所需内存
        check_allocation(checked_mul(segments + 3, h, w, 4), torch.device("cpu"), "MaskFromSegmentation+")

        im = image[0]
        im = Image.fromarray((im.clamp(0, 1) * 255).to(torch.uint8).cpu().numpy(), mode="RGB")
        im = im.quantize(palette=im.quantize(colors=segments), dither=Image.Dither.NONE)
        im = torch.tensor(np.array(im.convert("RGB"))).float() / 255.0

        colors = torch.unique(im.reshape(-1, im.shape[-1]), dim=0)

        masks = []
        for color in colors:
            mask = (im == color).all(dim=-1).float()
            if remove_isolated_pixels > 0:
                mask = torch.from_numpy(
                    scipy.ndimage.binary_opening(
                        mask.cpu().numpy(),
                        structure=np.ones((remove_isolated_pixels, remove_isolated_pixels)),
                    )
                )
            if fill_holes:
                mask = torch.from_numpy(scipy.ndimage.binary_fill_holes(mask.cpu().numpy()))

            if mask.sum() / (mask.shape[0] * mask.shape[1]) > remove_small_masks:
                masks.append(mask)

        if not masks:
            masks.append(torch.zeros((h, w), dtype=torch.float32))

        mask = torch.stack(masks, dim=0).float()
        return (mask,)


class MaskFix:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "erode_dilate": ("INT", {"default": 0, "min": -256, "max": 256, "step": 1}),
                "fill_holes": ("INT", {"default": 0, "min": 0, "max": 128, "step": 1}),
                "remove_isolated_pixels": ("INT", {"default": 0, "min": 0, "max": 32, "step": 1}),
                "smooth": ("INT", {"default": 0, "min": 0, "max": 256, "step": 1}),
                "blur": ("INT", {"default": 0, "min": 0, "max": 256, "step": 1}),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, mask, erode_dilate, smooth, remove_isolated_pixels, blur, fill_holes):
        import scipy.ndimage
        import torchvision.transforms.v2 as T

        if mask.dim() == 2:
            mask = mask.unsqueeze(0)

        check_allocation(tensor_bytes(mask) * 2, torch.device("cpu"), "MaskFix+")

        if smooth > 0 and smooth % 2 == 0:
            smooth += 1
        if blur > 0 and blur % 2 == 0:
            blur += 1

        masks = []
        for m in mask:
            if erode_dilate != 0:
                if erode_dilate < 0:
                    m = torch.from_numpy(
                        scipy.ndimage.grey_erosion(m.detach().cpu().numpy(), size=(-erode_dilate, -erode_dilate))
                    )
                else:
                    m = torch.from_numpy(
                        scipy.ndimage.grey_dilation(m.detach().cpu().numpy(), size=(erode_dilate, erode_dilate))
                    )

            if fill_holes > 0:
                m = torch.from_numpy(
                    scipy.ndimage.grey_closing(m.detach().cpu().numpy(), size=(fill_holes, fill_holes))
                )

            if remove_isolated_pixels > 0:
                m = torch.from_numpy(
                    scipy.ndimage.grey_opening(
                        m.detach().cpu().numpy(), size=(remove_isolated_pixels, remove_isolated_pixels)
                    )
                )

            if smooth > 0:
                m = T.functional.gaussian_blur((m > 0.5).unsqueeze(0), smooth).squeeze(0)

            if blur > 0:
                m = T.functional.gaussian_blur(m.float().unsqueeze(0), blur).squeeze(0)

            masks.append(m.float())

        return (torch.stack(masks, dim=0).float(),)


class MaskSmooth:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "amount": ("INT", {"default": 0, "min": 0, "max": 127, "step": 1}),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, mask, amount):
        if amount == 0:
            return (mask,)

        import torchvision.transforms.v2 as T

        if mask.dim() == 2:
            mask = mask.unsqueeze(0)

        check_allocation(tensor_bytes(mask) * 2, mask.device, "MaskSmooth+")

        if amount % 2 == 0:
            amount += 1

        mask = mask > 0.5
        mask = T.functional.gaussian_blur(mask.unsqueeze(1), amount).squeeze(1).float()
        return (mask,)


class MaskFromBatch:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mask": ("MASK",),
                "start": ("INT", {"default": 0, "min": 0, "step": 1}),
                "length": ("INT", {"default": 1, "min": 1, "step": 1}),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask batch"

    def execute(self, mask, start, length):
        if length > mask.shape[0]:
            length = mask.shape[0]
        start = min(start, mask.shape[0] - 1)
        length = min(mask.shape[0] - start, length)
        return (mask[start : start + length],)


class MaskFromList:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "width": ("INT", {"default": 32, "min": 0, "max": MAX_RESOLUTION, "step": 8}),
                "height": ("INT", {"default": 32, "min": 0, "max": MAX_RESOLUTION, "step": 8}),
            },
            "optional": {
                "values": (any, {"default": 0.0, "min": 0.0, "max": 1.0}),
                "str_values": ("STRING", {"default": "", "multiline": True, "placeholder": "0.0, 0.5, 1.0"}),
            },
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, width, height, values=None, str_values=""):
        out = []
        if values is not None:
            if not isinstance(values, list):
                out = [float(values)]
            else:
                out.extend([float(v) for v in values])

        if str_values != "":
            out.extend([float(v) for v in str_values.split(",") if v.strip()])

        if not out:
            raise ValueError("No values provided")
        if width <= 0 or height <= 0:
            raise ValueError(f"MaskFromList+ requires positive width and height, got ({width}, {height})")

        # 预检物化后的遮罩尺寸，避免下游节点对 expand 视图做 contiguous/计算时瞬间 OOM
        check_allocation(checked_mul(len(out), height, width, 4), torch.device("cpu"), "MaskFromList+")

        tensor_out = torch.tensor(out, dtype=torch.float32).clamp(0.0, 1.0)
        tensor_out = tensor_out.view(-1, 1, 1).expand(-1, height, width)
        return (tensor_out,)


class MaskFromRGBCMYBW:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE",),
                "threshold_r": ("FLOAT", {"default": 0.15, "min": 0.0, "max": 1, "step": 0.01}),
                "threshold_g": ("FLOAT", {"default": 0.15, "min": 0.0, "max": 1, "step": 0.01}),
                "threshold_b": ("FLOAT", {"default": 0.15, "min": 0.0, "max": 1, "step": 0.01}),
            }
        }

    RETURN_TYPES = ("MASK", "MASK", "MASK", "MASK", "MASK", "MASK", "MASK", "MASK")
    RETURN_NAMES = ("red", "green", "blue", "cyan", "magenta", "yellow", "black", "white")
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def execute(self, image, threshold_r, threshold_g, threshold_b):
        b, h, w = image.shape[:3]
        # 一次性产出 8 张 float32 遮罩，需预检 8 * B * H * W * 4 字节
        check_allocation(checked_mul(8, b, h, w, 4), image.device, "MaskFromRGBCMYBW+")

        r, g, bl = image[..., 0], image[..., 1], image[..., 2]
        red = ((r >= 1 - threshold_r) & (g < threshold_g) & (bl < threshold_b)).float()
        green = ((r < threshold_r) & (g >= 1 - threshold_g) & (bl < threshold_b)).float()
        blue = ((r < threshold_r) & (g < threshold_g) & (bl >= 1 - threshold_b)).float()

        cyan = ((r < threshold_r) & (g >= 1 - threshold_g) & (bl >= 1 - threshold_b)).float()
        magenta = ((r >= 1 - threshold_r) & (g < threshold_g) & (bl > 1 - threshold_b)).float()
        yellow = ((r >= 1 - threshold_r) & (g >= 1 - threshold_g) & (bl < threshold_b)).float()

        black = ((r <= threshold_r) & (g <= threshold_g) & (bl <= threshold_b)).float()
        white = ((r >= 1 - threshold_r) & (g >= 1 - threshold_g) & (bl >= 1 - threshold_b)).float()

        return (red, green, blue, cyan, magenta, yellow, black, white)


class TransitionMask:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "width": ("INT", {"default": 512, "min": 1, "max": MAX_RESOLUTION, "step": 1}),
                "height": ("INT", {"default": 512, "min": 1, "max": MAX_RESOLUTION, "step": 1}),
                "frames": ("INT", {"default": 16, "min": 1, "max": 9999, "step": 1}),
                "start_frame": ("INT", {"default": 0, "min": 0, "step": 1}),
                "end_frame": ("INT", {"default": 9999, "min": 0, "step": 1}),
                "transition_type": (
                    [
                        "horizontal slide",
                        "vertical slide",
                        "horizontal bar",
                        "vertical bar",
                        "center box",
                        "horizontal door",
                        "vertical door",
                        "circle",
                        "fade",
                    ],
                ),
                "timing_function": (["linear", "in", "out", "in-out"],),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/mask"

    def linear(self, i, t):
        return i / t

    def ease_in(self, i, t):
        return pow(i / t, 2)

    def ease_out(self, i, t):
        return 1 - pow(1 - i / t, 2)

    def ease_in_out(self, i, t):
        if i < t / 2:
            return pow(i / (t / 2), 2) / 2
        return 1 - pow(1 - (i - t / 2) / (t / 2), 2) / 2

    def execute(self, width, height, frames, start_frame, end_frame, transition_type, timing_function):
        # 预检整批转场遮罩所需内存（frames × H × W × float32 + 堆叠缓冲）
        extra = checked_mul(height, width, 4, 3) if "circle" in transition_type else 0
        est_bytes = checked_mul(frames, height, width, 4, 2) + extra
        check_allocation(est_bytes, torch.device("cpu"), "TransitionMask+")

        if timing_function == "in":
            timing_fn = self.ease_in
        elif timing_function == "out":
            timing_fn = self.ease_out
        elif timing_function == "in-out":
            timing_fn = self.ease_in_out
        else:
            timing_fn = self.linear

        start_frame = min(start_frame, frames)
        end_frame = max(start_frame, min(frames, end_frame))
        transition = end_frame - start_frame

        out = torch.zeros((frames, height, width), dtype=torch.float32, device="cpu")

        # 圆形转场提前计算一次距离平方网格，避免在循环中重复分配大量中间张量
        dist_sq = None
        if "circle" in transition_type and transition > 0:
            c_x = width // 2
            c_y = height // 2
            x = torch.arange(0, width, dtype=torch.float32, device="cpu") - c_x
            y = torch.arange(0, height, dtype=torch.float32, device="cpu") - c_y
            yy, xx = torch.meshgrid((y, x), indexing="ij")
            dist_sq = xx * xx + yy * yy

        for i in range(transition):
            frame = out[start_frame + i]
            # 修复原版 transition == 1 时除以 (transition - 1) == 0 崩溃的问题
            progress = 1.0 if transition <= 1 else timing_fn(i, transition - 1)

            if "horizontal slide" in transition_type:
                pos = round(width * progress)
                frame[:, :pos] = 1.0
            elif "vertical slide" in transition_type:
                pos = round(height * progress)
                frame[:pos, :] = 1.0
            elif "box" in transition_type:
                box_w = round(width * progress)
                box_h = round(height * progress)
                x1 = (width - box_w) // 2
                y1 = (height - box_h) // 2
                frame[y1 : y1 + box_h, x1 : x1 + box_w] = 1.0
            elif "circle" in transition_type:
                radius = math.ceil(math.sqrt(width * width + height * height) * progress / 2)
                frame[dist_sq <= (radius * radius)] = 1.0
            elif "horizontal bar" in transition_type:
                bar = round(height * progress)
                y1 = (height - bar) // 2
                frame[y1 : y1 + bar, :] = 1.0
            elif "vertical bar" in transition_type:
                bar = round(width * progress)
                x1 = (width - bar) // 2
                frame[:, x1 : x1 + bar] = 1.0
            elif "horizontal door" in transition_type:
                bar = math.ceil(height * progress / 2)
                if bar > 0:
                    frame[:bar, :] = 1.0
                    frame[-bar:, :] = 1.0
            elif "vertical door" in transition_type:
                bar = math.ceil(width * progress / 2)
                if bar > 0:
                    frame[:, :bar] = 1.0
                    frame[:, -bar:] = 1.0
            elif "fade" in transition_type:
                frame.fill_(progress)

        if end_frame < frames:
            out[end_frame:].fill_(1.0)

        return (out,)


MASK_CLASS_MAPPINGS = {
    "MaskBlur+": MaskBlur,
    "MaskBoundingBox+": MaskBoundingBox,
    "MaskFix+": MaskFix,
    "MaskFlip+": MaskFlip,
    "MaskFromColor+": MaskFromColor,
    "MaskFromList+": MaskFromList,
    "MaskFromRGBCMYBW+": MaskFromRGBCMYBW,
    "MaskFromSegmentation+": MaskFromSegmentation,
    "MaskPreview+": MaskPreview,
    "MaskSmooth+": MaskSmooth,
    "TransitionMask+": TransitionMask,
    "MaskBatch+": MaskBatch,
    "MaskExpandBatch+": MaskExpandBatch,
    "MaskFromBatch+": MaskFromBatch,
}

MASK_NAME_MAPPINGS = {
    "MaskBlur+": "🔧 Mask Blur",
    "MaskFix+": "🔧 Mask Fix",
    "MaskFlip+": "🔧 Mask Flip",
    "MaskFromColor+": "🔧 Mask From Color",
    "MaskFromList+": "🔧 Mask From List",
    "MaskFromRGBCMYBW+": "🔧 Mask From RGB/CMY/BW",
    "MaskFromSegmentation+": "🔧 Mask From Segmentation",
    "MaskPreview+": "🔧 Mask Preview",
    "MaskBoundingBox+": "🔧 Mask Bounding Box",
    "MaskSmooth+": "🔧 Mask Smooth",
    "TransitionMask+": "🔧 Transition Mask",
    "MaskBatch+": "🔧 Mask Batch",
    "MaskExpandBatch+": "🔧 Mask Expand Batch",
    "MaskFromBatch+": "🔧 Mask From Batch",
}
