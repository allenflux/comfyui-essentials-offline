# Essentials

简体中文 · [English](README.en.md)

## 简介

为图像批处理、颜色匹配、文字绘制和采样条件调整提供常用工具。

**主要功能**

- 按参考图匹配色调，可用蒙版限定取色区域
- 可调色彩空间、匹配强度与批量大小
- 检查图像尺寸、张量形状与批次数量

<a name="catalog"></a>

[查看全部 85 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>按参考图匹配色调</summary>

合成多张图片前，先检查图像尺寸和批次形状，再用同一张参考图统一色调。可以逐步提高匹配强度，观察肤色与暗部细节。

相关节点　[🔧 Get Image Size](docs-cn/ports-04.md#node-35) · [🔧 Image Color Match](docs-cn/ports-03.md#node-27)

![按参考图匹配色调](docs-cn/art/workflow.svg)

![🔧 Get Image Size 接线图](docs-cn/art/node-035.svg)

</details>

<details>
<summary>按指定轴翻转图像</summary>

将翻转轴设为 `x`，对单张纯色图执行翻转并预览。

示例节点　[🔧 Image Flip](docs-cn/ports-02.md#node-17)

![按指定轴翻转图像](docs-cn/art/node-017.svg)

</details>

## ComfyUI 工作流

[按指定轴翻转图像 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/022-image-flip.json)

预览图尺寸应为 `96 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-essentials-offline@1.1.2 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `🔧 Image Color Match`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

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


</details>
