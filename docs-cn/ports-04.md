# Essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ImageHistogramMatch+`　·　菜单 `essentials/image processing`

![🔧 Image Histogram Match · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `reference` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `pytorch` / `skimage` |
| 必填 | `factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-32"></a>

### 🔧 Image Posterize

工作流标识 `ImagePosterize+`　·　菜单 `essentials/image processing`

![🔧 Image Posterize · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### 🔧 Image Smart Sharpen

工作流标识 `ImageSmartSharpen+`　·　菜单 `essentials/image processing`

![🔧 Image Smart Sharpen · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `noise_radius` | `INT` | 1 ～ 25 |
| 必填 | `preserve_edges` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `sharpen` | `FLOAT` | 0.0 ～ 25.0 |
| 必填 | `ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-34"></a>

### 🔧 Pixelize

工作流标识 `PixelOEPixelize+`　·　菜单 `essentials/image processing`

![🔧 Pixelize · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `downscale_mode` | `COMBO` | 下拉选项 |
| 必填 | `target_size` | `INT` | 0 ～ 16384 |
| 必填 | `patch_size` | `INT` | 4 ～ 32 |
| 必填 | `thickness` | `INT` | 1 ～ 16 |
| 必填 | `color_matching` | `BOOLEAN` | 布尔值 |
| 必填 | `upscale` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-35"></a>

### 🔧 Get Image Size

工作流标识 `GetImageSize+`　·　菜单 `essentials/image utils`

![🔧 Get Image Size · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |
| 输出 3 | `count` | `INT` | 整数 |

<a name="node-36"></a>

### 🔧 Image Preview From Latent

工作流标识 `ImagePreviewFromLatent+`　·　菜单 `essentials/image utils`

![🔧 Image Preview From Latent · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `tile_size` | `INT` | 0 ～ 4096 |
| 可选 | `image` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-37"></a>

### 🔧 Image Remove Alpha

工作流标识 `ImageRemoveAlpha+`　·　菜单 `essentials/image utils`

![🔧 Image Remove Alpha · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-38"></a>

### 🔧 Image To Device

工作流标识 `ImageToDevice+`　·　菜单 `essentials/image utils`

![🔧 Image To Device · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-39"></a>

### 🔧 Noise From Image

工作流标识 `NoiseFromImage+`　·　菜单 `essentials/image utils`

![🔧 Noise From Image · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `noise_strenght` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `noise_size` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `color_noise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_scale_diff` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_contrast` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `contrast` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `blur` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `noise_mask` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-40"></a>

### 🔧 Mask Blur

工作流标识 `MaskBlur+`　·　菜单 `essentials/mask`

![🔧 Mask Blur · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `amount` | `INT` | 0 ～ 256 |
| 必填 | `device` | `COMBO` | `auto` / `cpu` / `gpu` |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
