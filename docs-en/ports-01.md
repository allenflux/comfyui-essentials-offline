# Essentials · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ConditioningCombineMultiple+` · Menu `essentials/conditioning`

![🔧 Cond Combine Multiple · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `conditioning_2` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_3` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_4` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_5` | `CONDITIONING` | Conditioning |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-2"></a>

### 🔧 Flux Attention Seeker

Workflow ID `FluxAttentionSeeker+` · Menu `essentials/conditioning`

![🔧 Flux Attention Seeker · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `apply_to_query` | `BOOLEAN` | Boolean |
| Required | `apply_to_key` | `BOOLEAN` | Boolean |
| Required | `apply_to_value` | `BOOLEAN` | Boolean |
| Required | `apply_to_out` | `BOOLEAN` | Boolean |
| Required | `clip_l_0` | `FLOAT` | 0 to 5 |
| Required | `clip_l_1` | `FLOAT` | 0 to 5 |
| Required | `clip_l_2` | `FLOAT` | 0 to 5 |
| Required | `clip_l_3` | `FLOAT` | 0 to 5 |
| Required | `clip_l_4` | `FLOAT` | 0 to 5 |
| Required | `clip_l_5` | `FLOAT` | 0 to 5 |
| Required | `clip_l_6` | `FLOAT` | 0 to 5 |
| Required | `clip_l_7` | `FLOAT` | 0 to 5 |
| Required | `clip_l_8` | `FLOAT` | 0 to 5 |
| Required | `clip_l_9` | `FLOAT` | 0 to 5 |
| Required | `clip_l_10` | `FLOAT` | 0 to 5 |
| Required | `clip_l_11` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_0` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_1` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_2` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_3` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_4` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_5` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_6` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_7` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_8` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_9` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_10` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_11` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_12` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_13` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_14` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_15` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_16` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_17` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_18` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_19` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_20` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_21` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_22` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_23` | `FLOAT` | 0 to 5 |
| Output 1 | `CLIP` | `CLIP` | Text encoder |

<a name="node-3"></a>

### 🔧 Flux Model Blocks Buster

Workflow ID `FluxBlocksBuster+` · Menu `essentials/conditioning`

![🔧 Flux Model Blocks Buster · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `blocks` | `STRING` | Text |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `patched_blocks` | `STRING` | Text |

<a name="node-4"></a>

### 🔧 SD3 Attention Seeker L/G

Workflow ID `SD3AttentionSeekerLG+` · Menu `essentials/conditioning`

![🔧 SD3 Attention Seeker L/G · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `apply_to_query` | `BOOLEAN` | Boolean |
| Required | `apply_to_key` | `BOOLEAN` | Boolean |
| Required | `apply_to_value` | `BOOLEAN` | Boolean |
| Required | `apply_to_out` | `BOOLEAN` | Boolean |
| Required | `clip_l_0` | `FLOAT` | 0 to 5 |
| Required | `clip_l_1` | `FLOAT` | 0 to 5 |
| Required | `clip_l_2` | `FLOAT` | 0 to 5 |
| Required | `clip_l_3` | `FLOAT` | 0 to 5 |
| Required | `clip_l_4` | `FLOAT` | 0 to 5 |
| Required | `clip_l_5` | `FLOAT` | 0 to 5 |
| Required | `clip_l_6` | `FLOAT` | 0 to 5 |
| Required | `clip_l_7` | `FLOAT` | 0 to 5 |
| Required | `clip_l_8` | `FLOAT` | 0 to 5 |
| Required | `clip_l_9` | `FLOAT` | 0 to 5 |
| Required | `clip_l_10` | `FLOAT` | 0 to 5 |
| Required | `clip_l_11` | `FLOAT` | 0 to 5 |
| Required | `clip_g_0` | `FLOAT` | 0 to 5 |
| Required | `clip_g_1` | `FLOAT` | 0 to 5 |
| Required | `clip_g_2` | `FLOAT` | 0 to 5 |
| Required | `clip_g_3` | `FLOAT` | 0 to 5 |
| Required | `clip_g_4` | `FLOAT` | 0 to 5 |
| Required | `clip_g_5` | `FLOAT` | 0 to 5 |
| Required | `clip_g_6` | `FLOAT` | 0 to 5 |
| Required | `clip_g_7` | `FLOAT` | 0 to 5 |
| Required | `clip_g_8` | `FLOAT` | 0 to 5 |
| Required | `clip_g_9` | `FLOAT` | 0 to 5 |
| Required | `clip_g_10` | `FLOAT` | 0 to 5 |
| Required | `clip_g_11` | `FLOAT` | 0 to 5 |
| Required | `clip_g_12` | `FLOAT` | 0 to 5 |
| Required | `clip_g_13` | `FLOAT` | 0 to 5 |
| Required | `clip_g_14` | `FLOAT` | 0 to 5 |
| Required | `clip_g_15` | `FLOAT` | 0 to 5 |
| Required | `clip_g_16` | `FLOAT` | 0 to 5 |
| Required | `clip_g_17` | `FLOAT` | 0 to 5 |
| Required | `clip_g_18` | `FLOAT` | 0 to 5 |
| Required | `clip_g_19` | `FLOAT` | 0 to 5 |
| Required | `clip_g_20` | `FLOAT` | 0 to 5 |
| Required | `clip_g_21` | `FLOAT` | 0 to 5 |
| Required | `clip_g_22` | `FLOAT` | 0 to 5 |
| Required | `clip_g_23` | `FLOAT` | 0 to 5 |
| Required | `clip_g_24` | `FLOAT` | 0 to 5 |
| Required | `clip_g_25` | `FLOAT` | 0 to 5 |
| Required | `clip_g_26` | `FLOAT` | 0 to 5 |
| Required | `clip_g_27` | `FLOAT` | 0 to 5 |
| Required | `clip_g_28` | `FLOAT` | 0 to 5 |
| Required | `clip_g_29` | `FLOAT` | 0 to 5 |
| Required | `clip_g_30` | `FLOAT` | 0 to 5 |
| Required | `clip_g_31` | `FLOAT` | 0 to 5 |
| Output 1 | `CLIP` | `CLIP` | Text encoder |

<a name="node-5"></a>

### 🔧 SD3 Attention Seeker T5

Workflow ID `SD3AttentionSeekerT5+` · Menu `essentials/conditioning`

![🔧 SD3 Attention Seeker T5 · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `apply_to_query` | `BOOLEAN` | Boolean |
| Required | `apply_to_key` | `BOOLEAN` | Boolean |
| Required | `apply_to_value` | `BOOLEAN` | Boolean |
| Required | `apply_to_out` | `BOOLEAN` | Boolean |
| Required | `t5xxl_0` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_1` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_2` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_3` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_4` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_5` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_6` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_7` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_8` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_9` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_10` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_11` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_12` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_13` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_14` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_15` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_16` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_17` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_18` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_19` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_20` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_21` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_22` | `FLOAT` | 0 to 5 |
| Required | `t5xxl_23` | `FLOAT` | 0 to 5 |
| Output 1 | `CLIP` | `CLIP` | Text encoder |

<a name="node-6"></a>

### 🔧 SD3 Negative Conditioning

Workflow ID `SD3NegativeConditioning+` · Menu `essentials/conditioning`

![🔧 SD3 Negative Conditioning · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `end` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-7"></a>

### 🔧 SDXL CLIPTextEncode

Workflow ID `CLIPTextEncodeSDXL+` · Menu `essentials/conditioning`

![🔧 SDXL CLIPTextEncode · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `size_cond_factor` | `INT` | 1 to 16 |
| Required | `text` | `STRING` | Text |
| Required | `clip` | `CLIP` | Text encoder |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-8"></a>

### 🔧 Image Enhance Difference

Workflow ID `ImageEnhanceDifference+` · Menu `essentials/image analysis`

![🔧 Image Enhance Difference · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Required | `exponent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-9"></a>

### 🔧 Image Batch To List

Workflow ID `ImageBatchToList+` · Menu `essentials/image batch`

![🔧 Image Batch To List · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | List |

<a name="node-10"></a>

### 🔧 Image Expand Batch

Workflow ID `ImageExpandBatch+` · Menu `essentials/image batch`

![🔧 Image Expand Batch · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `size` | `INT` | Integer |
| Required | `method` | `COMBO` | `expand` / `repeat all` / `repeat first` / `repeat last` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Next](ports-02.md)
