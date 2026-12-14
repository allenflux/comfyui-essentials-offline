# Essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ImageSeamCarving+`　·　菜单 `essentials/image manipulation`

![🔧 Image Seam Carving · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 1 ～ 16384 |
| 必填 | `height` | `INT` | 1 ～ 16384 |
| 必填 | `energy` | `COMBO` | 下拉选项 |
| 必填 | `order` | `COMBO` | 下拉选项 |
| 可选 | `keep_mask` | `MASK` | 遮罩 |
| 可选 | `drop_mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-22"></a>

### 🔧 Image Tile

工作流标识 `ImageTile+`　·　菜单 `essentials/image manipulation`

![🔧 Image Tile · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `rows` | `INT` | 1 ～ 256 |
| 必填 | `cols` | `INT` | 1 ～ 256 |
| 必填 | `overlap` | `FLOAT` | 0 ～ 0.5 |
| 必填 | `overlap_x` | `INT` | 0 ～ 8192 |
| 必填 | `overlap_y` | `INT` | 0 ～ 8192 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `tile_width` | `INT` | 整数 |
| 输出 3 | `tile_height` | `INT` | 整数 |
| 输出 4 | `overlap_x` | `INT` | 整数 |
| 输出 5 | `overlap_y` | `INT` | 整数 |

<a name="node-23"></a>

### 🔧 Image Untile

工作流标识 `ImageUntile+`　·　菜单 `essentials/image manipulation`

![🔧 Image Untile · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tiles` | `IMAGE` | 图像批次 |
| 必填 | `overlap_x` | `INT` | 0 ～ 8192 |
| 必填 | `overlap_y` | `INT` | 0 ～ 8192 |
| 必填 | `rows` | `INT` | 1 ～ 256 |
| 必填 | `cols` | `INT` | 1 ～ 256 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-24"></a>

### 🔧 InSPyReNet TransparentBG

工作流标识 `TransparentBGSession+`　·　菜单 `essentials/image manipulation`

![🔧 InSPyReNet TransparentBG · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | `base` / `fast` / `base-nightly` |
| 必填 | `use_jit` | `BOOLEAN` | 布尔值 |
| 输出 1 | `REMBG_SESSION` | `REMBG_SESSION` | — |

<a name="node-25"></a>

### 🔧 RemBG Session

工作流标识 `RemBGSession+`　·　菜单 `essentials/image manipulation`

![🔧 RemBG Session · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `providers` | `COMBO` | 下拉选项 |
| 输出 1 | `REMBG_SESSION` | `REMBG_SESSION` | — |

<a name="node-26"></a>

### 🔧 Image Apply LUT

工作流标识 `ImageApplyLUT+`　·　菜单 `essentials/image processing`

![🔧 Image Apply LUT · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `lut_file` | `COMBO` | 下拉选项 |
| 必填 | `gamma_correction` | `BOOLEAN` | 布尔值 |
| 必填 | `clip_values` | `BOOLEAN` | 布尔值 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-27"></a>

### 🔧 Image Color Match

工作流标识 `ImageColorMatch+`　·　菜单 `essentials/image processing`

![🔧 Image Color Match · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `reference` | `IMAGE` | 图像批次 |
| 必填 | `color_space` | `COMBO` | 下拉选项 |
| 必填 | `factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 必填 | `batch_size` | `INT` | 0 ～ 1024 |
| 可选 | `reference_mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-28"></a>

### 🔧 Image Color Match Adobe

工作流标识 `ImageColorMatchAdobe+`　·　菜单 `essentials/image processing`

![🔧 Image Color Match Adobe · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `reference` | `IMAGE` | 图像批次 |
| 必填 | `color_space` | `COMBO` | 下拉选项 |
| 必填 | `luminance_factor` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `color_intensity_factor` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `fade_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `neutralization_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 可选 | `reference_mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### 🔧 Image Contrast Adaptive Sharpening

工作流标识 `ImageCASharpening+`　·　菜单 `essentials/image processing`

![🔧 Image Contrast Adaptive Sharpening · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `amount` | `FLOAT` | 0 ～ 1 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-30"></a>

### 🔧 Image Desaturate

工作流标识 `ImageDesaturate+`　·　菜单 `essentials/image processing`

![🔧 Image Desaturate · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
