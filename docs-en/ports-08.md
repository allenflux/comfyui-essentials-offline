# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `DisplayAny` · Menu `essentials/utilities`

![🔧 Display Any · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Wildcard |
| Required | `mode` | `COMBO` | `raw value` / `tensor shape` |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-72"></a>

### 🔧 Empty Latent Size Picker

Workflow ID `SDXLEmptyLatentSizePicker+` · Menu `essentials/utilities`

![🔧 Empty Latent Size Picker · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resolution` | `COMBO` | Dropdown |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `width_override` | `INT` | 0 to 16384 |
| Required | `height_override` | `INT` | 0 to 16384 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |

<a name="node-73"></a>

### 🔧 Model Compile

Workflow ID `ModelCompile+` · Menu `essentials/utilities`

![🔧 Model Compile · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-74"></a>

### 🔧 Remove Latent Mask

Workflow ID `RemoveLatentMask+` · Menu `essentials/utilities`

![🔧 Remove Latent Mask · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-75"></a>

### 🔧 Simple Comparison

Workflow ID `SimpleComparison+` · Menu `essentials/utilities`

![🔧 Simple Comparison · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `*` | Wildcard |
| Required | `b` | `*` | Wildcard |
| Required | `comparison` | `COMBO` | Dropdown |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-76"></a>

### 🔧 Simple Condition

Workflow ID `SimpleCondition+` · Menu `essentials/utilities`

![🔧 Simple Condition · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `evaluate` | `*` | Wildcard |
| Required | `on_true` | `*` | Wildcard |
| Optional | `on_false` | `*` | Wildcard |
| Output 1 | `result` | `*` | Wildcard |

<a name="node-77"></a>

### 🔧 Simple Math

Workflow ID `SimpleMath+` · Menu `essentials/utilities`

![🔧 Simple Math · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `STRING` | Text |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Optional | `c` | `*` | Wildcard |
| Output 1 | `INT` | `INT` | Integer |
| Output 2 | `FLOAT` | `FLOAT` | Float |

<a name="node-78"></a>

### 🔧 Simple Math Boolean

Workflow ID `SimpleMathBoolean+` · Menu `essentials/utilities`

![🔧 Simple Math Boolean · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `BOOLEAN` | Boolean |
| Output 1 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-79"></a>

### 🔧 Simple Math Condition

Workflow ID `SimpleMathCondition+` · Menu `essentials/utilities`

![🔧 Simple Math Condition · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `evaluate` | `*` | Wildcard |
| Required | `on_true` | `STRING` | Text |
| Required | `on_false` | `STRING` | Text |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Optional | `c` | `*` | Wildcard |
| Output 1 | `INT` | `INT` | Integer |
| Output 2 | `FLOAT` | `FLOAT` | Float |

<a name="node-80"></a>

### 🔧 Simple Math Dual

Workflow ID `SimpleMathDual+` · Menu `essentials/utilities`

![🔧 Simple Math Dual · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value_1` | `STRING` | Text |
| Required | `value_2` | `STRING` | Text |
| Optional | `a` | `*` | Wildcard |
| Optional | `b` | `*` | Wildcard |
| Optional | `c` | `*` | Wildcard |
| Optional | `d` | `*` | Wildcard |
| Output 1 | `int_1` | `INT` | Integer |
| Output 2 | `float_1` | `FLOAT` | Float |
| Output 3 | `int_2` | `INT` | Integer |
| Output 4 | `float_2` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
