# comfyui-essentials-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_essentials](https://github.com/cubiq/ComfyUI_essentials) for air-gapped ComfyUI deployments and container environments.

## Highlights

- **100% node schema compatibility**: Preserves every upstream `NODE_CLASS_MAPPINGS` ID, `NODE_DISPLAY_NAME_MAPPINGS`, `INPUT_TYPES`, `RETURN_TYPES`, and `WEB_DIRECTORY` (`./js`).
- **Zero-side-effect, fast cold-start**: Defers heavy/optional imports (`kornia`, `torchvision`, `scipy`, `PIL`, `transformers`, `comfy.model_management`, etc.) until execution so CPU-only startup and `/object_info` probing remain fast and crash-free.
- **Zero runtime network downloads**:
  - `LoadCLIPSegModels+` searches local `models/clipseg` / HuggingFace local cache with `local_files_only=True` by default and fails fast with a clear local-path hint instead of hanging on outbound network requests.
  - All bundled fonts (`fonts/`) and frontend scripts (`js/`) are local with zero remote URLs.
- **Offline fallbacks for missing optional packages**:
  - `ImageSeamCarving+` (`carve.py`): Vectorized pure-NumPy fallback when `numba` is not installed.
  - `ImageApplyLUT+`: Built-in pure-NumPy IRIDAS `.cube` 1D/3D trilinear LUT parser & evaluator when `colour-science` is not installed.
  - `ImageSmartSharpen+`: Automatic `kornia.filters.bilateral_blur` fallback when `cv2` (`opencv-python`) is not installed.
  - `ImageHistogramMatch+`: Built-in pure-NumPy exact CDF matching fallback for `method="skimage"` when `scikit-image` is not installed, plus chunked `soft_histc_batch` and `torch.no_grad()` eliminating the upstream ~256x pixel RAM explosion.
- **Preflight RAM/VRAM OOM guards (`_offline_memory.py`)**: Checks target allocations against ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM before large allocations (`ImageResize+`, `ImageExpandBatch+`, `ImageBatchMultiple+`, `ImageListToBatch+`, `ImageTile+`, `ImageUntile+`, `ImageRandomTransform+`, `ImageComposite+`, `ImageCompositeFromMaskBatch+`, `MaskExpandBatch+`, `MaskBatch+`, `TransitionMask+`, `DrawText+`, `SDXLEmptyLatentSizePicker+`, `PlotParameters+`, etc.), raising `RAMPressureInterrupt` / `MemoryBudgetExceeded` cleanly instead of triggering container OOM kills.
- **Stability bug fixes**:
  - Fixed `ImageComposite+` 3D/4D edge-clipping crash and negative offset handling.
  - Fixed `Histogram_Matching` channel-index bug (`tables[b * C + c]`) and index clamping.
  - Fixed `MaskBoundingBox+` crash on all-zero masks, `MaskFromColor+` CUDA device mismatch, and `TransitionMask+` division-by-zero when `transition <= 1`.
  - Fixed `DrawText+` crash on empty/whitespace text and `PlotParameters+` font-size crash on narrow images.
  - Fixed `utils.parse_string_to_list` infinite loop on `step == 0` / descending ranges, and `expand_mask` CUDA `.numpy()` crash.
  - Fixed `SimpleMath+` Python 3.12+ AST handling and power-operator DoS protection, `SimpleMathSliderLowRes+` return arity, and `FluxBlocksBuster+` empty-blocks return tuple.

## License

MIT License (preserved from upstream `ComfyUI_essentials`, `carve.py`, and `histogram_matching.py`). See [LICENSE](LICENSE).
