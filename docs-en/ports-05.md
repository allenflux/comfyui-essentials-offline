# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Mask Bounding Box](#node-41) | `MaskBoundingBox+` | 3 / 1 | `MASK` · `IMAGE` · `INT` |
| [🔧 Mask Fix](#node-42) | `MaskFix+` | 6 / 0 | `MASK` |
| [🔧 Mask Flip](#node-43) | `MaskFlip+` | 2 / 0 | `MASK` |
| [🔧 Mask From Color](#node-44) | `MaskFromColor+` | 5 / 0 | `MASK` |
| [🔧 Mask From List](#node-45) | `MaskFromList+` | 2 / 2 | `MASK` |
| [🔧 Mask From RGB/CMY/BW](#node-46) | `MaskFromRGBCMYBW+` | 4 / 0 | `MASK` |
| [🔧 Mask From Segmentation](#node-47) | `MaskFromSegmentation+` | 5 / 0 | `MASK` |
| [🔧 Mask Preview](#node-48) | `MaskPreview+` | 1 / 0 | `IMAGE` |
| [🔧 Mask Smooth](#node-49) | `MaskSmooth+` | 2 / 0 | `MASK` |
| [🔧 Transition Mask](#node-50) | `TransitionMask+` | 7 / 0 | `MASK` |

<a name="node-41"></a>

### 🔧 Mask Bounding Box

Workflow ID `MaskBoundingBox+` · Menu `essentials/mask`

![🔧 Mask Bounding Box · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `padding` | `INT` | 0 to 4096 |
| Required | `blur` | `INT` | 0 to 256 |
| Optional | `image_optional` | `IMAGE` | Image batch |
| Output 1 | `MASK` | `MASK` | Mask |
| Output 2 | `IMAGE` | `IMAGE` | Image batch |
| Output 3 | `x` | `INT` | Integer |
| Output 4 | `y` | `INT` | Integer |
| Output 5 | `width` | `INT` | Integer |
| Output 6 | `height` | `INT` | Integer |

<a name="node-42"></a>

### 🔧 Mask Fix

Workflow ID `MaskFix+` · Menu `essentials/mask`

![🔧 Mask Fix · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `erode_dilate` | `INT` | -256 to 256 |
| Required | `fill_holes` | `INT` | 0 to 128 |
| Required | `remove_isolated_pixels` | `INT` | 0 to 32 |
| Required | `smooth` | `INT` | 0 to 256 |
| Required | `blur` | `INT` | 0 to 256 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-43"></a>

### 🔧 Mask Flip

Workflow ID `MaskFlip+` · Menu `essentials/mask`

![🔧 Mask Flip · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `axis` | `COMBO` | Dropdown |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-44"></a>

### 🔧 Mask From Color

Workflow ID `MaskFromColor+` · Menu `essentials/mask`

![🔧 Mask From Color · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `red` | `INT` | 0 to 255 |
| Required | `green` | `INT` | 0 to 255 |
| Required | `blue` | `INT` | 0 to 255 |
| Required | `threshold` | `INT` | 0 to 127 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-45"></a>

### 🔧 Mask From List

Workflow ID `MaskFromList+` · Menu `essentials/mask`

![🔧 Mask From List · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Optional | `values` | `*` | 0.0 to 1.0 |
| Optional | `str_values` | `STRING` | Text |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-46"></a>

### 🔧 Mask From RGB/CMY/BW

Workflow ID `MaskFromRGBCMYBW+` · Menu `essentials/mask`

![🔧 Mask From RGB/CMY/BW · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `threshold_r` | `FLOAT` | 0.0 to 1 |
| Required | `threshold_g` | `FLOAT` | 0.0 to 1 |
| Required | `threshold_b` | `FLOAT` | 0.0 to 1 |
| Output 1 | `red` | `MASK` | Mask |
| Output 2 | `green` | `MASK` | Mask |
| Output 3 | `blue` | `MASK` | Mask |
| Output 4 | `cyan` | `MASK` | Mask |
| Output 5 | `magenta` | `MASK` | Mask |
| Output 6 | `yellow` | `MASK` | Mask |
| Output 7 | `black` | `MASK` | Mask |
| Output 8 | `white` | `MASK` | Mask |

<a name="node-47"></a>

### 🔧 Mask From Segmentation

Workflow ID `MaskFromSegmentation+` · Menu `essentials/mask`

![🔧 Mask From Segmentation · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `segments` | `INT` | 1 to 16 |
| Required | `remove_isolated_pixels` | `INT` | 0 to 32 |
| Required | `remove_small_masks` | `FLOAT` | 0.0 to 1.0 |
| Required | `fill_holes` | `BOOLEAN` | Boolean |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-48"></a>

### 🔧 Mask Preview

Workflow ID `MaskPreview+` · Menu `essentials/mask`

![🔧 Mask Preview · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-49"></a>

### 🔧 Mask Smooth

Workflow ID `MaskSmooth+` · Menu `essentials/mask`

![🔧 Mask Smooth · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `amount` | `INT` | 0 to 127 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-50"></a>

### 🔧 Transition Mask

Workflow ID `TransitionMask+` · Menu `essentials/mask`

![🔧 Transition Mask · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 16384 |
| Required | `height` | `INT` | 1 to 16384 |
| Required | `frames` | `INT` | 1 to 9999 |
| Required | `start_frame` | `INT` | Integer |
| Required | `end_frame` | `INT` | Integer |
| Required | `transition_type` | `COMBO` | Dropdown |
| Required | `timing_function` | `COMBO` | Dropdown |
| Output 1 | `MASK` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
