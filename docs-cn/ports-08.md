# ComfyUI\_essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔧 Display Any](#node-71) | `DisplayAny` | 2 / 0 | `STRING` |
| [🔧 Empty Latent Size Picker](#node-72) | `SDXLEmptyLatentSizePicker+` | 4 / 0 | `LATENT` · `INT` |
| [🔧 Model Compile](#node-73) | `ModelCompile+` | 4 / 0 | `MODEL` |
| [🔧 Remove Latent Mask](#node-74) | `RemoveLatentMask+` | 1 / 0 | `LATENT` |
| [🔧 Simple Comparison](#node-75) | `SimpleComparison+` | 3 / 0 | `BOOLEAN` |
| [🔧 Simple Condition](#node-76) | `SimpleCondition+` | 2 / 1 | `*` |
| [🔧 Simple Math](#node-77) | `SimpleMath+` | 1 / 3 | `INT` · `FLOAT` |
| [🔧 Simple Math Boolean](#node-78) | `SimpleMathBoolean+` | 1 / 0 | `BOOLEAN` |
| [🔧 Simple Math Condition](#node-79) | `SimpleMathCondition+` | 3 / 3 | `INT` · `FLOAT` |
| [🔧 Simple Math Dual](#node-80) | `SimpleMathDual+` | 2 / 4 | `INT` · `FLOAT` |

<a name="node-71"></a>

### 🔧 Display Any

工作流标识 `DisplayAny`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Display Any"]
    A["input · *<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 必填 | `mode` | `COMBO` | `raw value` / `tensor shape` |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-72"></a>

### 🔧 Empty Latent Size Picker

工作流标识 `SDXLEmptyLatentSizePicker+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Empty Latent Size Picker"]
    A["resolution · COMBO<br/>batch_size · INT<br/>width_override · INT<br/>height_override · INT"] -->|必填| N
    N -->|输出| Z["LATENT<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resolution` | `COMBO` | 下拉选项 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `width_override` | `INT` | 0 ～ 16384 |
| 必填 | `height_override` | `INT` | 0 ～ 16384 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |

<a name="node-73"></a>

### 🔧 Model Compile

工作流标识 `ModelCompile+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Model Compile"]
    A["model · MODEL<br/>fullgraph · BOOLEAN<br/>dynamic · BOOLEAN<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-74"></a>

### 🔧 Remove Latent Mask

工作流标识 `RemoveLatentMask+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Remove Latent Mask"]
    A["samples · LATENT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-75"></a>

### 🔧 Simple Comparison

工作流标识 `SimpleComparison+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Comparison"]
    A["a · *<br/>b · *<br/>comparison · COMBO"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 必填 | `comparison` | `COMBO` | 下拉选项 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-76"></a>

### 🔧 Simple Condition

工作流标识 `SimpleCondition+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Condition"]
    A["evaluate · *<br/>on_true · *"] -->|必填| N
    B["on_false · *"] -->|可选| N
    N -->|输出| Z["result · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `evaluate` | `*` | 通配类型 |
| 必填 | `on_true` | `*` | 通配类型 |
| 可选 | `on_false` | `*` | 通配类型 |
| 输出 1 | `result` | `*` | 通配类型 |

<a name="node-77"></a>

### 🔧 Simple Math

工作流标识 `SimpleMath+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math"]
    A["value · STRING"] -->|必填| N
    B["a · *<br/>b · *<br/>c · *"] -->|可选| N
    N -->|输出| Z["INT<br/>FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `STRING` | 文本 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 可选 | `c` | `*` | 通配类型 |
| 输出 1 | `INT` | `INT` | 整数 |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-78"></a>

### 🔧 Simple Math Boolean

工作流标识 `SimpleMathBoolean+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Boolean"]
    A["value · BOOLEAN"] -->|必填| N
    N -->|输出| Z["BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-79"></a>

### 🔧 Simple Math Condition

工作流标识 `SimpleMathCondition+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Condition"]
    A["evaluate · *<br/>on_true · STRING<br/>on_false · STRING"] -->|必填| N
    B["a · *<br/>b · *<br/>c · *"] -->|可选| N
    N -->|输出| Z["INT<br/>FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `evaluate` | `*` | 通配类型 |
| 必填 | `on_true` | `STRING` | 文本 |
| 必填 | `on_false` | `STRING` | 文本 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 可选 | `c` | `*` | 通配类型 |
| 输出 1 | `INT` | `INT` | 整数 |
| 输出 2 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-80"></a>

### 🔧 Simple Math Dual

工作流标识 `SimpleMathDual+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Dual"]
    A["value_1 · STRING<br/>value_2 · STRING"] -->|必填| N
    B["a · *<br/>b · *<br/>c · *<br/>d · *"] -->|可选| N
    N -->|输出| Z["int_1 · INT<br/>float_1 · FLOAT<br/>int_2 · INT<br/>float_2 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value_1` | `STRING` | 文本 |
| 必填 | `value_2` | `STRING` | 文本 |
| 可选 | `a` | `*` | 通配类型 |
| 可选 | `b` | `*` | 通配类型 |
| 可选 | `c` | `*` | 通配类型 |
| 可选 | `d` | `*` | 通配类型 |
| 输出 1 | `int_1` | `INT` | 整数 |
| 输出 2 | `float_1` | `FLOAT` | 浮点数 |
| 输出 3 | `int_2` | `INT` | 整数 |
| 输出 4 | `float_2` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
