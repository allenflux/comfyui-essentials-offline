# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image Histogram Match](#node-31) | `ImageHistogramMatch+` | 5 / 0 | `IMAGE` |
| [🔧 Image Posterize](#node-32) | `ImagePosterize+` | 2 / 0 | `IMAGE` |
| [🔧 Image Smart Sharpen](#node-33) | `ImageSmartSharpen+` | 5 / 0 | `IMAGE` |
| [🔧 Pixelize](#node-34) | `PixelOEPixelize+` | 7 / 0 | `IMAGE` |
| [🔧 Get Image Size](#node-35) | `GetImageSize+` | 1 / 0 | `INT` |
| [🔧 Image Preview From Latent](#node-36) | `ImagePreviewFromLatent+` | 3 / 1 | `IMAGE` · `MASK` · `INT` |
| [🔧 Image Remove Alpha](#node-37) | `ImageRemoveAlpha+` | 1 / 0 | `IMAGE` |
| [🔧 Image To Device](#node-38) | `ImageToDevice+` | 2 / 0 | `IMAGE` |
| [🔧 Noise From Image](#node-39) | `NoiseFromImage+` | 10 / 1 | `IMAGE` |
| [🔧 Mask Blur](#node-40) | `MaskBlur+` | 3 / 0 | `MASK` |

<a name="node-31"></a>

### 🔧 Image Histogram Match

Workflow ID `ImageHistogramMatch+` · Menu `essentials/image processing`

![🔧 Image Histogram Match · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `reference` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `pytorch` / `skimage` |
| Required | `factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-32"></a>

### 🔧 Image Posterize

Workflow ID `ImagePosterize+` · Menu `essentials/image processing`

![🔧 Image Posterize · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-33"></a>

### 🔧 Image Smart Sharpen

Workflow ID `ImageSmartSharpen+` · Menu `essentials/image processing`

![🔧 Image Smart Sharpen · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `noise_radius` | `INT` | 1 to 25 |
| Required | `preserve_edges` | `FLOAT` | 0.0 to 1.0 |
| Required | `sharpen` | `FLOAT` | 0.0 to 25.0 |
| Required | `ratio` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-34"></a>

### 🔧 Pixelize

Workflow ID `PixelOEPixelize+` · Menu `essentials/image processing`

![🔧 Pixelize · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `downscale_mode` | `COMBO` | Dropdown |
| Required | `target_size` | `INT` | 0 to 16384 |
| Required | `patch_size` | `INT` | 4 to 32 |
| Required | `thickness` | `INT` | 1 to 16 |
| Required | `color_matching` | `BOOLEAN` | Boolean |
| Required | `upscale` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-35"></a>

### 🔧 Get Image Size

Workflow ID `GetImageSize+` · Menu `essentials/image utils`

![🔧 Get Image Size · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |
| Output 3 | `count` | `INT` | Integer |

<a name="node-36"></a>

### 🔧 Image Preview From Latent

Workflow ID `ImagePreviewFromLatent+` · Menu `essentials/image utils`

![🔧 Image Preview From Latent · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `vae` | `VAE` | VAE |
| Required | `tile_size` | `INT` | 0 to 4096 |
| Optional | `image` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-37"></a>

### 🔧 Image Remove Alpha

Workflow ID `ImageRemoveAlpha+` · Menu `essentials/image utils`

![🔧 Image Remove Alpha · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-38"></a>

### 🔧 Image To Device

Workflow ID `ImageToDevice+` · Menu `essentials/image utils`

![🔧 Image To Device · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-39"></a>

### 🔧 Noise From Image

Workflow ID `NoiseFromImage+` · Menu `essentials/image utils`

![🔧 Noise From Image · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `noise_strenght` | `FLOAT` | 0.0 to 1.0 |
| Required | `noise_size` | `FLOAT` | 0.0 to 1.0 |
| Required | `color_noise` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_strength` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_scale_diff` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_contrast` | `FLOAT` | 0.0 to 100.0 |
| Required | `saturation` | `FLOAT` | 0.0 to 100.0 |
| Required | `contrast` | `FLOAT` | 0.0 to 100.0 |
| Required | `blur` | `FLOAT` | 0.0 to 10.0 |
| Optional | `noise_mask` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-40"></a>

### 🔧 Mask Blur

Workflow ID `MaskBlur+` · Menu `essentials/mask`

![🔧 Mask Blur · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `amount` | `INT` | 0 to 256 |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Output 1 | `MASK` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
