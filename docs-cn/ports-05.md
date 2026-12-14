# ComfyUI\_essentials · 接线图册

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

```mermaid
flowchart LR
    N["Mask Bounding Box"]
    A["mask · MASK<br/>padding · INT<br/>blur · INT"] -->|必填| N
    B["image_optional · IMAGE"] -->|可选| N
    N -->|输出| Z["MASK<br/>IMAGE<br/>x · INT<br/>y · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask Fix"]
    A["mask · MASK<br/>erode_dilate · INT<br/>fill_holes · INT<br/>remove_isolated_pixels · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask Flip"]
    A["mask · MASK<br/>axis · COMBO"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `axis` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-44"></a>

### 🔧 Mask From Color

工作流标识 `MaskFromColor+`　·　菜单 `essentials/mask`

```mermaid
flowchart LR
    N["Mask From Color"]
    A["image · IMAGE<br/>red · INT<br/>green · INT<br/>blue · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask From List"]
    A["width · INT<br/>height · INT"] -->|必填| N
    B["values · *<br/>str_values · STRING"] -->|可选| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask From RGB/CMY/BW"]
    A["image · IMAGE<br/>threshold_r · FLOAT<br/>threshold_g · FLOAT<br/>threshold_b · FLOAT"] -->|必填| N
    N -->|输出| Z["red · MASK<br/>green · MASK<br/>blue · MASK<br/>cyan · MASK<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask From Segmentation"]
    A["image · IMAGE<br/>segments · INT<br/>remove_isolated_pixels · INT<br/>remove_small_masks · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask Preview"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-49"></a>

### 🔧 Mask Smooth

工作流标识 `MaskSmooth+`　·　菜单 `essentials/mask`

```mermaid
flowchart LR
    N["Mask Smooth"]
    A["mask · MASK<br/>amount · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `amount` | `INT` | 0 ～ 127 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-50"></a>

### 🔧 Transition Mask

工作流标识 `TransitionMask+`　·　菜单 `essentials/mask`

```mermaid
flowchart LR
    N["Transition Mask"]
    A["width · INT<br/>height · INT<br/>frames · INT<br/>start_frame · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
