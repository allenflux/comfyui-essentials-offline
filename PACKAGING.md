# Packaging & Verification Report — `comfyui-essentials-offline`

## Package Metadata

| Field | Value |
| --- | --- |
| Package Name | `comfyui-essentials-offline` |
| Version | `1.1.1` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/cubiq/ComfyUI_essentials` (`9d9f4bedfc9f`) |
| License | MIT (`LICENSE`) |
| Node Count | `85` (100% parity with upstream `NODE_CLASS_MAPPINGS` & `NODE_DISPLAY_NAME_MAPPINGS`) |
| `WEB_DIRECTORY` | `./js` (100% local assets, zero remote URLs) |
| External Python Dependencies (`pyproject.toml`) | `[]` (base image provides `torch`, `numpy`, `PIL`, `scipy`, `kornia`, `torchvision`, `transformers`) |

## Offline & Stability Modifications

1. **Zero-side-effect, fast cold-start (`0.0s`)**:
   - Deferred `kornia`, `torchvision`, `scipy`, `PIL`, `transformers`, `comfy.samplers`, `comfy.model_management`, and `comfy.model_sampling` imports into method execution / `INPUT_TYPES`.
   - Removed eager top-level `comfy.model_management` import in `misc.py` and fixed missing `comfy.model_management` imports in `image.py` / `mask.py`.
2. **Zero outbound network requests**:
   - `LoadCLIPSegModels+` checks local `models/clipseg/clipseg-rd64-refined` / `models/clipseg` and passes `local_files_only=True` by default, raising an immediate actionable offline error instead of hanging on HuggingFace downloads.
   - All fonts (`fonts/ShareTechMono-Regular.ttf`) and frontend JS (`js/DisplayAny.js`, `js/FluxAttentionSeeker.js`) are bundled inside the package.
3. **Pure-NumPy / Kornia offline fallbacks for missing optional packages**:
   - `ImageSeamCarving+` (`carve.py`): Vectorized pure-NumPy fallback when `numba` is not installed.
   - `ImageApplyLUT+` (`_cube_lut.py`): Self-contained IRIDAS `.cube` 1D/3D trilinear LUT reader & evaluator when `colour-science` is not installed.
   - `ImageSmartSharpen+`: Falls back to `kornia.filters.bilateral_blur` when `cv2` is not installed.
   - `ImageHistogramMatch+` (`histogram_matching.py`): Pure-NumPy exact CDF matching fallback for `method="skimage"` when `scikit-image` is not installed, plus chunked `soft_histc_batch` (65,536-pixel chunks) and `torch.no_grad()` eliminating the upstream ~256× pixel RAM explosion and `requires_grad=True` inference leak.
   - Optional model-heavy wrappers (`RemBGSession+`, `TransparentBGSession+`, `PixelOEPixelize+`) stay lazily imported and raise clear `RuntimeError` hints when optional packages are absent.
4. **Preflight RAM/VRAM OOM guards (`_offline_memory.py`)**:
   - Guards `ImageResize+`, `ImageExpandBatch+`, `ImageBatchMultiple+`, `ImageListToBatch+`, `ImageComposite+`, `ImageCompositeFromMaskBatch+`, `ImageTile+`, `ImageUntile+`, `ImageSeamCarving+`, `ImageRandomTransform+`, `ImageColorMatch+`, `ImageColorMatchAdobe+`, `ImageHistogramMatch+`, `ImageSmartSharpen+`, `ImageApplyLUT+`, `ImageCASharpening+`, `ImageDesaturate+`, `ImagePosterize+`, `ImageToDevice+`, `NoiseFromImage+`, `MaskBlur+`, `MaskBatch+`, `MaskExpandBatch+`, `MaskBoundingBox+`, `MaskFromColor+`, `MaskFromSegmentation+`, `MaskFix+`, `MaskSmooth+`, `MaskFromList+`, `MaskFromRGBCMYBW+`, `TransitionMask+`, `DrawText+`, `SDXLEmptyLatentSizePicker+`, `PlotParameters+`, `InjectLatentNoise+`, `KSamplerVariationsWithNoise+`, `KSamplerVariationsStochastic+`, `FluxSamplerParams+`, and `ApplyCLIPSeg+`.
   - Uses `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 `/proc/meminfo` fallback) and `comfy.model_management.get_free_memory`.
