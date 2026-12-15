# Essentials · Node reference

[Node index](nodes.md) · [Previous](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [🔧 Simple Math Float](#node-81) | `SimpleMathFloat+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Int](#node-82) | `SimpleMathInt+` | 1 / 0 | `INT` |
| [🔧 Simple Math Percent](#node-83) | `SimpleMathPercent+` | 1 / 0 | `FLOAT` |
| [🔧 Simple Math Slider](#node-84) | `SimpleMathSlider+` | 4 / 0 | `FLOAT` · `INT` |
| [🔧 Simple Math Slider low-res](#node-85) | `SimpleMathSliderLowRes+` | 4 / 0 | `FLOAT` · `INT` |

<a name="node-81"></a>

### 🔧 Simple Math Float

Workflow ID `SimpleMathFloat+` · Menu `essentials/utilities`

![🔧 Simple Math Float · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Float |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-82"></a>

### 🔧 Simple Math Int

Workflow ID `SimpleMathInt+` · Menu `essentials/utilities`

![🔧 Simple Math Int · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | Integer |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-83"></a>

### 🔧 Simple Math Percent

Workflow ID `SimpleMathPercent+` · Menu `essentials/utilities`

![🔧 Simple Math Percent · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | 0 to 1 |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-84"></a>

### 🔧 Simple Math Slider

Workflow ID `SimpleMathSlider+` · Menu `essentials/utilities`

![🔧 Simple Math Slider · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | 0.0 to 1.0 |
| Required | `min` | `FLOAT` | Float |
| Required | `max` | `FLOAT` | Float |
| Required | `rounding` | `INT` | 0 to 10 |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `INT` | `INT` | Integer |

<a name="node-85"></a>

### 🔧 Simple Math Slider low-res

Workflow ID `SimpleMathSliderLowRes+` · Menu `essentials/utilities`

![🔧 Simple Math Slider low-res · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | 0 to 10 |
| Required | `min` | `FLOAT` | Float |
| Required | `max` | `FLOAT` | Float |
| Required | `rounding` | `INT` | 0 to 10 |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `INT` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-08.md)
