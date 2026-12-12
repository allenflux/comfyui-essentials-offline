"""通用工具函数与资源目录注册（字体目录、LUT 目录、遮罩形态学扩展、范围字符串解析）。"""

import os
from pathlib import Path
import numpy as np
import torch
import folder_paths

# 节点包内置字体目录（纯本地资源，无网络拉取）
FONTS_DIR = os.path.join(os.path.dirname(os.path.realpath(__file__)), "fonts")

# 注册包内 luts 目录以及 ComfyUI models/luts 目录，供 ImageApplyLUT+ 扫描
SCRIPT_DIR = Path(__file__).parent
folder_paths.add_model_folder_path("luts", (SCRIPT_DIR / "luts").as_posix())
folder_paths.add_model_folder_path(
    "luts", (Path(folder_paths.models_dir) / "luts").as_posix()
)


# 任意类型通配符（源自 ComfyUI-Custom-Scripts），允许在 ComfyUI 前端连接任意端口类型
class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False


def min_(tensor_list):
    """返回张量列表中逐元素的最小值（下限裁剪为 0）。"""
    x = torch.stack(tensor_list)
    mn = x.min(axis=0)[0]
    return torch.clamp(mn, min=0)


def max_(tensor_list):
    """返回张量列表中逐元素的最大值（上限裁剪为 1）。"""
    x = torch.stack(tensor_list)
    mx = x.max(axis=0)[0]
    return torch.clamp(mx, max=1)


def expand_mask(mask, expand, tapered_corners):
    """对遮罩执行灰度膨胀（expand > 0）或腐蚀（expand < 0）。

    离线稳定性修复：
    - 延迟导入 scipy.ndimage，避免模块加载阶段拖慢冷启动。
    - 转 NumPy 前显式执行 `.detach().cpu()`，修复原版传入 CUDA 张量直接报错崩溃的问题，
      并在处理完成后还原到原设备。
    """
    import scipy.ndimage

    orig_device = mask.device
    c = 0 if tapered_corners else 1
    kernel = np.array(
        [
            [c, 1, c],
            [1, 1, 1],
            [c, 1, c],
        ]
    )
    mask = mask.reshape((-1, mask.shape[-2], mask.shape[-1]))
    out = []
    for m in mask:
        output = m.detach().cpu().numpy()
        for _ in range(abs(expand)):
            if expand < 0:
                output = scipy.ndimage.grey_erosion(output, footprint=kernel)
            else:
                output = scipy.ndimage.grey_dilation(output, footprint=kernel)
        out.append(torch.from_numpy(output))

    return torch.stack(out, dim=0).to(orig_device)


# 防止错误范围表达式（例如 0...1000000+0.0001）撑爆内存的最大列表长度保护
_MAX_PARSED_LIST_LEN = 10000


def parse_string_to_list(s):
    """将逗号分隔的数值与范围语法（如 `0...1+0.25, 2`）解析为数字列表。

    稳定性修复：
    - 禁止 step == 0（原版会陷入死循环卡死整个 ComfyUI 线程）。
    - 修复递减范围（start > end）条件判断，确保能正确生成递减序列。
    - 增加最大元素数上限（10000），防止输入失误导致 OOM。
    """
    elements = s.split(",")
    result = []

    def parse_number(token):
        try:
            if "." in token:
                return float(token)
            return int(token)
        except ValueError:
            return 0

    def decimal_places(token):
        if "." in token:
            return len(token.split(".")[1])
        return 0

    for element in elements:
        element = element.strip()
        if not element:
            continue
        if "..." in element:
            start_s, rest = element.split("...", 1)
            if "+" not in rest:
                raise ValueError(f"Invalid range expression (missing '+step'): {element!r}")
            end_s, step_s = rest.split("+", 1)
            decimals = max(decimal_places(step_s), decimal_places(start_s), decimal_places(end_s))
            start = parse_number(start_s.strip())
            end = parse_number(end_s.strip())
            step = parse_number(step_s.strip())
            if step == 0:
                raise ValueError(f"Range step cannot be 0 in expression: {element!r}")
            if (start > end and step > 0) or (start < end and step < 0):
                step = -step
            current = start
            eps = abs(step) * 1e-9
            while (current <= end + eps) if step > 0 else (current >= end - eps):
                result.append(round(current, decimals) if decimals > 0 else int(round(current)))
                if len(result) > _MAX_PARSED_LIST_LEN:
                    raise ValueError(
                        f"Range expression {element!r} exceeds maximum list length ({_MAX_PARSED_LIST_LEN})"
                    )
                current += step
        else:
            val = parse_number(element)
            dec = decimal_places(element)
            result.append(round(val, dec) if dec > 0 else val)

    return result
