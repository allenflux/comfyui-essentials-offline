# ComfyUI\_essentials · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [🔧 Simple Math Float](#node-81) | `SimpleMathFloat+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Int](#node-82) | `SimpleMathInt+` | 1 / 0 | `INT` |
| [🔧 Simple Math Percent](#node-83) | `SimpleMathPercent+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Slider](#node-84) | `SimpleMathSlider+` | 4 / 0 | `FLOAT` · `INT` |
| [🔧 Simple Math Slider low-res](#node-85) | `SimpleMathSliderLowRes+` | 4 / 0 | `FLOAT` · `INT` |

<a name="node-81"></a>

### 🔧 Simple Math Float

工作流标识 `SimpleMathFloat+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Float"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-82"></a>

### 🔧 Simple Math Int

工作流标识 `SimpleMathInt+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Int"]
    A["value · INT"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-83"></a>

### 🔧 Simple Math Percent

工作流标识 `SimpleMathPercent+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Percent"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 0 ～ 1 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-84"></a>

### 🔧 Simple Math Slider

工作流标识 `SimpleMathSlider+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Slider"]
    A["value · FLOAT<br/>min · FLOAT<br/>max · FLOAT<br/>rounding · INT"] -->|必填| N
    N -->|输出| Z["FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min` | `FLOAT` | 浮点数 |
| 必填 | `max` | `FLOAT` | 浮点数 |
| 必填 | `rounding` | `INT` | 0 ～ 10 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `INT` | `INT` | 整数 |

<a name="node-85"></a>

### 🔧 Simple Math Slider low-res

工作流标识 `SimpleMathSliderLowRes+`　·　菜单 `essentials/utilities`

```mermaid
flowchart LR
    N["Simple Math Slider low-res"]
    A["value · INT<br/>min · FLOAT<br/>max · FLOAT<br/>rounding · INT"] -->|必填| N
    N -->|输出| Z["FLOAT<br/>INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 0 ～ 10 |
| 必填 | `min` | `FLOAT` | 浮点数 |
| 必填 | `max` | `FLOAT` | 浮点数 |
| 必填 | `rounding` | `INT` | 0 ～ 10 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `INT` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)
