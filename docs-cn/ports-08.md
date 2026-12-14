# Essentials · 接线图册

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

![🔧 Display Any · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 必填 | `mode` | `COMBO` | `raw value` / `tensor shape` |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-72"></a>

### 🔧 Empty Latent Size Picker

工作流标识 `SDXLEmptyLatentSizePicker+`　·　菜单 `essentials/utilities`

![🔧 Empty Latent Size Picker · 接线图](art/node-072.svg)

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

![🔧 Model Compile · 接线图](art/node-073.svg)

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

![🔧 Remove Latent Mask · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-75"></a>

### 🔧 Simple Comparison

工作流标识 `SimpleComparison+`　·　菜单 `essentials/utilities`

![🔧 Simple Comparison · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `*` | 通配类型 |
| 必填 | `b` | `*` | 通配类型 |
| 必填 | `comparison` | `COMBO` | 下拉选项 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-76"></a>

### 🔧 Simple Condition

工作流标识 `SimpleCondition+`　·　菜单 `essentials/utilities`

![🔧 Simple Condition · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `evaluate` | `*` | 通配类型 |
| 必填 | `on_true` | `*` | 通配类型 |
| 可选 | `on_false` | `*` | 通配类型 |
| 输出 1 | `result` | `*` | 通配类型 |

<a name="node-77"></a>

### 🔧 Simple Math

工作流标识 `SimpleMath+`　·　菜单 `essentials/utilities`

![🔧 Simple Math · 接线图](art/node-077.svg)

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

![🔧 Simple Math Boolean · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-79"></a>

### 🔧 Simple Math Condition

工作流标识 `SimpleMathCondition+`　·　菜单 `essentials/utilities`

![🔧 Simple Math Condition · 接线图](art/node-079.svg)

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

![🔧 Simple Math Dual · 接线图](art/node-080.svg)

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
