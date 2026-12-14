# ComfyUI\_essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔧 Cond Combine Multiple](#node-1) | `ConditioningCombineMultiple+` | 2 / 3 | `CONDITIONING` |
| [🔧 Flux Attention Seeker](#node-2) | `FluxAttentionSeeker+` | 41 / 0 | `CLIP` |
| [🔧 Flux Model Blocks Buster](#node-3) | `FluxBlocksBuster+` | 2 / 0 | `MODEL` · `STRING` |
| [🔧 SD3 Attention Seeker L/G](#node-4) | `SD3AttentionSeekerLG+` | 49 / 0 | `CLIP` |
| [🔧 SD3 Attention Seeker T5](#node-5) | `SD3AttentionSeekerT5+` | 29 / 0 | `CLIP` |
| [🔧 SD3 Negative Conditioning](#node-6) | `SD3NegativeConditioning+` | 2 / 0 | `CONDITIONING` |
| [🔧 SDXL CLIPTextEncode](#node-7) | `CLIPTextEncodeSDXL+` | 5 / 0 | `CONDITIONING` |
| [🔧 Image Enhance Difference](#node-8) | `ImageEnhanceDifference+` | 3 / 0 | `IMAGE` |
| [🔧 Image Batch To List](#node-9) | `ImageBatchToList+` | 1 / 0 | `IMAGE` |
| [🔧 Image Expand Batch](#node-10) | `ImageExpandBatch+` | 3 / 0 | `IMAGE` |

<a name="node-1"></a>

### 🔧 Cond Combine Multiple

工作流标识 `ConditioningCombineMultiple+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["Cond Combine Multiple"]
    A["conditioning_1 · CONDITIONING<br/>conditioning_2 · CONDITIONING"] -->|必填| N
    B["conditioning_3 · CONDITIONING<br/>conditioning_4 · CONDITIONING<br/>conditioning_5 · CONDITIONING"] -->|可选| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_3` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_4` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_5` | `CONDITIONING` | 条件数据 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-2"></a>

### 🔧 Flux Attention Seeker

工作流标识 `FluxAttentionSeeker+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["Flux Attention Seeker"]
    A["clip · CLIP<br/>apply_to_query · BOOLEAN<br/>apply_to_key · BOOLEAN<br/>apply_to_value · BOOLEAN<br/>另有 37 项"] -->|必填| N
    N -->|输出| Z["CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `apply_to_query` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_key` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_value` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_out` | `BOOLEAN` | 布尔值 |
| 必填 | `clip_l_0` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_1` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_2` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_3` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_4` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_5` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_6` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_7` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_8` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_9` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_10` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_11` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_0` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_1` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_2` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_3` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_4` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_5` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_6` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_7` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_8` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_9` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_10` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_11` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_12` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_13` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_14` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_15` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_16` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_17` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_18` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_19` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_20` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_21` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_22` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_23` | `FLOAT` | 0 ～ 5 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-3"></a>

### 🔧 Flux Model Blocks Buster

工作流标识 `FluxBlocksBuster+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["Flux Model Blocks Buster"]
    A["model · MODEL<br/>blocks · STRING"] -->|必填| N
    N -->|输出| Z["MODEL<br/>patched_blocks · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `blocks` | `STRING` | 文本 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `patched_blocks` | `STRING` | 文本 |

<a name="node-4"></a>

### 🔧 SD3 Attention Seeker L/G

工作流标识 `SD3AttentionSeekerLG+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["SD3 Attention Seeker L/G"]
    A["clip · CLIP<br/>apply_to_query · BOOLEAN<br/>apply_to_key · BOOLEAN<br/>apply_to_value · BOOLEAN<br/>另有 45 项"] -->|必填| N
    N -->|输出| Z["CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `apply_to_query` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_key` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_value` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_out` | `BOOLEAN` | 布尔值 |
| 必填 | `clip_l_0` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_1` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_2` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_3` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_4` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_5` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_6` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_7` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_8` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_9` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_10` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_l_11` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_0` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_1` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_2` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_3` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_4` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_5` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_6` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_7` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_8` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_9` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_10` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_11` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_12` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_13` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_14` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_15` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_16` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_17` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_18` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_19` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_20` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_21` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_22` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_23` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_24` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_25` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_26` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_27` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_28` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_29` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_30` | `FLOAT` | 0 ～ 5 |
| 必填 | `clip_g_31` | `FLOAT` | 0 ～ 5 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-5"></a>

### 🔧 SD3 Attention Seeker T5

工作流标识 `SD3AttentionSeekerT5+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["SD3 Attention Seeker T5"]
    A["clip · CLIP<br/>apply_to_query · BOOLEAN<br/>apply_to_key · BOOLEAN<br/>apply_to_value · BOOLEAN<br/>另有 25 项"] -->|必填| N
    N -->|输出| Z["CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `apply_to_query` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_key` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_value` | `BOOLEAN` | 布尔值 |
| 必填 | `apply_to_out` | `BOOLEAN` | 布尔值 |
| 必填 | `t5xxl_0` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_1` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_2` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_3` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_4` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_5` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_6` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_7` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_8` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_9` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_10` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_11` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_12` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_13` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_14` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_15` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_16` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_17` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_18` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_19` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_20` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_21` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_22` | `FLOAT` | 0 ～ 5 |
| 必填 | `t5xxl_23` | `FLOAT` | 0 ～ 5 |
| 输出 1 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-6"></a>

### 🔧 SD3 Negative Conditioning

工作流标识 `SD3NegativeConditioning+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["SD3 Negative Conditioning"]
    A["conditioning · CONDITIONING<br/>end · FLOAT"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `end` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-7"></a>

### 🔧 SDXL CLIPTextEncode

工作流标识 `CLIPTextEncodeSDXL+`　·　菜单 `essentials/conditioning`

```mermaid
flowchart LR
    N["SDXL CLIPTextEncode"]
    A["width · INT<br/>height · INT<br/>size_cond_factor · INT<br/>text · STRING<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `size_cond_factor` | `INT` | 1 ～ 16 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-8"></a>

### 🔧 Image Enhance Difference

工作流标识 `ImageEnhanceDifference+`　·　菜单 `essentials/image analysis`

```mermaid
flowchart LR
    N["Image Enhance Difference"]
    A["image1 · IMAGE<br/>image2 · IMAGE<br/>exponent · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 必填 | `exponent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-9"></a>

### 🔧 Image Batch To List

工作流标识 `ImageBatchToList+`　·　菜单 `essentials/image batch`

```mermaid
flowchart LR
    N["Image Batch To List"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 列表 |

<a name="node-10"></a>

### 🔧 Image Expand Batch

工作流标识 `ImageExpandBatch+`　·　菜单 `essentials/image batch`

```mermaid
flowchart LR
    N["Image Expand Batch"]
    A["image · IMAGE<br/>size · INT<br/>method · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `size` | `INT` | 整数 |
| 必填 | `method` | `COMBO` | `expand` / `repeat all` / `repeat first` / `repeat last` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
