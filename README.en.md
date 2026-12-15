# Essentials

[简体中文](README.md) · English

## About

Batch images, match colors to a reference, draw text and adjust sampling conditions within ComfyUI.

**Features**

- Match colors using a masked region of a reference image
- Adjust color space, match strength and batch size
- Inspect dimensions, tensor shapes and batch counts

<a name="catalog"></a>

[Browse all 85 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Match colors to a reference image</summary>

1. Prepare source and reference images.
2. Check image dimensions.
3. Match colors to the reference.
4. Preview the color adjustment.

Nodes · [🔧 Get Image Size](docs-en/ports-04.md#node-35) · [🔧 Image Color Match](docs-en/ports-03.md#node-27)

![Match colors to a reference image (Chinese diagram)](docs-cn/art/workflow.svg)

![🔧 Get Image Size wiring diagram](docs-cn/art/node-035.svg)

</details>

<details>
<summary>Image flip on the x axis</summary>

The workflow flips a solid image with `axis=x` and previews it.

Example node · [🔧 Image Flip](docs-en/ports-02.md#node-17)

![Image flip on the x axis](docs-cn/art/node-017.svg)

</details>

## ComfyUI workflow

[Image flip on the x axis · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/022-image-flip.json)

The preview should measure `96 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-essentials-offline@1.1.2 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `🔧 Image Color Match`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
