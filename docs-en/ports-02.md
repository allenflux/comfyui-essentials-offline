# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image From Batch](#node-11) | `ImageFromBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image List To Batch](#node-12) | `ImageListToBatch+` | 1 / 0 | `IMAGE` |
| [🔧 Images Batch Multiple](#node-13) | `ImageBatchMultiple+` | 2 / 4 | `IMAGE` |
| [🔧 Image Composite](#node-14) | `ImageComposite+` | 6 / 1 | `IMAGE` |
| [🔧 Image Composite From Mask Batch](#node-15) | `ImageCompositeFromMaskBatch+` | 3 / 0 | `IMAGE` |
| [🔧 Image Crop](#node-16) | `ImageCrop+` | 6 / 0 | `IMAGE` · `INT` |
| [🔧 Image Flip](#node-17) | `ImageFlip+` | 2 / 0 | `IMAGE` |
| [🔧 Image Random Transform](#node-18) | `ImageRandomTransform+` | 4 / 0 | `IMAGE` |
| [🔧 Image Remove Background](#node-19) | `ImageRemoveBackground+` | 2 / 0 | `IMAGE` · `MASK` |
| [🔧 Image Resize](#node-20) | `ImageResize+` | 7 / 0 | `IMAGE` · `INT` |

<a name="node-11"></a>

### 🔧 Image From Batch

Workflow ID `ImageFromBatch+` · Menu `essentials/image batch`

![🔧 Image From Batch · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `start` | `INT` | Integer |
| Required | `length` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-12"></a>

### 🔧 Image List To Batch

Workflow ID `ImageListToBatch+` · Menu `essentials/image batch`

![🔧 Image List To Batch · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-13"></a>

### 🔧 Images Batch Multiple

Workflow ID `ImageBatchMultiple+` · Menu `essentials/image batch`

![🔧 Images Batch Multiple · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `image_3` | `IMAGE` | Image batch |
| Optional | `image_4` | `IMAGE` | Image batch |
| Optional | `image_5` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-14"></a>

### 🔧 Image Composite

Workflow ID `ImageComposite+` · Menu `essentials/image manipulation`

![🔧 Image Composite · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `destination` | `IMAGE` | Image batch |
| Required | `source` | `IMAGE` | Image batch |
| Required | `x` | `INT` | -16384 to 16384 |
| Required | `y` | `INT` | -16384 to 16384 |
| Required | `offset_x` | `INT` | -16384 to 16384 |
| Required | `offset_y` | `INT` | -16384 to 16384 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-15"></a>

### 🔧 Image Composite From Mask Batch

Workflow ID `ImageCompositeFromMaskBatch+` · Menu `essentials/image manipulation`

![🔧 Image Composite From Mask Batch · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_from` | `IMAGE` | Image batch |
| Required | `image_to` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-16"></a>

### 🔧 Image Crop

Workflow ID `ImageCrop+` · Menu `essentials/image manipulation`

![🔧 Image Crop · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `position` | `COMBO` | Dropdown |
| Required | `x_offset` | `INT` | Integer |
| Required | `y_offset` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `x` | `INT` | Integer |
| Output 3 | `y` | `INT` | Integer |

<a name="node-17"></a>

### 🔧 Image Flip

Workflow ID `ImageFlip+` · Menu `essentials/image manipulation`

![🔧 Image Flip · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `axis` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-18"></a>

### 🔧 Image Random Transform

Workflow ID `ImageRandomTransform+` · Menu `essentials/image manipulation`

![🔧 Image Random Transform · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `seed` | `INT` | Integer |
| Required | `repeat` | `INT` | 1 to 256 |
| Required | `variation` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-19"></a>

### 🔧 Image Remove Background

Workflow ID `ImageRemoveBackground+` · Menu `essentials/image manipulation`

![🔧 Image Remove Background · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `rembg_session` | `REMBG_SESSION` | — |
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-20"></a>

### 🔧 Image Resize

Workflow ID `ImageResize+` · Menu `essentials/image manipulation`

![🔧 Image Resize · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `interpolation` | `COMBO` | `nearest` / `bilinear` / `bicubic` / `area` / `nearest-exact` / `lanczos` |
| Required | `method` | `COMBO` | Dropdown |
| Required | `condition` | `COMBO` | Dropdown |
| Required | `multiple_of` | `INT` | 0 to 512 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
