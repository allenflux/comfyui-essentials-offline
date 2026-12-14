<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Essentials · 按参考图统一一批图像的色调"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/022-image-flip.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

为图像批处理、颜色匹配、文字绘制和采样条件调整提供常用工具。合成多张图前，可先检查尺寸与张量形状，再统一色调并整理批次。

## 使用示例

![准备原图与参考图 → 检查图像尺寸 → 按参考图匹配色调 → 预览调色结果](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.1.2**　·　**85** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-essentials-offline@1.1.2 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **🔧 Cond Combine Multiple**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔧 Cond Combine Multiple](docs-cn/ports-01.md#node-1) | `ConditioningCombineMultiple+` | 2 / 3 | `CONDITIONING` |
| [🔧 Flux Attention Seeker](docs-cn/ports-01.md#node-2) | `FluxAttentionSeeker+` | 41 / 0 | `CLIP` |
| [🔧 Flux Model Blocks Buster](docs-cn/ports-01.md#node-3) | `FluxBlocksBuster+` | 2 / 0 | `MODEL` · `STRING` |
| [🔧 SD3 Attention Seeker L/G](docs-cn/ports-01.md#node-4) | `SD3AttentionSeekerLG+` | 49 / 0 | `CLIP` |
| [🔧 SD3 Attention Seeker T5](docs-cn/ports-01.md#node-5) | `SD3AttentionSeekerT5+` | 29 / 0 | `CLIP` |
| [🔧 SD3 Negative Conditioning](docs-cn/ports-01.md#node-6) | `SD3NegativeConditioning+` | 2 / 0 | `CONDITIONING` |
| [🔧 SDXL CLIPTextEncode](docs-cn/ports-01.md#node-7) | `CLIPTextEncodeSDXL+` | 5 / 0 | `CONDITIONING` |
| [🔧 Image Enhance Difference](docs-cn/ports-01.md#node-8) | `ImageEnhanceDifference+` | 3 / 0 | `IMAGE` |
| [🔧 Image Batch To List](docs-cn/ports-01.md#node-9) | `ImageBatchToList+` | 1 / 0 | `IMAGE` |
| [🔧 Image Expand Batch](docs-cn/ports-01.md#node-10) | `ImageExpandBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image From Batch](docs-cn/ports-02.md#node-11) | `ImageFromBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image List To Batch](docs-cn/ports-02.md#node-12) | `ImageListToBatch+` | 1 / 0 | `IMAGE` |
| [🔧 Images Batch Multiple](docs-cn/ports-02.md#node-13) | `ImageBatchMultiple+` | 2 / 4 | `IMAGE` |
| [🔧 Image Composite](docs-cn/ports-02.md#node-14) | `ImageComposite+` | 6 / 1 | `IMAGE` |
| [🔧 Image Composite From Mask Batch](docs-cn/ports-02.md#node-15) | `ImageCompositeFromMaskBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image Crop](docs-cn/ports-02.md#node-16) | `ImageCrop+` | 6 / 0 | `IMAGE` · `INT` |
| [🔧 Image Flip](docs-cn/ports-02.md#node-17) | `ImageFlip+` | 2 / 0 | `IMAGE` |
| [🔧 Image Random Transform](docs-cn/ports-02.md#node-18) | `ImageRandomTransform+` | 4 / 0 | `IMAGE` |
| [🔧 Image Remove Background](docs-cn/ports-02.md#node-19) | `ImageRemoveBackground+` | 2 / 0 | `IMAGE` · `MASK` |
| [🔧 Image Resize](docs-cn/ports-02.md#node-20) | `ImageResize+` | 7 / 0 | `IMAGE` · `INT` |
| [🔧 Image Seam Carving](docs-cn/ports-03.md#node-21) | `ImageSeamCarving+` | 5 / 2 | `IMAGE` |
| [🔧 Image Tile](docs-cn/ports-03.md#node-22) | `ImageTile+` | 6 / 0 | `IMAGE` · `INT` |
| [🔧 Image Untile](docs-cn/ports-03.md#node-23) | `ImageUntile+` | 5 / 0 | `IMAGE` |
| [🔧 InSPyReNet TransparentBG](docs-cn/ports-03.md#node-24) | `TransparentBGSession+` | 2 / 0 | `REMBG_SESSION` |
| [🔧 RemBG Session](docs-cn/ports-03.md#node-25) | `RemBGSession+` | 2 / 0 | `REMBG_SESSION` |
| [🔧 Image Apply LUT](docs-cn/ports-03.md#node-26) | `ImageApplyLUT+` | 5 / 0 | `IMAGE` |
| [🔧 Image Color Match](docs-cn/ports-03.md#node-27) | `ImageColorMatch+` | 6 / 1 | `IMAGE` |
| [🔧 Image Color Match Adobe](docs-cn/ports-03.md#node-28) | `ImageColorMatchAdobe+` | 8 / 1 | `IMAGE` |
| [🔧 Image Contrast Adaptive Sharpening](docs-cn/ports-03.md#node-29) | `ImageCASharpening+` | 2 / 0 | `IMAGE` |
| [🔧 Image Desaturate](docs-cn/ports-03.md#node-30) | `ImageDesaturate+` | 3 / 0 | `IMAGE` |
| [🔧 Image Histogram Match](docs-cn/ports-04.md#node-31) | `ImageHistogramMatch+` | 5 / 0 | `IMAGE` |
| [🔧 Image Posterize](docs-cn/ports-04.md#node-32) | `ImagePosterize+` | 2 / 0 | `IMAGE` |
| [🔧 Image Smart Sharpen](docs-cn/ports-04.md#node-33) | `ImageSmartSharpen+` | 5 / 0 | `IMAGE` |
| [🔧 Pixelize](docs-cn/ports-04.md#node-34) | `PixelOEPixelize+` | 7 / 0 | `IMAGE` |
| [🔧 Get Image Size](docs-cn/ports-04.md#node-35) | `GetImageSize+` | 1 / 0 | `INT` |
| [🔧 Image Preview From Latent](docs-cn/ports-04.md#node-36) | `ImagePreviewFromLatent+` | 3 / 1 | `IMAGE` · `MASK` · `INT` |
| [🔧 Image Remove Alpha](docs-cn/ports-04.md#node-37) | `ImageRemoveAlpha+` | 1 / 0 | `IMAGE` |
| [🔧 Image To Device](docs-cn/ports-04.md#node-38) | `ImageToDevice+` | 2 / 0 | `IMAGE` |
| [🔧 Noise From Image](docs-cn/ports-04.md#node-39) | `NoiseFromImage+` | 10 / 1 | `IMAGE` |
| [🔧 Mask Blur](docs-cn/ports-04.md#node-40) | `MaskBlur+` | 3 / 0 | `MASK` |
| [🔧 Mask Bounding Box](docs-cn/ports-05.md#node-41) | `MaskBoundingBox+` | 3 / 1 | `MASK` · `IMAGE` · `INT` |
| [🔧 Mask Fix](docs-cn/ports-05.md#node-42) | `MaskFix+` | 6 / 0 | `MASK` |
| [🔧 Mask Flip](docs-cn/ports-05.md#node-43) | `MaskFlip+` | 2 / 0 | `MASK` |
| [🔧 Mask From Color](docs-cn/ports-05.md#node-44) | `MaskFromColor+` | 5 / 0 | `MASK` |
| [🔧 Mask From List](docs-cn/ports-05.md#node-45) | `MaskFromList+` | 2 / 2 | `MASK` |
| [🔧 Mask From RGB/CMY/BW](docs-cn/ports-05.md#node-46) | `MaskFromRGBCMYBW+` | 4 / 0 | `MASK` |
| [🔧 Mask From Segmentation](docs-cn/ports-05.md#node-47) | `MaskFromSegmentation+` | 5 / 0 | `MASK` |
| [🔧 Mask Preview](docs-cn/ports-05.md#node-48) | `MaskPreview+` | 1 / 0 | `IMAGE` |
| [🔧 Mask Smooth](docs-cn/ports-05.md#node-49) | `MaskSmooth+` | 2 / 0 | `MASK` |
| [🔧 Transition Mask](docs-cn/ports-05.md#node-50) | `TransitionMask+` | 7 / 0 | `MASK` |
| [🔧 Mask Batch](docs-cn/ports-06.md#node-51) | `MaskBatch+` | 2 / 0 | `MASK` |
| [🔧 Mask Expand Batch](docs-cn/ports-06.md#node-52) | `MaskExpandBatch+` | 3 / 0 | `MASK` |
| [🔧 Mask From Batch](docs-cn/ports-06.md#node-53) | `MaskFromBatch+` | 3 / 0 | `MASK` |
| [🔧 Flux Sampler Parameters](docs-cn/ports-06.md#node-54) | `FluxSamplerParams+` | 11 / 1 | `LATENT` · `SAMPLER_PARAMS` |
| [🔧 Guidance Timestep (experimental)](docs-cn/ports-06.md#node-55) | `GuidanceTimestepping+` | 4 / 0 | `MODEL` |
| [🔧 Inject Latent Noise](docs-cn/ports-06.md#node-56) | `InjectLatentNoise+` | 4 / 1 | `LATENT` |
| [🔧 KSampler Stochastic Variations](docs-cn/ports-06.md#node-57) | `KSamplerVariationsStochastic+` | 12 / 0 | `LATENT` |
| [🔧 KSampler Variations with Noise Injection](docs-cn/ports-06.md#node-58) | `KSamplerVariationsWithNoise+` | 12 / 0 | `LATENT` |
| [🔧 LoRA for Flux Parameters](docs-cn/ports-06.md#node-59) | `LorasForFluxParams+` | 2 / 0 | `LORA_PARAMS` |
| [🔧 Model Sampling SD3 Advanced](docs-cn/ports-06.md#node-60) | `ModelSamplingSD3Advanced+` | 4 / 0 | `MODEL` |
| [🔧 Plot Sampler Parameters](docs-cn/ports-07.md#node-61) | `PlotParameters+` | 7 / 0 | `IMAGE` |
| [🔧 Sampler Select Helper](docs-cn/ports-07.md#node-62) | `SamplerSelectHelper+` | 45 / 0 | `STRING` |
| [🔧 Scheduler Select Helper](docs-cn/ports-07.md#node-63) | `SchedulerSelectHelper+` | 9 / 0 | `STRING` |
| [🔧Text Encode for Sampler Params](docs-cn/ports-07.md#node-64) | `TextEncodeForSamplerParams+` | 2 / 0 | `CONDITIONING` |
| [🔧 Apply CLIPSeg](docs-cn/ports-07.md#node-65) | `ApplyCLIPSeg+` | 7 / 0 | `MASK` |
| [🔧 Load CLIPSeg Models](docs-cn/ports-07.md#node-66) | `LoadCLIPSegModels+` | 0 / 0 | `CLIP_SEG` |
| [🔧 Draw Text](docs-cn/ports-07.md#node-67) | `DrawText+` | 13 / 1 | `IMAGE` · `MASK` |
| [🔧 Batch Count](docs-cn/ports-07.md#node-68) | `BatchCount+` | 1 / 0 | `INT` |
| [🔧 Console Debug](docs-cn/ports-07.md#node-69) | `ConsoleDebug+` | 1 / 1 | 执行终点 |
| [🔧 Debug Tensor Shape](docs-cn/ports-07.md#node-70) | `DebugTensorShape+` | 1 / 0 | 执行终点 |
| [🔧 Display Any](docs-cn/ports-08.md#node-71) | `DisplayAny` | 2 / 0 | `STRING` |
| [🔧 Empty Latent Size Picker](docs-cn/ports-08.md#node-72) | `SDXLEmptyLatentSizePicker+` | 4 / 0 | `LATENT` · `INT` |
| [🔧 Model Compile](docs-cn/ports-08.md#node-73) | `ModelCompile+` | 4 / 0 | `MODEL` |
| [🔧 Remove Latent Mask](docs-cn/ports-08.md#node-74) | `RemoveLatentMask+` | 1 / 0 | `LATENT` |
| [🔧 Simple Comparison](docs-cn/ports-08.md#node-75) | `SimpleComparison+` | 3 / 0 | `BOOLEAN` |
| [🔧 Simple Condition](docs-cn/ports-08.md#node-76) | `SimpleCondition+` | 2 / 1 | `*` |
| [🔧 Simple Math](docs-cn/ports-08.md#node-77) | `SimpleMath+` | 1 / 3 | `INT` · `FLOAT` |
| [🔧 Simple Math Boolean](docs-cn/ports-08.md#node-78) | `SimpleMathBoolean+` | 1 / 0 | `BOOLEAN` |
| [🔧 Simple Math Condition](docs-cn/ports-08.md#node-79) | `SimpleMathCondition+` | 3 / 3 | `INT` · `FLOAT` |
| [🔧 Simple Math Dual](docs-cn/ports-08.md#node-80) | `SimpleMathDual+` | 2 / 4 | `INT` · `FLOAT` |
| [🔧 Simple Math Float](docs-cn/ports-09.md#node-81) | `SimpleMathFloat+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Int](docs-cn/ports-09.md#node-82) | `SimpleMathInt+` | 1 / 0 | `INT` |
| [🔧 Simple Math Percent](docs-cn/ports-09.md#node-83) | `SimpleMathPercent+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Slider](docs-cn/ports-09.md#node-84) | `SimpleMathSlider+` | 4 / 0 | `FLOAT` · `INT` |
| [🔧 Simple Math Slider low-res](docs-cn/ports-09.md#node-85) | `SimpleMathSliderLowRes+` | 4 / 0 | `FLOAT` · `INT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
