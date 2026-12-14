# ComfyUI\_essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔧 Mask Batch](#node-51) | `MaskBatch+` | 2 / 0 | `MASK` |
| [🔧 Mask Expand Batch](#node-52) | `MaskExpandBatch+` | 3 / 0 | `MASK` |
| [🔧 Mask From Batch](#node-53) | `MaskFromBatch+` | 3 / 0 | `MASK` |
| [🔧 Flux Sampler Parameters](#node-54) | `FluxSamplerParams+` | 11 / 1 | `LATENT` · `SAMPLER_PARAMS` |
| [🔧 Guidance Timestep (experimental)](#node-55) | `GuidanceTimestepping+` | 4 / 0 | `MODEL` |
| [🔧 Inject Latent Noise](#node-56) | `InjectLatentNoise+` | 4 / 1 | `LATENT` |
| [🔧 KSampler Stochastic Variations](#node-57) | `KSamplerVariationsStochastic+` | 12 / 0 | `LATENT` |
| [🔧 KSampler Variations with Noise Injection](#node-58) | `KSamplerVariationsWithNoise+` | 12 / 0 | `LATENT` |
| [🔧 LoRA for Flux Parameters](#node-59) | `LorasForFluxParams+` | 2 / 0 | `LORA_PARAMS` |
| [🔧 Model Sampling SD3 Advanced](#node-60) | `ModelSamplingSD3Advanced+` | 4 / 0 | `MODEL` |

<a name="node-51"></a>

### 🔧 Mask Batch

工作流标识 `MaskBatch+`　·　菜单 `essentials/mask batch`

```mermaid
flowchart LR
    N["Mask Batch"]
    A["mask1 · MASK<br/>mask2 · MASK"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask1` | `MASK` | 遮罩 |
| 必填 | `mask2` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-52"></a>

### 🔧 Mask Expand Batch

工作流标识 `MaskExpandBatch+`　·　菜单 `essentials/mask batch`

```mermaid
flowchart LR
    N["Mask Expand Batch"]
    A["mask · MASK<br/>size · INT<br/>method · COMBO"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `size` | `INT` | 整数 |
| 必填 | `method` | `COMBO` | `expand` / `repeat all` / `repeat first` / `repeat last` |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-53"></a>

### 🔧 Mask From Batch

工作流标识 `MaskFromBatch+`　·　菜单 `essentials/mask batch`

```mermaid
flowchart LR
    N["Mask From Batch"]
    A["mask · MASK<br/>start · INT<br/>length · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `start` | `INT` | 整数 |
| 必填 | `length` | `INT` | 整数 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-54"></a>

### 🔧 Flux Sampler Parameters

工作流标识 `FluxSamplerParams+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["Flux Sampler Parameters"]
    A["model · MODEL<br/>conditioning · CONDITIONING<br/>latent_image · LATENT<br/>seed · STRING<br/>另有 7 项"] -->|必填| N
    B["loras · LORA_PARAMS"] -->|可选| N
    N -->|输出| Z["latent · LATENT<br/>params · SAMPLER_PARAMS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `seed` | `STRING` | 文本 |
| 必填 | `sampler` | `STRING` | 文本 |
| 必填 | `scheduler` | `STRING` | 文本 |
| 必填 | `steps` | `STRING` | 文本 |
| 必填 | `guidance` | `STRING` | 文本 |
| 必填 | `max_shift` | `STRING` | 文本 |
| 必填 | `base_shift` | `STRING` | 文本 |
| 必填 | `denoise` | `STRING` | 文本 |
| 可选 | `loras` | `LORA_PARAMS` | — |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `params` | `SAMPLER_PARAMS` | — |

<a name="node-55"></a>

### 🔧 Guidance Timestep (experimental)

工作流标识 `GuidanceTimestepping+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["Guidance Timestep (experimental)"]
    A["model · MODEL<br/>value · FLOAT<br/>start_at · FLOAT<br/>end_at · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `start_at` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_at` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-56"></a>

### 🔧 Inject Latent Noise

工作流标识 `InjectLatentNoise+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["Inject Latent Noise"]
    A["latent · LATENT<br/>noise_seed · INT<br/>noise_strength · FLOAT<br/>normalize · COMBO"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `noise_strength` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `normalize` | `COMBO` | 下拉选项 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-57"></a>

### 🔧 KSampler Stochastic Variations

工作流标识 `KSamplerVariationsStochastic+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["KSampler Stochastic Variations"]
    A["model · MODEL<br/>latent_image · LATENT<br/>noise_seed · INT<br/>steps · INT<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `variation_seed` | `INT:seed` | — |
| 必填 | `variation_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cfg_scale` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-58"></a>

### 🔧 KSampler Variations with Noise Injection

工作流标识 `KSamplerVariationsWithNoise+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["KSampler Variations with Noise Injection"]
    A["model · MODEL<br/>latent_image · LATENT<br/>main_seed · INT seed<br/>steps · INT<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `main_seed` | `INT:seed` | — |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `variation_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `variation_seed` | `INT:seed` | — |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-59"></a>

### 🔧 LoRA for Flux Parameters

工作流标识 `LorasForFluxParams+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["LoRA for Flux Parameters"]
    A["lora_1 · COMBO<br/>strength_model_1 · STRING"] -->|必填| N
    N -->|输出| Z["LORA_PARAMS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_1` | `COMBO` | 下拉选项 |
| 必填 | `strength_model_1` | `STRING` | 文本 |
| 输出 1 | `LORA_PARAMS` | `LORA_PARAMS` | — |

<a name="node-60"></a>

### 🔧 Model Sampling SD3 Advanced

工作流标识 `ModelSamplingSD3Advanced+`　·　菜单 `essentials/sampling`

```mermaid
flowchart LR
    N["Model Sampling SD3 Advanced"]
    A["model · MODEL<br/>shift · FLOAT<br/>cut_off · FLOAT<br/>shift_multiplier · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `cut_off` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `shift_multiplier` | `FLOAT` | 0 ～ 10 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
