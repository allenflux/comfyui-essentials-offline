# Essentials · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [essentials/conditioning](#group-1) (7)
- [essentials/image analysis](#group-2) (1)
- [essentials/image batch](#group-3) (5)
- [essentials/image manipulation](#group-4) (12)
- [essentials/image processing](#group-5) (9)
- [essentials/image utils](#group-6) (5)
- [essentials/mask](#group-7) (11)
- [essentials/mask batch](#group-8) (3)
- [essentials/sampling](#group-9) (11)
- [essentials/segmentation](#group-10) (2)
- [essentials/text](#group-11) (1)
- [essentials/utilities](#group-12) (18)

</details>

<a name="group-1"></a>

### essentials/conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Cond Combine Multiple](ports-01.md#node-1) | `ConditioningCombineMultiple+` | 2 / 3 | `CONDITIONING` |
| [🔧 Flux Attention Seeker](ports-01.md#node-2) | `FluxAttentionSeeker+` | 41 / 0 | `CLIP` |
| [🔧 Flux Model Blocks Buster](ports-01.md#node-3) | `FluxBlocksBuster+` | 2 / 0 | `MODEL` · `STRING` |
| [🔧 SD3 Attention Seeker L/G](ports-01.md#node-4) | `SD3AttentionSeekerLG+` | 49 / 0 | `CLIP` |
| [🔧 SD3 Attention Seeker T5](ports-01.md#node-5) | `SD3AttentionSeekerT5+` | 29 / 0 | `CLIP` |
| [🔧 SD3 Negative Conditioning](ports-01.md#node-6) | `SD3NegativeConditioning+` | 2 / 0 | `CONDITIONING` |
| [🔧 SDXL CLIPTextEncode](ports-01.md#node-7) | `CLIPTextEncodeSDXL+` | 5 / 0 | `CONDITIONING` |

<a name="group-2"></a>

### essentials/image analysis

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image Enhance Difference](ports-01.md#node-8) | `ImageEnhanceDifference+` | 3 / 0 | `IMAGE` |

<a name="group-3"></a>

### essentials/image batch

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image Batch To List](ports-01.md#node-9) | `ImageBatchToList+` | 1 / 0 | `IMAGE` |
| [🔧 Image Expand Batch](ports-01.md#node-10) | `ImageExpandBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image From Batch](ports-02.md#node-11) | `ImageFromBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image List To Batch](ports-02.md#node-12) | `ImageListToBatch+` | 1 / 0 | `IMAGE` |
| [🔧 Images Batch Multiple](ports-02.md#node-13) | `ImageBatchMultiple+` | 2 / 4 | `IMAGE` |

<a name="group-4"></a>

### essentials/image manipulation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image Composite](ports-02.md#node-14) | `ImageComposite+` | 6 / 1 | `IMAGE` |
| [🔧 Image Composite From Mask Batch](ports-02.md#node-15) | `ImageCompositeFromMaskBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image Crop](ports-02.md#node-16) | `ImageCrop+` | 6 / 0 | `IMAGE` · `INT` |
| [🔧 Image Flip](ports-02.md#node-17) | `ImageFlip+` | 2 / 0 | `IMAGE` |
| [🔧 Image Random Transform](ports-02.md#node-18) | `ImageRandomTransform+` | 4 / 0 | `IMAGE` |
| [🔧 Image Remove Background](ports-02.md#node-19) | `ImageRemoveBackground+` | 2 / 0 | `IMAGE` · `MASK` |
| [🔧 Image Resize](ports-02.md#node-20) | `ImageResize+` | 7 / 0 | `IMAGE` · `INT` |
| [🔧 Image Seam Carving](ports-03.md#node-21) | `ImageSeamCarving+` | 5 / 2 | `IMAGE` |
| [🔧 Image Tile](ports-03.md#node-22) | `ImageTile+` | 6 / 0 | `IMAGE` · `INT` |
| [🔧 Image Untile](ports-03.md#node-23) | `ImageUntile+` | 5 / 0 | `IMAGE` |
| [🔧 InSPyReNet TransparentBG](ports-03.md#node-24) | `TransparentBGSession+` | 2 / 0 | `REMBG_SESSION` |
| [🔧 RemBG Session](ports-03.md#node-25) | `RemBGSession+` | 2 / 0 | `REMBG_SESSION` |

<a name="group-5"></a>

### essentials/image processing

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image Apply LUT](ports-03.md#node-26) | `ImageApplyLUT+` | 5 / 0 | `IMAGE` |
| [🔧 Image Color Match](ports-03.md#node-27) | `ImageColorMatch+` | 6 / 1 | `IMAGE` |
| [🔧 Image Color Match Adobe](ports-03.md#node-28) | `ImageColorMatchAdobe+` | 8 / 1 | `IMAGE` |
| [🔧 Image Contrast Adaptive Sharpening](ports-03.md#node-29) | `ImageCASharpening+` | 2 / 0 | `IMAGE` |
| [🔧 Image Desaturate](ports-03.md#node-30) | `ImageDesaturate+` | 3 / 0 | `IMAGE` |
| [🔧 Image Histogram Match](ports-04.md#node-31) | `ImageHistogramMatch+` | 5 / 0 | `IMAGE` |
| [🔧 Image Posterize](ports-04.md#node-32) | `ImagePosterize+` | 2 / 0 | `IMAGE` |
| [🔧 Image Smart Sharpen](ports-04.md#node-33) | `ImageSmartSharpen+` | 5 / 0 | `IMAGE` |
| [🔧 Pixelize](ports-04.md#node-34) | `PixelOEPixelize+` | 7 / 0 | `IMAGE` |

<a name="group-6"></a>

### essentials/image utils

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Get Image Size](ports-04.md#node-35) | `GetImageSize+` | 1 / 0 | `INT` |
| [🔧 Image Preview From Latent](ports-04.md#node-36) | `ImagePreviewFromLatent+` | 3 / 1 | `IMAGE` · `MASK` · `INT` |
| [🔧 Image Remove Alpha](ports-04.md#node-37) | `ImageRemoveAlpha+` | 1 / 0 | `IMAGE` |
| [🔧 Image To Device](ports-04.md#node-38) | `ImageToDevice+` | 2 / 0 | `IMAGE` |
| [🔧 Noise From Image](ports-04.md#node-39) | `NoiseFromImage+` | 10 / 1 | `IMAGE` |

<a name="group-7"></a>

### essentials/mask

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Mask Blur](ports-04.md#node-40) | `MaskBlur+` | 3 / 0 | `MASK` |
| [🔧 Mask Bounding Box](ports-05.md#node-41) | `MaskBoundingBox+` | 3 / 1 | `MASK` · `IMAGE` · `INT` |
| [🔧 Mask Fix](ports-05.md#node-42) | `MaskFix+` | 6 / 0 | `MASK` |
| [🔧 Mask Flip](ports-05.md#node-43) | `MaskFlip+` | 2 / 0 | `MASK` |
| [🔧 Mask From Color](ports-05.md#node-44) | `MaskFromColor+` | 5 / 0 | `MASK` |
| [🔧 Mask From List](ports-05.md#node-45) | `MaskFromList+` | 2 / 2 | `MASK` |
| [🔧 Mask From RGB/CMY/BW](ports-05.md#node-46) | `MaskFromRGBCMYBW+` | 4 / 0 | `MASK` |
| [🔧 Mask From Segmentation](ports-05.md#node-47) | `MaskFromSegmentation+` | 5 / 0 | `MASK` |
| [🔧 Mask Preview](ports-05.md#node-48) | `MaskPreview+` | 1 / 0 | `IMAGE` |
| [🔧 Mask Smooth](ports-05.md#node-49) | `MaskSmooth+` | 2 / 0 | `MASK` |
| [🔧 Transition Mask](ports-05.md#node-50) | `TransitionMask+` | 7 / 0 | `MASK` |

<a name="group-8"></a>

### essentials/mask batch

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Mask Batch](ports-06.md#node-51) | `MaskBatch+` | 2 / 0 | `MASK` |
| [🔧 Mask Expand Batch](ports-06.md#node-52) | `MaskExpandBatch+` | 3 / 0 | `MASK` |
| [🔧 Mask From Batch](ports-06.md#node-53) | `MaskFromBatch+` | 3 / 0 | `MASK` |

<a name="group-9"></a>

### essentials/sampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Flux Sampler Parameters](ports-06.md#node-54) | `FluxSamplerParams+` | 11 / 1 | `LATENT` · `SAMPLER_PARAMS` |
| [🔧 Guidance Timestep (experimental)](ports-06.md#node-55) | `GuidanceTimestepping+` | 4 / 0 | `MODEL` |
| [🔧 Inject Latent Noise](ports-06.md#node-56) | `InjectLatentNoise+` | 4 / 1 | `LATENT` |
| [🔧 KSampler Stochastic Variations](ports-06.md#node-57) | `KSamplerVariationsStochastic+` | 12 / 0 | `LATENT` |
| [🔧 KSampler Variations with Noise Injection](ports-06.md#node-58) | `KSamplerVariationsWithNoise+` | 12 / 0 | `LATENT` |
| [🔧 LoRA for Flux Parameters](ports-06.md#node-59) | `LorasForFluxParams+` | 2 / 0 | `LORA_PARAMS` |
| [🔧 Model Sampling SD3 Advanced](ports-06.md#node-60) | `ModelSamplingSD3Advanced+` | 4 / 0 | `MODEL` |
| [🔧 Plot Sampler Parameters](ports-07.md#node-61) | `PlotParameters+` | 7 / 0 | `IMAGE` |
| [🔧 Sampler Select Helper](ports-07.md#node-62) | `SamplerSelectHelper+` | 45 / 0 | `STRING` |
| [🔧 Scheduler Select Helper](ports-07.md#node-63) | `SchedulerSelectHelper+` | 9 / 0 | `STRING` |
| [🔧Text Encode for Sampler Params](ports-07.md#node-64) | `TextEncodeForSamplerParams+` | 2 / 0 | `CONDITIONING` |

<a name="group-10"></a>

### essentials/segmentation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Apply CLIPSeg](ports-07.md#node-65) | `ApplyCLIPSeg+` | 7 / 0 | `MASK` |
| [🔧 Load CLIPSeg Models](ports-07.md#node-66) | `LoadCLIPSegModels+` | 0 / 0 | `CLIP_SEG` |

<a name="group-11"></a>

### essentials/text

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Draw Text](ports-07.md#node-67) | `DrawText+` | 13 / 1 | `IMAGE` · `MASK` |

<a name="group-12"></a>

### essentials/utilities

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Batch Count](ports-07.md#node-68) | `BatchCount+` | 1 / 0 | `INT` |
| [🔧 Console Debug](ports-07.md#node-69) | `ConsoleDebug+` | 1 / 1 | Output node |
| [🔧 Debug Tensor Shape](ports-07.md#node-70) | `DebugTensorShape+` | 1 / 0 | Output node |
| [🔧 Display Any](ports-08.md#node-71) | `DisplayAny` | 2 / 0 | `STRING` |
| [🔧 Empty Latent Size Picker](ports-08.md#node-72) | `SDXLEmptyLatentSizePicker+` | 4 / 0 | `LATENT` · `INT` |
| [🔧 Model Compile](ports-08.md#node-73) | `ModelCompile+` | 4 / 0 | `MODEL` |
| [🔧 Remove Latent Mask](ports-08.md#node-74) | `RemoveLatentMask+` | 1 / 0 | `LATENT` |
| [🔧 Simple Comparison](ports-08.md#node-75) | `SimpleComparison+` | 3 / 0 | `BOOLEAN` |
| [🔧 Simple Condition](ports-08.md#node-76) | `SimpleCondition+` | 2 / 1 | `*` |
| [🔧 Simple Math](ports-08.md#node-77) | `SimpleMath+` | 1 / 3 | `INT` · `FLOAT` |
| [🔧 Simple Math Boolean](ports-08.md#node-78) | `SimpleMathBoolean+` | 1 / 0 | `BOOLEAN` |
| [🔧 Simple Math Condition](ports-08.md#node-79) | `SimpleMathCondition+` | 3 / 3 | `INT` · `FLOAT` |
| [🔧 Simple Math Dual](ports-08.md#node-80) | `SimpleMathDual+` | 2 / 4 | `INT` · `FLOAT` |
| [🔧 Simple Math Float](ports-09.md#node-81) | `SimpleMathFloat+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Int](ports-09.md#node-82) | `SimpleMathInt+` | 1 / 0 | `INT` |
| [🔧 Simple Math Percent](ports-09.md#node-83) | `SimpleMathPercent+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Slider](ports-09.md#node-84) | `SimpleMathSlider+` | 4 / 0 | `FLOAT` · `INT` |
| [🔧 Simple Math Slider low-res](ports-09.md#node-85) | `SimpleMathSliderLowRes+` | 4 / 0 | `FLOAT` · `INT` |
