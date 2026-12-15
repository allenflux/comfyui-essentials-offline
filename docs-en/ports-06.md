# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `MaskBatch+` · Menu `essentials/mask batch`

![🔧 Mask Batch · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask1` | `MASK` | Mask |
| Required | `mask2` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-52"></a>

### 🔧 Mask Expand Batch

Workflow ID `MaskExpandBatch+` · Menu `essentials/mask batch`

![🔧 Mask Expand Batch · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `size` | `INT` | Integer |
| Required | `method` | `COMBO` | `expand` / `repeat all` / `repeat first` / `repeat last` |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-53"></a>

### 🔧 Mask From Batch

Workflow ID `MaskFromBatch+` · Menu `essentials/mask batch`

![🔧 Mask From Batch · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `start` | `INT` | Integer |
| Required | `length` | `INT` | Integer |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-54"></a>

### 🔧 Flux Sampler Parameters

Workflow ID `FluxSamplerParams+` · Menu `essentials/sampling`

![🔧 Flux Sampler Parameters · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `seed` | `STRING` | Text |
| Required | `sampler` | `STRING` | Text |
| Required | `scheduler` | `STRING` | Text |
| Required | `steps` | `STRING` | Text |
| Required | `guidance` | `STRING` | Text |
| Required | `max_shift` | `STRING` | Text |
| Required | `base_shift` | `STRING` | Text |
| Required | `denoise` | `STRING` | Text |
| Optional | `loras` | `LORA_PARAMS` | — |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `params` | `SAMPLER_PARAMS` | — |

<a name="node-55"></a>

### 🔧 Guidance Timestep (experimental)

Workflow ID `GuidanceTimestepping+` · Menu `essentials/sampling`

![🔧 Guidance Timestep (experimental) · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `value` | `FLOAT` | 0.0 to 100.0 |
| Required | `start_at` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_at` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-56"></a>

### 🔧 Inject Latent Noise

Workflow ID `InjectLatentNoise+` · Menu `essentials/sampling`

![🔧 Inject Latent Noise · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `noise_seed` | `INT` | Integer |
| Required | `noise_strength` | `FLOAT` | -20.0 to 20.0 |
| Required | `normalize` | `COMBO` | Dropdown |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-57"></a>

### 🔧 KSampler Stochastic Variations

Workflow ID `KSamplerVariationsStochastic+` · Menu `essentials/sampling`

![🔧 KSampler Stochastic Variations · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `variation_seed` | `INT:seed` | — |
| Required | `variation_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `cfg_scale` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-58"></a>

### 🔧 KSampler Variations with Noise Injection

Workflow ID `KSamplerVariationsWithNoise+` · Menu `essentials/sampling`

![🔧 KSampler Variations with Noise Injection · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `main_seed` | `INT:seed` | — |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `variation_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `variation_seed` | `INT:seed` | — |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-59"></a>

### 🔧 LoRA for Flux Parameters

Workflow ID `LorasForFluxParams+` · Menu `essentials/sampling`

![🔧 LoRA for Flux Parameters · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_1` | `COMBO` | Dropdown |
| Required | `strength_model_1` | `STRING` | Text |
| Output 1 | `LORA_PARAMS` | `LORA_PARAMS` | — |

<a name="node-60"></a>

### 🔧 Model Sampling SD3 Advanced

Workflow ID `ModelSamplingSD3Advanced+` · Menu `essentials/sampling`

![🔧 Model Sampling SD3 Advanced · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `shift` | `FLOAT` | 0.0 to 100.0 |
| Required | `cut_off` | `FLOAT` | 0.0 to 1.0 |
| Required | `shift_multiplier` | `FLOAT` | 0 to 10 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
