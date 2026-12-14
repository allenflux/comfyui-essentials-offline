# Essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔧 Plot Sampler Parameters](#node-61) | `PlotParameters+` | 7 / 0 | `IMAGE` |
| [🔧 Sampler Select Helper](#node-62) | `SamplerSelectHelper+` | 45 / 0 | `STRING` |
| [🔧 Scheduler Select Helper](#node-63) | `SchedulerSelectHelper+` | 9 / 0 | `STRING` |
| [🔧Text Encode for Sampler Params](#node-64) | `TextEncodeForSamplerParams+` | 2 / 0 | `CONDITIONING` |
| [🔧 Apply CLIPSeg](#node-65) | `ApplyCLIPSeg+` | 7 / 0 | `MASK` |
| [🔧 Load CLIPSeg Models](#node-66) | `LoadCLIPSegModels+` | 0 / 0 | `CLIP_SEG` |
| [🔧 Draw Text](#node-67) | `DrawText+` | 13 / 1 | `IMAGE` · `MASK` |
| [🔧 Batch Count](#node-68) | `BatchCount+` | 1 / 0 | `INT` |
| [🔧 Console Debug](#node-69) | `ConsoleDebug+` | 1 / 1 | 执行终点 |
| [🔧 Debug Tensor Shape](#node-70) | `DebugTensorShape+` | 1 / 0 | 执行终点 |

<a name="node-61"></a>

### 🔧 Plot Sampler Parameters

工作流标识 `PlotParameters+`　·　菜单 `essentials/sampling`

![🔧 Plot Sampler Parameters · 接线图](art/node-061.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `params` | `SAMPLER_PARAMS` | — |
| 必填 | `order_by` | `COMBO` | 下拉选项 |
| 必填 | `cols_value` | `COMBO` | 下拉选项 |
| 必填 | `cols_num` | `INT` | -1 ～ 1024 |
| 必填 | `add_prompt` | `COMBO` | 下拉选项 |
| 必填 | `add_params` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-62"></a>

### 🔧 Sampler Select Helper

工作流标识 `SamplerSelectHelper+`　·　菜单 `essentials/sampling`

![🔧 Sampler Select Helper · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `euler` | `BOOLEAN` | 布尔值 |
| 必填 | `euler_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `euler_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `euler_ancestral_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `heun` | `BOOLEAN` | 布尔值 |
| 必填 | `heunpp2` | `BOOLEAN` | 布尔值 |
| 必填 | `exp_heun_2_x0` | `BOOLEAN` | 布尔值 |
| 必填 | `exp_heun_2_x0_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_2` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_2_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `lms` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_fast` | `BOOLEAN` | 布尔值 |
| 必填 | `dpm_adaptive` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2s_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2s_ancestral_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_sde_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde_heun` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_2m_sde_heun_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_3m_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `dpmpp_3m_sde_gpu` | `BOOLEAN` | 布尔值 |
| 必填 | `ddpm` | `BOOLEAN` | 布尔值 |
| 必填 | `lcm` | `BOOLEAN` | 布尔值 |
| 必填 | `ipndm` | `BOOLEAN` | 布尔值 |
| 必填 | `ipndm_v` | `BOOLEAN` | 布尔值 |
| 必填 | `deis` | `BOOLEAN` | 布尔值 |
| 必填 | `cfgpp_ud10_ab` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep_ancestral` | `BOOLEAN` | 布尔值 |
| 必填 | `res_multistep_ancestral_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `gradient_estimation` | `BOOLEAN` | 布尔值 |
| 必填 | `gradient_estimation_cfg_pp` | `BOOLEAN` | 布尔值 |
| 必填 | `er_sde` | `BOOLEAN` | 布尔值 |
| 必填 | `seeds_2` | `BOOLEAN` | 布尔值 |
| 必填 | `seeds_3` | `BOOLEAN` | 布尔值 |
| 必填 | `sa_solver` | `BOOLEAN` | 布尔值 |
| 必填 | `sa_solver_pece` | `BOOLEAN` | 布尔值 |
| 必填 | `ddim` | `BOOLEAN` | 布尔值 |
| 必填 | `uni_pc` | `BOOLEAN` | 布尔值 |
| 必填 | `uni_pc_bh2` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-63"></a>

### 🔧 Scheduler Select Helper

工作流标识 `SchedulerSelectHelper+`　·　菜单 `essentials/sampling`

![🔧 Scheduler Select Helper · 接线图](art/node-063.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `simple` | `BOOLEAN` | 布尔值 |
| 必填 | `sgm_uniform` | `BOOLEAN` | 布尔值 |
| 必填 | `karras` | `BOOLEAN` | 布尔值 |
| 必填 | `exponential` | `BOOLEAN` | 布尔值 |
| 必填 | `ddim_uniform` | `BOOLEAN` | 布尔值 |
| 必填 | `beta` | `BOOLEAN` | 布尔值 |
| 必填 | `normal` | `BOOLEAN` | 布尔值 |
| 必填 | `linear_quadratic` | `BOOLEAN` | 布尔值 |
| 必填 | `kl_optimal` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-64"></a>

### 🔧Text Encode for Sampler Params

工作流标识 `TextEncodeForSamplerParams+`　·　菜单 `essentials/sampling`

![🔧Text Encode for Sampler Params · 接线图](art/node-064.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-65"></a>

### 🔧 Apply CLIPSeg

工作流标识 `ApplyCLIPSeg+`　·　菜单 `essentials/segmentation`

![🔧 Apply CLIPSeg · 接线图](art/node-065.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_seg` | `CLIP_SEG` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `prompt` | `STRING` | 文本 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `smooth` | `INT` | 0 ～ 32 |
| 必填 | `dilate` | `INT` | -32 ～ 32 |
| 必填 | `blur` | `INT` | 0 ～ 64 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-66"></a>

### 🔧 Load CLIPSeg Models

工作流标识 `LoadCLIPSegModels+`　·　菜单 `essentials/segmentation`

![🔧 Load CLIPSeg Models · 接线图](art/node-066.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `CLIP_SEG` | `CLIP_SEG` | — |

<a name="node-67"></a>

### 🔧 Draw Text

工作流标识 `DrawText+`　·　菜单 `essentials/text`

![🔧 Draw Text · 接线图](art/node-067.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `size` | `INT` | 1 ～ 9999 |
| 必填 | `color` | `STRING` | 文本 |
| 必填 | `background_color` | `STRING` | 文本 |
| 必填 | `shadow_distance` | `INT` | 0 ～ 100 |
| 必填 | `shadow_blur` | `INT` | 0 ～ 100 |
| 必填 | `shadow_color` | `STRING` | 文本 |
| 必填 | `horizontal_align` | `COMBO` | 下拉选项 |
| 必填 | `vertical_align` | `COMBO` | 下拉选项 |
| 必填 | `offset_x` | `INT` | -16384 ～ 16384 |
| 必填 | `offset_y` | `INT` | -16384 ～ 16384 |
| 必填 | `direction` | `COMBO` | `ltr` / `rtl` |
| 可选 | `img_composite` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-68"></a>

### 🔧 Batch Count

工作流标识 `BatchCount+`　·　菜单 `essentials/utilities`

![🔧 Batch Count · 接线图](art/node-068.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch` | `*` | 通配类型 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-69"></a>

### 🔧 Console Debug

工作流标识 `ConsoleDebug+`　·　菜单 `essentials/utilities`

![🔧 Console Debug · 接线图](art/node-069.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `*` | 通配类型 |
| 可选 | `prefix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-70"></a>

### 🔧 Debug Tensor Shape

工作流标识 `DebugTensorShape+`　·　菜单 `essentials/utilities`

![🔧 Debug Tensor Shape · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tensor` | `*` | 通配类型 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
