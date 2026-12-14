# Essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `MaskBoundingBox+`　·　菜单 `essentials/mask`

![🔧 Mask Bounding Box · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 必填 | `blur` | `INT` | 0 ～ 256 |
| 可选 | `image_optional` | `IMAGE` | 图像批次 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |
| 输出 2 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 3 | `x` | `INT` | 整数 |
| 输出 4 | `y` | `INT` | 整数 |
| 输出 5 | `width` | `INT` | 整数 |
| 输出 6 | `height` | `INT` | 整数 |

<a name="node-42"></a>

### 🔧 Mask Fix

工作流标识 `MaskFix+`　·　菜单 `essentials/mask`

![🔧 Mask Fix · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `erode_dilate` | `INT` | -256 ～ 256 |
| 必填 | `fill_holes` | `INT` | 0 ～ 128 |
| 必填 | `remove_isolated_pixels` | `INT` | 0 ～ 32 |
| 必填 | `smooth` | `INT` | 0 ～ 256 |
| 必填 | `blur` | `INT` | 0 ～ 256 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-43"></a>

### 🔧 Mask Flip

工作流标识 `MaskFlip+`　·　菜单 `essentials/mask`

![🔧 Mask Flip · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `axis` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-44"></a>

### 🔧 Mask From Color

工作流标识 `MaskFromColor+`　·　菜单 `essentials/mask`

![🔧 Mask From Color · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `red` | `INT` | 0 ～ 255 |
| 必填 | `green` | `INT` | 0 ～ 255 |
| 必填 | `blue` | `INT` | 0 ～ 255 |
| 必填 | `threshold` | `INT` | 0 ～ 127 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-45"></a>

### 🔧 Mask From List

工作流标识 `MaskFromList+`　·　菜单 `essentials/mask`

![🔧 Mask From List · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 可选 | `values` | `*` | 0.0 ～ 1.0 |
| 可选 | `str_values` | `STRING` | 文本 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-46"></a>

### 🔧 Mask From RGB/CMY/BW

工作流标识 `MaskFromRGBCMYBW+`　·　菜单 `essentials/mask`

![🔧 Mask From RGB/CMY/BW · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold_r` | `FLOAT` | 0.0 ～ 1 |
| 必填 | `threshold_g` | `FLOAT` | 0.0 ～ 1 |
| 必填 | `threshold_b` | `FLOAT` | 0.0 ～ 1 |
| 输出 1 | `red` | `MASK` | 遮罩 |
| 输出 2 | `green` | `MASK` | 遮罩 |
| 输出 3 | `blue` | `MASK` | 遮罩 |
| 输出 4 | `cyan` | `MASK` | 遮罩 |
| 输出 5 | `magenta` | `MASK` | 遮罩 |
| 输出 6 | `yellow` | `MASK` | 遮罩 |
| 输出 7 | `black` | `MASK` | 遮罩 |
| 输出 8 | `white` | `MASK` | 遮罩 |

<a name="node-47"></a>

### 🔧 Mask From Segmentation

工作流标识 `MaskFromSegmentation+`　·　菜单 `essentials/mask`

![🔧 Mask From Segmentation · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `segments` | `INT` | 1 ～ 16 |
| 必填 | `remove_isolated_pixels` | `INT` | 0 ～ 32 |
| 必填 | `remove_small_masks` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `fill_holes` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-48"></a>

### 🔧 Mask Preview

工作流标识 `MaskPreview+`　·　菜单 `essentials/mask`

![🔧 Mask Preview · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-49"></a>

### 🔧 Mask Smooth

工作流标识 `MaskSmooth+`　·　菜单 `essentials/mask`

![🔧 Mask Smooth · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `amount` | `INT` | 0 ～ 127 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-50"></a>

### 🔧 Transition Mask

工作流标识 `TransitionMask+`　·　菜单 `essentials/mask`

![🔧 Transition Mask · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 16384 |
| 必填 | `height` | `INT` | 1 ～ 16384 |
| 必填 | `frames` | `INT` | 1 ～ 9999 |
| 必填 | `start_frame` | `INT` | 整数 |
| 必填 | `end_frame` | `INT` | 整数 |
| 必填 | `transition_type` | `COMBO` | 下拉选项 |
| 必填 | `timing_function` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
