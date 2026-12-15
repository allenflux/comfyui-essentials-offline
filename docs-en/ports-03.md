# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Image Seam Carving](#node-21) | `ImageSeamCarving+` | 5 / 2 | `IMAGE` |
| [🔧 Image Tile](#node-22) | `ImageTile+` | 6 / 0 | `IMAGE` · `INT` |
| [🔧 Image Untile](#node-23) | `ImageUntile+` | 5 / 0 | `IMAGE` |
| [🔧 InSPyReNet TransparentBG](#node-24) | `TransparentBGSession+` | 2 / 0 | `REMBG_SESSION` |
| [🔧 RemBG Session](#node-25) | `RemBGSession+` | 2 / 0 | `REMBG_SESSION` |
| [🔧 Image Apply LUT](#node-26) | `ImageApplyLUT+` | 5 / 0 | `IMAGE` |
| [🔧 Image Color Match](#node-27) | `ImageColorMatch+` | 6 / 1 | `IMAGE` |
| [🔧 Image Color Match Adobe](#node-28) | `ImageColorMatchAdobe+` | 8 / 1 | `IMAGE` |
| [🔧 Image Contrast Adaptive Sharpening](#node-29) | `ImageCASharpening+` | 2 / 0 | `IMAGE` |
| [🔧 Image Desaturate](#node-30) | `ImageDesaturate+` | 3 / 0 | `IMAGE` |

<a name="node-21"></a>

### 🔧 Image Seam Carving

Workflow ID `ImageSeamCarving+` · Menu `essentials/image manipulation`

![🔧 Image Seam Carving · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 1 to 16384 |
| Required | `height` | `INT` | 1 to 16384 |
| Required | `energy` | `COMBO` | Dropdown |
| Required | `order` | `COMBO` | Dropdown |
| Optional | `keep_mask` | `MASK` | Mask |
| Optional | `drop_mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-22"></a>

### 🔧 Image Tile

Workflow ID `ImageTile+` · Menu `essentials/image manipulation`

![🔧 Image Tile · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `rows` | `INT` | 1 to 256 |
| Required | `cols` | `INT` | 1 to 256 |
| Required | `overlap` | `FLOAT` | 0 to 0.5 |
| Required | `overlap_x` | `INT` | 0 to 8192 |
| Required | `overlap_y` | `INT` | 0 to 8192 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `tile_width` | `INT` | Integer |
| Output 3 | `tile_height` | `INT` | Integer |
| Output 4 | `overlap_x` | `INT` | Integer |
| Output 5 | `overlap_y` | `INT` | Integer |

<a name="node-23"></a>

### 🔧 Image Untile

Workflow ID `ImageUntile+` · Menu `essentials/image manipulation`

![🔧 Image Untile · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tiles` | `IMAGE` | Image batch |
| Required | `overlap_x` | `INT` | 0 to 8192 |
| Required | `overlap_y` | `INT` | 0 to 8192 |
| Required | `rows` | `INT` | 1 to 256 |
| Required | `cols` | `INT` | 1 to 256 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-24"></a>

### 🔧 InSPyReNet TransparentBG

Workflow ID `TransparentBGSession+` · Menu `essentials/image manipulation`

![🔧 InSPyReNet TransparentBG · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | `base` / `fast` / `base-nightly` |
| Required | `use_jit` | `BOOLEAN` | Boolean |
| Output 1 | `REMBG_SESSION` | `REMBG_SESSION` | — |

<a name="node-25"></a>

### 🔧 RemBG Session

Workflow ID `RemBGSession+` · Menu `essentials/image manipulation`

![🔧 RemBG Session · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Required | `providers` | `COMBO` | Dropdown |
| Output 1 | `REMBG_SESSION` | `REMBG_SESSION` | — |

<a name="node-26"></a>

### 🔧 Image Apply LUT

Workflow ID `ImageApplyLUT+` · Menu `essentials/image processing`

![🔧 Image Apply LUT · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `lut_file` | `COMBO` | Dropdown |
| Required | `gamma_correction` | `BOOLEAN` | Boolean |
| Required | `clip_values` | `BOOLEAN` | Boolean |
| Required | `strength` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-27"></a>

### 🔧 Image Color Match

Workflow ID `ImageColorMatch+` · Menu `essentials/image processing`

![🔧 Image Color Match · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `reference` | `IMAGE` | Image batch |
| Required | `color_space` | `COMBO` | Dropdown |
| Required | `factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Required | `batch_size` | `INT` | 0 to 1024 |
| Optional | `reference_mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-28"></a>

### 🔧 Image Color Match Adobe

Workflow ID `ImageColorMatchAdobe+` · Menu `essentials/image processing`

![🔧 Image Color Match Adobe · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `reference` | `IMAGE` | Image batch |
| Required | `color_space` | `COMBO` | Dropdown |
| Required | `luminance_factor` | `FLOAT` | 0.0 to 2.0 |
| Required | `color_intensity_factor` | `FLOAT` | 0.0 to 2.0 |
| Required | `fade_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `neutralization_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| Optional | `reference_mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-29"></a>

### 🔧 Image Contrast Adaptive Sharpening

Workflow ID `ImageCASharpening+` · Menu `essentials/image processing`

![🔧 Image Contrast Adaptive Sharpening · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `amount` | `FLOAT` | 0 to 1 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-30"></a>

### 🔧 Image Desaturate

Workflow ID `ImageDesaturate+` · Menu `essentials/image processing`

![🔧 Image Desaturate · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `method` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
