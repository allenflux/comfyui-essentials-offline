"""comfyui-essentials-offline 离线功能、稳定性修复与防 OOM 验收测试。"""

import importlib
import os
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import torch

# CPU-only 容器中模拟 ComfyUI `--cpu` 模式，防止导入 ComfyUI 核心 nodes.py 时尝试初始化 CUDA
if not torch.cuda.is_available():
    try:
        import comfy.cli_args

        comfy.cli_args.args.cpu = True
    except Exception:
        pass




def _load_pkg():
    """以与 ComfyUI 相同的自定义节点包形式动态加载当前仓库。"""
    repo_root = Path(__file__).resolve().parent.parent
    parent = str(repo_root.parent)
    if parent not in sys.path:
        sys.path.insert(0, parent)
    # 兼容仓库目录带连字符的情况，通过 importlib 按标准包加载
    import importlib.util

    pkg_name = "comfyui_essentials_offline_testpkg"
    if pkg_name in sys.modules:
        return sys.modules[pkg_name]
    spec = importlib.util.spec_from_file_location(
        pkg_name,
        str(repo_root / "__init__.py"),
        submodule_search_locations=[str(repo_root)],
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules[pkg_name] = mod
    spec.loader.exec_module(mod)
    return mod


def _oom_exc_types(pkg):
    mem_mod = importlib.import_module(f"{pkg.__name__}._offline_memory")
    excs = [mem_mod.MemoryBudgetExceeded]
    try:
        from comfy.memory_management import RAMPressureInterrupt

        excs.append(RAMPressureInterrupt)
    except Exception:
        pass
    return tuple(excs)


def test_import_and_node_inventory():
    t0 = time.perf_counter()
    pkg = _load_pkg()
    dt = time.perf_counter() - t0
    assert pkg.WEB_DIRECTORY == "./js"
    # 与上游 ComfyUI_essentials 保持 100% 一致的 85 个节点 ID
    assert len(pkg.NODE_CLASS_MAPPINGS) == 85, f"Unexpected node count: {len(pkg.NODE_CLASS_MAPPINGS)}"
    assert set(pkg.NODE_CLASS_MAPPINGS.keys()) == set(pkg.NODE_DISPLAY_NAME_MAPPINGS.keys())
    # 验证启动阶段未急切导入重型可选库
    for forbidden in ("kornia", "cv2", "numba", "colour", "skimage", "rembg", "pixeloe"):
        assert forbidden not in sys.modules, f"{forbidden} should not be eagerly imported at startup"
    print(f"[PASS] import_and_node_inventory: {len(pkg.NODE_CLASS_MAPPINGS)} nodes in {dt:.3f}s")


def test_offline_fallbacks():
    pkg = _load_pkg()
    N = pkg.NODE_CLASS_MAPPINGS

    # 1. ImageSeamCarving+ (无 numba 纯 NumPy 回退：缩小 + 放大，backward + forward)
    img = torch.rand(1, 24, 32, 3)
    out_shrink = N["ImageSeamCarving+"]().execute(img, 24, 20, "backward", "width-first")[0]
    assert out_shrink.shape == (1, 20, 24, 3)
    out_expand = N["ImageSeamCarving+"]().execute(img, 36, 26, "forward", "height-first")[0]
    assert out_expand.shape == (1, 26, 36, 3)

    # 2. ImageApplyLUT+ (无 colour-science，纯 NumPy IRIDAS .cube 3D & 1D 解析)
    cube_mod = importlib.import_module(f"{pkg.__name__}._cube_lut")
    with tempfile.TemporaryDirectory() as td:
        # 构造一个 R/B 互换的 2x2x2 3D .cube LUT（按 IRIDAS 规范：R 变化最快，其次 G，最后 B）
        lut3d_path = os.path.join(td, "swap_rb.cube")
        lines = ["TITLE \"SwapRB\"", "LUT_3D_SIZE 2"]
        for b in (0.0, 1.0):
            for g in (0.0, 1.0):
                for r in (0.0, 1.0):
                    lines.append(f"{b} {g} {r}")
        Path(lut3d_path).write_text("\n".join(lines), encoding="utf-8")
        lut3d = cube_mod.read_iridas_cube(lut3d_path)
        sample = np.array([[[0.8, 0.4, 0.1]]], dtype=np.float32)
        res = lut3d.apply(sample)
        assert np.allclose(res, np.array([[[0.1, 0.4, 0.8]]], dtype=np.float32), atol=1e-5), res

        lut1d_path = os.path.join(td, "invert.cube")
        Path(lut1d_path).write_text("LUT_1D_SIZE 2\n1.0 1.0 1.0\n0.0 0.0 0.0\n", encoding="utf-8")
        lut1d = cube_mod.read_iridas_cube(lut1d_path)
        res1d = lut1d.apply(sample)
        assert np.allclose(res1d, 1.0 - sample, atol=1e-5), res1d

    # 3. ImageSmartSharpen+ (无 cv2，回退到 kornia.filters.bilateral_blur)
    sharp = N["ImageSmartSharpen+"]().execute(torch.rand(1, 32, 32, 3), 5, 0.75, 2.0, 0.5)[0]
    assert sharp.shape == (1, 32, 32, 3) and torch.isfinite(sharp).all()

    # 4. ImageHistogramMatch+ (pytorch 分块 no_grad + skimage 纯 NumPy 回退)
    src_img = torch.rand(2, 32, 32, 3)
    ref_img = torch.rand(1, 32, 32, 3) * 0.5 + 0.25
    hm_pt = N["ImageHistogramMatch+"]().execute(src_img, ref_img, "pytorch", 1.0, "cpu")[0]
    assert hm_pt.shape == src_img.shape and not hm_pt.requires_grad and torch.isfinite(hm_pt).all()
    hm_np = N["ImageHistogramMatch+"]().execute(src_img, ref_img, "skimage", 1.0, "cpu")[0]
    assert hm_np.shape == src_img.shape and torch.isfinite(hm_np).all()

    # 5. LoadCLIPSegModels+ 离线模式下立即报错，不阻塞联网
    try:
        N["LoadCLIPSegModels+"]().execute()
    except RuntimeError as e:
        assert "local_files_only=True" in str(e) or "CLIPSeg" in str(e)
    print("[PASS] offline_fallbacks")


def test_bug_fixes_and_core_ops():
    pkg = _load_pkg()
    N = pkg.NODE_CLASS_MAPPINGS
    utils_mod = importlib.import_module(f"{pkg.__name__}.utils")
    sampling_mod = importlib.import_module(f"{pkg.__name__}.sampling")

    # ImageComposite+ 边界裁剪 + 负坐标不崩溃
    dst = torch.zeros(1, 32, 32, 3)
    src = torch.ones(1, 16, 16, 3)
    comp = N["ImageComposite+"]().execute(dst, src, 24, 24, 0, 0)[0]
    assert comp.shape == (1, 32, 32, 3) and comp[0, 31, 31, 0].item() == 1.0
    comp_neg = N["ImageComposite+"]().execute(dst, src, -8, -8, 0, 0)[0]
    assert comp_neg[0, 0, 0, 0].item() == 1.0 and comp_neg[0, 10, 10, 0].item() == 0.0

    # MaskBoundingBox+ 全零空遮罩不崩溃
    zero_mask = torch.zeros(1, 32, 32)
    m_out, i_out, x, y, w, h = N["MaskBoundingBox+"]().execute(zero_mask, 4, 0)
    assert (x, y, w, h) == (0, 0, 32, 32) and m_out.shape == (1, 32, 32)

    # TransitionMask+ transition == 1 不除零 + circle 模式正常
    tm1 = N["TransitionMask+"]().execute(32, 32, 1, 0, 1, "circle", "linear")[0]
    assert tm1.shape == (1, 32, 32) and torch.isfinite(tm1).all()
    tm4 = N["TransitionMask+"]().execute(32, 32, 4, 0, 4, "circle", "in-out")[0]
    assert tm4.shape == (4, 32, 32)

    # DrawText+ 正常文本与空文本
    txt_img, txt_mask = N["DrawText+"]().execute(
        "Hi", "ShareTechMono-Regular.ttf", 24, "#FFFFFF", "#00000000", 2, 1, "#000000", "center", "center", 0, 0, "ltr"
    )
    assert txt_img.ndim == 4 and txt_mask.ndim == 3
    empty_img, _ = N["DrawText+"]().execute(
        "", "ShareTechMono-Regular.ttf", 24, "#FFFFFF", "#00000000", 0, 0, "#000000", "left", "top", 0, 0, "ltr"
    )
    assert empty_img.shape[1] >= 1 and empty_img.shape[2] >= 1

    # SimpleMath+ Python 3.12+ 常量表达式 + 幂运算防 DoS + SimpleMathSliderLowRes+ 返回 2-tuple
    assert N["SimpleMath+"]().execute("a * 2 + min(b, 5)", a=3, b=10) == (11, 11.0)
    try:
        N["SimpleMath+"]().execute("2 ** 1000000")
        assert False, "Expected ValueError on huge exponent"
    except ValueError:
        pass
    s_f, s_i = N["SimpleMathSliderLowRes+"]().execute(5, 0.0, 10.0, 1)
    assert s_f == 5.0 and s_i == 5

    # parse_string_to_list 递增、递减与 step==0 防死循环
    assert utils_mod.parse_string_to_list("0...1+0.5") == [0.0, 0.5, 1.0]
    assert utils_mod.parse_string_to_list("2...0+1") == [2, 1, 0]
    try:
        utils_mod.parse_string_to_list("0...10+0")
        assert False, "Expected ValueError on step==0"
    except ValueError:
        pass

    # slerp 共线向量无 NaN
    v = torch.randn(2, 4, 8, 8)
    sl = sampling_mod.slerp(0.5, v, v)
    assert torch.isfinite(sl).all() and torch.allclose(sl, v, atol=1e-5)

    # ImageTile+ -> ImageUntile+ + ImageResize+ + MaskBatch+ + MaskExpandBatch+
    sample = torch.rand(1, 32, 32, 3)
    tiles, tw, th, ox, oy = N["ImageTile+"]().execute(sample, 2, 2, 0.25, 0, 0)
    untiled = N["ImageUntile+"]().execute(tiles, ox, oy, 2, 2)[0]
    assert untiled.shape == sample.shape
    resized, rw, rh = N["ImageResize+"]().execute(sample, 48, 24, "pad", "bilinear", "always", 8)
    assert (rw, rh) == (48, 24) and resized.shape == (1, 24, 48, 3)
    m_exp = N["MaskExpandBatch+"]().execute(torch.ones(2, 16, 16), 5, "expand")[0]
    assert m_exp.shape == (5, 16, 16)
    m_bat = N["MaskBatch+"]().execute(torch.ones(1, 16, 16), torch.zeros(1, 24, 24))[0]
    assert m_bat.shape == (2, 16, 16)

    # NoiseFromImage+ 纯色图 + noise_size==0 无 NaN 崩溃
    solid = torch.full((1, 16, 16, 3), 0.5)
    noisy = N["NoiseFromImage+"]().execute(solid, 0.0, 0.2, 0.5, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0)[0]
    assert noisy.shape == solid.shape and torch.isfinite(noisy).all()

    # ImageToDevice+ CPU-only 不报错
    dev_img = N["ImageToDevice+"]().execute(sample, "cpu")[0]
    assert dev_img.shape == sample.shape

    # PlotParameters+ 窄图字号下限保护
    params = [
        {
            "time": 0.1,
            "seed": 1,
            "width": 16,
            "height": 16,
            "sampler": "euler",
            "scheduler": "simple",
            "steps": 4,
            "guidance": 3.5,
            "max_shift": 1.15,
            "base_shift": 0.5,
            "denoise": 1.0,
            "prompt": "test",
            "lora": None,
            "lora_strength": 0,
        }
    ]
    plotted = N["PlotParameters+"]().execute(torch.rand(1, 16, 16, 3), params, "none", "none", 1, "true", "true")[0]
    assert plotted.ndim == 4 and plotted.shape[2] == 16
    print("[PASS] bug_fixes_and_core_ops")


def test_oom_preflight_guards():
    pkg = _load_pkg()
    N = pkg.NODE_CLASS_MAPPINGS
    oom_excs = _oom_exc_types(pkg)
    tiny_img = torch.zeros(1, 64, 64, 3)
    tiny_mask = torch.zeros(1, 64, 64)

    cases = [
        ("ImageResize+ 16K×16K×4", lambda: N["ImageResize+"]().execute(torch.zeros(4, 16, 16, 3), 16384, 16384, "stretch", "bilinear", "always", 0)),
        ("ImageExpandBatch+ 200000", lambda: N["ImageExpandBatch+"]().execute(tiny_img, 200000, "expand")),
        ("MaskExpandBatch+ 500000", lambda: N["MaskExpandBatch+"]().execute(tiny_mask, 500000, "repeat all")),
        ("TransitionMask+ 2000×4096×4096", lambda: N["TransitionMask+"]().execute(4096, 4096, 2000, 0, 2000, "fade", "linear")),
        ("SDXLEmptyLatentSizePicker+ 4096×16K", lambda: N["SDXLEmptyLatentSizePicker+"]().execute("1024x1024 (1.0)", 4096, 16384, 16384)),
        ("ImageTile+ 1024×1024×128×128", lambda: N["ImageTile+"]().execute(torch.zeros(64, 1024, 1024, 3), 256, 256, 0.5, 0, 0)),
    ]

    for label, fn in cases:
        t0 = time.perf_counter()
        try:
            fn()
            raise AssertionError(f"{label} did not trigger OOM guard!")
        except oom_excs as exc:
            ms = (time.perf_counter() - t0) * 1000
            print(f"  [GUARDED in {ms:.1f} ms] {label} -> {type(exc).__name__}: {str(exc)[:110]}")
    print("[PASS] oom_preflight_guards")


if __name__ == "__main__":
    test_import_and_node_inventory()
    test_offline_fallbacks()
    test_bug_fixes_and_core_ops()
    test_oom_preflight_guards()
    print("ALL TESTS PASSED")
