# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Plot Sampler Parameters](#node-61) | `PlotParameters+` | 7 / 0 | `IMAGE` |
| [🔧 Sampler Select Helper](#node-62) | `SamplerSelectHelper+` | 45 / 0 | `STRING` |
| [🔧 Scheduler Select Helper](#node-63) | `SchedulerSelectHelper+` | 9 / 0 | `STRING` |
| [🔧Text Encode for Sampler Params](#node-64) | `TextEncodeForSamplerParams+` | 2 / 0 | `CONDITIONING` |
| [🔧 Apply CLIPSeg](#node-65) | `ApplyCLIPSeg+` | 7 / 0 | `MASK` |
| [🔧 Load CLIPSeg Models](#node-66) | `LoadCLIPSegModels+` | 0 / 0 | `CLIP_SEG` |
| [🔧 Draw Text](#node-67) | `DrawText+` | 13 / 1 | `IMAGE` · `MASK` |
| [🔧 Batch Count](#node-68) | `BatchCount+` | 1 / 0 | `INT` |
| [🔧 Console Debug](#node-69) | `ConsoleDebug+` | 1 / 1 | Output node |
| [🔧 Debug Tensor Shape](#node-70) | `DebugTensorShape+` | 1 / 0 | Output node |

<a name="node-61"></a>

### 🔧 Plot Sampler Parameters

Workflow ID `PlotParameters+` · Menu `essentials/sampling`

![🔧 Plot Sampler Parameters · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `params` | `SAMPLER_PARAMS` | — |
| Required | `order_by` | `COMBO` | Dropdown |
| Required | `cols_value` | `COMBO` | Dropdown |
| Required | `cols_num` | `INT` | -1 to 1024 |
| Required | `add_prompt` | `COMBO` | Dropdown |
| Required | `add_params` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-62"></a>

### 🔧 Sampler Select Helper

Workflow ID `SamplerSelectHelper+` · Menu `essentials/sampling`

![🔧 Sampler Select Helper · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `euler` | `BOOLEAN` | Boolean |
| Required | `euler_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `euler_ancestral` | `BOOLEAN` | Boolean |
| Required | `euler_ancestral_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `heun` | `BOOLEAN` | Boolean |
| Required | `heunpp2` | `BOOLEAN` | Boolean |
| Required | `exp_heun_2_x0` | `BOOLEAN` | Boolean |
| Required | `exp_heun_2_x0_sde` | `BOOLEAN` | Boolean |
| Required | `dpm_2` | `BOOLEAN` | Boolean |
| Required | `dpm_2_ancestral` | `BOOLEAN` | Boolean |
| Required | `lms` | `BOOLEAN` | Boolean |
| Required | `dpm_fast` | `BOOLEAN` | Boolean |
| Required | `dpm_adaptive` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2s_ancestral` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2s_ancestral_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `dpmpp_sde` | `BOOLEAN` | Boolean |
| Required | `dpmpp_sde_gpu` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde_gpu` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde_heun` | `BOOLEAN` | Boolean |
| Required | `dpmpp_2m_sde_heun_gpu` | `BOOLEAN` | Boolean |
| Required | `dpmpp_3m_sde` | `BOOLEAN` | Boolean |
| Required | `dpmpp_3m_sde_gpu` | `BOOLEAN` | Boolean |
| Required | `ddpm` | `BOOLEAN` | Boolean |
| Required | `lcm` | `BOOLEAN` | Boolean |
| Required | `ipndm` | `BOOLEAN` | Boolean |
| Required | `ipndm_v` | `BOOLEAN` | Boolean |
| Required | `deis` | `BOOLEAN` | Boolean |
| Required | `cfgpp_ud10_ab` | `BOOLEAN` | Boolean |
| Required | `res_multistep` | `BOOLEAN` | Boolean |
| Required | `res_multistep_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `res_multistep_ancestral` | `BOOLEAN` | Boolean |
| Required | `res_multistep_ancestral_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `gradient_estimation` | `BOOLEAN` | Boolean |
| Required | `gradient_estimation_cfg_pp` | `BOOLEAN` | Boolean |
| Required | `er_sde` | `BOOLEAN` | Boolean |
| Required | `seeds_2` | `BOOLEAN` | Boolean |
| Required | `seeds_3` | `BOOLEAN` | Boolean |
| Required | `sa_solver` | `BOOLEAN` | Boolean |
| Required | `sa_solver_pece` | `BOOLEAN` | Boolean |
| Required | `ddim` | `BOOLEAN` | Boolean |
| Required | `uni_pc` | `BOOLEAN` | Boolean |
| Required | `uni_pc_bh2` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-63"></a>

### 🔧 Scheduler Select Helper

Workflow ID `SchedulerSelectHelper+` · Menu `essentials/sampling`

![🔧 Scheduler Select Helper · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `simple` | `BOOLEAN` | Boolean |
| Required | `sgm_uniform` | `BOOLEAN` | Boolean |
| Required | `karras` | `BOOLEAN` | Boolean |
| Required | `exponential` | `BOOLEAN` | Boolean |
| Required | `ddim_uniform` | `BOOLEAN` | Boolean |
| Required | `beta` | `BOOLEAN` | Boolean |
| Required | `normal` | `BOOLEAN` | Boolean |
| Required | `linear_quadratic` | `BOOLEAN` | Boolean |
| Required | `kl_optimal` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-64"></a>

### 🔧Text Encode for Sampler Params

Workflow ID `TextEncodeForSamplerParams+` · Menu `essentials/sampling`

![🔧Text Encode for Sampler Params · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-65"></a>

### 🔧 Apply CLIPSeg

Workflow ID `ApplyCLIPSeg+` · Menu `essentials/segmentation`

![🔧 Apply CLIPSeg · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_seg` | `CLIP_SEG` | — |
| Required | `image` | `IMAGE` | Image batch |
| Required | `prompt` | `STRING` | Text |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `smooth` | `INT` | 0 to 32 |
| Required | `dilate` | `INT` | -32 to 32 |
| Required | `blur` | `INT` | 0 to 64 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-66"></a>

### 🔧 Load CLIPSeg Models

Workflow ID `LoadCLIPSegModels+` · Menu `essentials/segmentation`

![🔧 Load CLIPSeg Models · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `CLIP_SEG` | `CLIP_SEG` | — |

<a name="node-67"></a>

### 🔧 Draw Text

Workflow ID `DrawText+` · Menu `essentials/text`

![🔧 Draw Text · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `size` | `INT` | 1 to 9999 |
| Required | `color` | `STRING` | Text |
| Required | `background_color` | `STRING` | Text |
| Required | `shadow_distance` | `INT` | 0 to 100 |
| Required | `shadow_blur` | `INT` | 0 to 100 |
| Required | `shadow_color` | `STRING` | Text |
| Required | `horizontal_align` | `COMBO` | Dropdown |
| Required | `vertical_align` | `COMBO` | Dropdown |
| Required | `offset_x` | `INT` | -16384 to 16384 |
| Required | `offset_y` | `INT` | -16384 to 16384 |
| Required | `direction` | `COMBO` | `ltr` / `rtl` |
| Optional | `img_composite` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-68"></a>

### 🔧 Batch Count

Workflow ID `BatchCount+` · Menu `essentials/utilities`

![🔧 Batch Count · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch` | `*` | Wildcard |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-69"></a>

### 🔧 Console Debug

Workflow ID `ConsoleDebug+` · Menu `essentials/utilities`

![🔧 Console Debug · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `*` | Wildcard |
| Optional | `prefix` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-70"></a>

### 🔧 Debug Tensor Shape

Workflow ID `DebugTensorShape+` · Menu `essentials/utilities`

![🔧 Debug Tensor Shape · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tensor` | `*` | Wildcard |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
