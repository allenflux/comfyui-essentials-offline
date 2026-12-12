"""CLIPSeg 语义分割节点（LoadCLIPSegModels+ / ApplyCLIPSeg+）。

离线稳定性改造：
- `LoadCLIPSegModels+` 严禁在默认离线环境下静默发起外网请求（HuggingFace 下载超时或挂死）；
  优先扫描本地 `models/clipseg/clipseg-rd64-refined` 与 `models/clipseg`，并默认携带 `local_files_only=True`。
- `ApplyCLIPSeg+` 延迟导入 `torchvision`，用 `torch.no_grad()` 包裹推理防止显存/内存泄漏，
  并在上采样输出遮罩前执行内存预检。
"""

import os
from pathlib import Path
import torch
import torch.nn.functional as F
import folder_paths
from .utils import expand_mask
from ._offline_memory import check_allocation, checked_mul

_CLIPSEG_REPO_ID = "CIDAS/clipseg-rd64-refined"


def _resolve_clipseg_local_source():
    """查找本地预置的 CLIPSeg 模型目录；若未找到本地目录则返回标准仓库 ID（由 HF 本地缓存加载）。"""
    models_root = Path(folder_paths.models_dir)
    candidates = [
        models_root / "clipseg" / "clipseg-rd64-refined",
        models_root / "clipseg" / "CIDAS--clipseg-rd64-refined",
        models_root / "clipseg",
    ]
    for path in candidates:
        if path.is_dir() and (path / "config.json").is_file():
            return str(path)
    return _CLIPSEG_REPO_ID


class LoadCLIPSegModels:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {},
        }

    RETURN_TYPES = ("CLIP_SEG",)
    FUNCTION = "execute"
    CATEGORY = "essentials/segmentation"

    def execute(self):
        from transformers import CLIPSegProcessor, CLIPSegForImageSegmentation

        source = _resolve_clipseg_local_source()
        # 默认严格离线，避免容器断网时挂起；仅在显式设置环境变量时才允许在线回源
        allow_online = os.environ.get("ESSENTIALS_ALLOW_ONLINE_DOWNLOAD", "0") == "1"
        local_only = not allow_online

        try:
            processor = CLIPSegProcessor.from_pretrained(source, local_files_only=local_only)
            model = CLIPSegForImageSegmentation.from_pretrained(source, local_files_only=local_only)
        except Exception as exc:
            models_dir = Path(folder_paths.models_dir) / "clipseg" / "clipseg-rd64-refined"
            raise RuntimeError(
                f"CLIPSeg 离线模型未找到（已启用 local_files_only={local_only}）。"
                f"请将 CIDAS/clipseg-rd64-refined 权重放置到 {models_dir} 或 HuggingFace 本地缓存后重试。"
            ) from exc

        model.eval()
        return ((processor, model),)


class ApplyCLIPSeg:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "clip_seg": ("CLIP_SEG",),
                "image": ("IMAGE",),
                "prompt": ("STRING", {"multiline": False, "default": ""}),
                "threshold": ("FLOAT", {"default": 0.4, "min": 0.0, "max": 1.0, "step": 0.05}),
                "smooth": ("INT", {"default": 9, "min": 0, "max": 32, "step": 1}),
                "dilate": ("INT", {"default": 0, "min": -32, "max": 32, "step": 1}),
                "blur": ("INT", {"default": 0, "min": 0, "max": 64, "step": 1}),
            },
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "essentials/segmentation"

    def execute(self, image, clip_seg, prompt, threshold, smooth, dilate, blur):
        import torchvision.transforms.v2 as T

        processor, model = clip_seg
        b, h, w, c = image.shape

        # 预检 uint8 输入缓存 + 输出 float32 遮罩所需内存，防止大批量高分图 OOM
        est_bytes = checked_mul(b, h, w, c) + checked_mul(b, h, w, 4, 2)
        check_allocation(est_bytes, torch.device("cpu"), "ApplyCLIPSeg+")

        imagenp = image.detach().mul(255).clamp(0, 255).byte().cpu().numpy()

        outputs = []
        # 使用 no_grad 阻止构建计算图，修复原版推理期显存/内存泄漏
        with torch.no_grad():
            for i in imagenp:
                inputs = processor(text=prompt, images=[i], return_tensors="pt")
                out = model(**inputs)
                out = out.logits.unsqueeze(1)
                out = torch.sigmoid(out[0][0])
                out = out > threshold
                outputs.append(out.detach().cpu())

        del imagenp

        outputs = torch.stack(outputs, dim=0)

        if smooth > 0:
            if smooth % 2 == 0:
                smooth += 1
            outputs = T.functional.gaussian_blur(outputs, smooth)

        outputs = outputs.float()

        if dilate != 0:
            outputs = expand_mask(outputs, dilate, True)

        if blur > 0:
            if blur % 2 == 0:
                blur += 1
            outputs = T.functional.gaussian_blur(outputs, blur)

        # 上采样还原到原图分辨率
        outputs = F.interpolate(
            outputs.unsqueeze(1), size=(h, w), mode="bicubic", align_corners=False
        ).squeeze(1)

        return (outputs,)


SEG_CLASS_MAPPINGS = {
    "ApplyCLIPSeg+": ApplyCLIPSeg,
    "LoadCLIPSegModels+": LoadCLIPSegModels,
}

SEG_NAME_MAPPINGS = {
    "ApplyCLIPSeg+": "🔧 Apply CLIPSeg",
    "LoadCLIPSegModels+": "🔧 Load CLIPSeg Models",
}
