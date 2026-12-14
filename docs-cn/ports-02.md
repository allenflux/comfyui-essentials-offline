# ComfyUI\_essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ImageFromBatch+`　·　菜单 `essentials/image batch`

```mermaid
flowchart LR
    N["Image From Batch"]
    A["image · IMAGE<br/>start · INT<br/>length · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `start` | `INT` | 整数 |
| 必填 | `length` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-12"></a>

### 🔧 Image List To Batch

工作流标识 `ImageListToBatch+`　·　菜单 `essentials/image batch`

```mermaid
flowchart LR
    N["Image List To Batch"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-13"></a>

### 🔧 Images Batch Multiple

工作流标识 `ImageBatchMultiple+`　·　菜单 `essentials/image batch`

```mermaid
flowchart LR
    N["Images Batch Multiple"]
    A["image_1 · IMAGE<br/>method · COMBO"] -->|必填| N
    B["image_2 · IMAGE<br/>image_3 · IMAGE<br/>image_4 · IMAGE<br/>image_5 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `image_3` | `IMAGE` | 图像批次 |
| 可选 | `image_4` | `IMAGE` | 图像批次 |
| 可选 | `image_5` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-14"></a>

### 🔧 Image Composite

工作流标识 `ImageComposite+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Composite"]
    A["destination · IMAGE<br/>source · IMAGE<br/>x · INT<br/>y · INT<br/>另有 2 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `destination` | `IMAGE` | 图像批次 |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `x` | `INT` | -16384 ～ 16384 |
| 必填 | `y` | `INT` | -16384 ～ 16384 |
| 必填 | `offset_x` | `INT` | -16384 ～ 16384 |
| 必填 | `offset_y` | `INT` | -16384 ～ 16384 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-15"></a>

### 🔧 Image Composite From Mask Batch

工作流标识 `ImageCompositeFromMaskBatch+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Composite From Mask Batch"]
    A["image_from · IMAGE<br/>image_to · IMAGE<br/>mask · MASK"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_from` | `IMAGE` | 图像批次 |
| 必填 | `image_to` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-16"></a>

### 🔧 Image Crop

工作流标识 `ImageCrop+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Crop"]
    A["image · IMAGE<br/>width · INT<br/>height · INT<br/>position · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>x · INT<br/>y · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `position` | `COMBO` | 下拉选项 |
| 必填 | `x_offset` | `INT` | 整数 |
| 必填 | `y_offset` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `x` | `INT` | 整数 |
| 输出 3 | `y` | `INT` | 整数 |

<a name="node-17"></a>

### 🔧 Image Flip

工作流标识 `ImageFlip+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Flip"]
    A["image · IMAGE<br/>axis · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `axis` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-18"></a>

### 🔧 Image Random Transform

工作流标识 `ImageRandomTransform+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Random Transform"]
    A["image · IMAGE<br/>seed · INT<br/>repeat · INT<br/>variation · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `repeat` | `INT` | 1 ～ 256 |
| 必填 | `variation` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-19"></a>

### 🔧 Image Remove Background

工作流标识 `ImageRemoveBackground+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Remove Background"]
    A["rembg_session · REMBG_SESSION<br/>image · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `rembg_session` | `REMBG_SESSION` | — |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-20"></a>

### 🔧 Image Resize

工作流标识 `ImageResize+`　·　菜单 `essentials/image manipulation`

```mermaid
flowchart LR
    N["Image Resize"]
    A["image · IMAGE<br/>width · INT<br/>height · INT<br/>interpolation · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `interpolation` | `COMBO` | `nearest` / `bilinear` / `bicubic` / `area` / `nearest-exact` / `lanczos` |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 必填 | `condition` | `COMBO` | 下拉选项 |
| 必填 | `multiple_of` | `INT` | 0 ～ 512 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