5. **Bug fixes & peak-memory reductions**:
   - Fixed `ImageComposite+` 3D/4D edge-clipping crash and negative offset clipping.
   - Fixed `Histogram_Matching` `tables[b*c]` channel index bug (`tables[b*C + c]`) and index clamping.
   - Eliminated 3× RGB channel expansion in `MaskExpandBatch+`, `MaskBatch+`, and `ImageCompositeFromMaskBatch+`; eliminated 4× repeated `torch.cat` in `ImageBatchMultiple+` and full pre-repeat copy in `ImageRandomTransform+`.
   - Fixed `MaskBoundingBox+` crash on empty all-zero masks, `MaskFromColor+` CUDA device mismatch, and `TransitionMask+` `ZeroDivisionError` when `transition <= 1` (plus hoisted circle meshgrid outside loop).
   - Fixed `DrawText+` empty-text bbox crash, `PlotParameters+` narrow-image font-size crash, `NoiseFromImage+` constant-image & `noise_size == 0` crash, `ImageToDevice+` CPU-only `torch.cuda.empty_cache()`, `ImagePreviewFromLatent+` `image=None` guard, `ImageColorMatchAdobe+` zero-std division guard, `slerp` collinear NaN, `utils.expand_mask` CUDA `.numpy()` crash, `utils.parse_string_to_list` `step == 0` infinite loop & descending range bug, `SimpleMath+` Python 3.12+ AST & exponent DoS guard, `SimpleMathSliderLowRes+` 2-tuple return, and `FluxBlocksBuster+` empty-blocks return tuple.
   - Sorted `INPUT_TYPES` dynamic lists (`luts`, `loras`, `fonts`) for deterministic `/object_info`.

## Offline Container Verification Summary

Tested in an isolated `linux/amd64` container (`--network none --memory=2500m --memory-swap=2500m`, Python 3.12.3, PyTorch 2.14.1, without `numba`, `colour-science`, `cv2`, `skimage`, `rembg`, `pixeloe`):

| Gate | Result |
| --- | --- |
| Upstream node parity (`NODE_CLASS_MAPPINGS`, `NODE_DISPLAY_NAME_MAPPINGS`, `WEB_DIRECTORY`) | **PASS** — 85/85 exact match (`./js`) |
| Unit + offline fallback + bug-fix + 6 OOM preflight tests (`tests/test_offline_essentials.py`) | **PASS** (0.1–66.0 ms OOM guard response) |
| Live ComfyUI cold-start import time (`main.py --cpu`) | **PASS** — `0.0 seconds`, idle RSS `1136.5 MiB` |
| Clean `comfy-nodes.json` cross-`PYTHONHASHSEED` (`1` vs `99999`) parity | **PASS** — 85/85 nodes, `175,119` bytes exact match |
| Live offline `/prompt` pipeline (`DrawText+` -> `ImageResize+` -> `ImageSmartSharpen+` -> `ImageHistogramMatch+` -> `ImageSeamCarving+` -> `GetImageSize+` -> `SimpleMath+` -> `DisplayAny`) | **PASS** (`242.2 ms`) |
| Live over-budget `/prompt` OOM refusal (`ImageResize+` 16384×16384×4 = 24.00 GiB in 2.5 GiB container) | **PASS** — `RAMPressureInterrupt` in `164.5 ms`, `oom_kill_delta = 0` |
| Post-rejection recovery `/prompt` (`TransitionMask+` circle `[4, 32, 32]`) | **PASS** (`167.1 ms`) |
