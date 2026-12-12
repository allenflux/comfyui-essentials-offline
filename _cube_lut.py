"""纯 NumPy 实现的离线 IRIDAS `.cube` 1D / 3D LUT 解析与三线性插值器。

原版 `ImageApplyLUT+` 依赖重型包 `colour-science`；
在离线镜像未安装 `colour-science` 时，本模块直接完成 `.cube` 调色表的解析与查表插值，实现零外部依赖运行。
"""

import numpy as np


class OfflineCubeLUT:
    """兼容 colour-science LUT 接口的轻量级 1D / 3D 查表对象。"""

    def __init__(self, table: np.ndarray, domain: np.ndarray, name: str = "", is_3d: bool = True):
        # table: 1D 时形状为 (N, 3)；3D 时按 [R, G, B, 3] 排列
        self.table = table.astype(np.float32, copy=False)
        # domain: 形状为 (2, 3)，第 0 行为输入下界 DOMAIN_MIN，第 1 行为上界 DOMAIN_MAX
        self.domain = domain.astype(np.float32, copy=False)
        self.name = name
        self.is_3d = is_3d

    def apply(self, rgb: np.ndarray) -> np.ndarray:
        """将 LUT 应用到任意形状的 (..., 3) RGB 浮点数组上。"""
        arr = np.asarray(rgb, dtype=np.float32)
        orig_shape = arr.shape
        flat = arr.reshape(-1, 3)

        # 按定义域归一化到 [0, 1] 并裁剪防越界
        dom_min = self.domain[0]
        dom_max = self.domain[1]
        denom = np.where((dom_max - dom_min) == 0, 1.0, dom_max - dom_min)
        norm = np.clip((flat - dom_min) / denom, 0.0, 1.0)

        if not self.is_3d:
            # 3x1D LUT：RGB 三个通道各自做一维线性插值
            size = self.table.shape[0]
            if size <= 1:
                out = np.broadcast_to(self.table[0], flat.shape).copy()
            else:
                scaled = norm * (size - 1)
                idx0 = np.floor(scaled).astype(np.int32)
                idx1 = np.minimum(idx0 + 1, size - 1)
                frac = scaled - idx0
                out = np.empty_like(flat)
                for c in range(3):
                    out[:, c] = (
                        self.table[idx0[:, c], c] * (1.0 - frac[:, c])
                        + self.table[idx1[:, c], c] * frac[:, c]
                    )
            return out.reshape(orig_shape)

        # 3D LUT：在 8 个相邻立方体顶点间执行标准三线性插值
        size = self.table.shape[0]
        if size <= 1:
            return np.broadcast_to(self.table[0, 0, 0], flat.shape).copy().reshape(orig_shape)

        scaled = norm * (size - 1)
        idx0 = np.floor(scaled).astype(np.int32)
        idx1 = np.minimum(idx0 + 1, size - 1)
        frac = scaled - idx0

        r0, g0, b0 = idx0[:, 0], idx0[:, 1], idx0[:, 2]
        r1, g1, b1 = idx1[:, 0], idx1[:, 1], idx1[:, 2]
        fr, fg, fb = frac[:, 0:1], frac[:, 1:2], frac[:, 2:3]

        tbl = self.table
        c000 = tbl[r0, g0, b0]
        c100 = tbl[r1, g0, b0]
        c010 = tbl[r0, g1, b0]
        c110 = tbl[r1, g1, b0]
        c001 = tbl[r0, g0, b1]
        c101 = tbl[r1, g0, b1]
        c011 = tbl[r0, g1, b1]
        c111 = tbl[r1, g1, b1]

        # 依次沿 R、G、B 三个维度插值合并
        c00 = c000 * (1.0 - fr) + c100 * fr
        c10 = c010 * (1.0 - fr) + c110 * fr
        c01 = c001 * (1.0 - fr) + c101 * fr
        c11 = c011 * (1.0 - fr) + c111 * fr

        c0 = c00 * (1.0 - fg) + c10 * fg
        c1 = c01 * (1.0 - fg) + c11 * fg

        out = c0 * (1.0 - fb) + c1 * fb
        return out.reshape(orig_shape)


def read_iridas_cube(path: str) -> OfflineCubeLUT:
    """解析标准 IRIDAS `.cube` 文件（支持 LUT_1D_SIZE / LUT_3D_SIZE 与 DOMAIN_MIN/MAX）。"""
    title = ""
    size_1d = None
    size_3d = None
    domain_min = np.array([0.0, 0.0, 0.0], dtype=np.float32)
    domain_max = np.array([1.0, 1.0, 1.0], dtype=np.float32)
    data = []

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            upper = line.upper()
            if upper.startswith("TITLE"):
                parts = line.split(None, 1)
                if len(parts) > 1:
                    title = parts[1].strip().strip('"')
            elif upper.startswith("LUT_1D_SIZE"):
                size_1d = int(line.split()[1])
            elif upper.startswith("LUT_3D_SIZE"):
                size_3d = int(line.split()[1])
            elif upper.startswith("DOMAIN_MIN"):
                vals = [float(v) for v in line.split()[1:4]]
                domain_min = np.array(vals, dtype=np.float32)
            elif upper.startswith("DOMAIN_MAX"):
                vals = [float(v) for v in line.split()[1:4]]
                domain_max = np.array(vals, dtype=np.float32)
            elif upper.startswith(("LUT_1D_INPUT_RANGE", "LUT_3D_INPUT_RANGE")):
                vals = [float(v) for v in line.split()[1:3]]
                domain_min = np.array([vals[0]] * 3, dtype=np.float32)
                domain_max = np.array([vals[1]] * 3, dtype=np.float32)
            else:
                parts = line.split()
                if len(parts) >= 3:
                    try:
                        data.append((float(parts[0]), float(parts[1]), float(parts[2])))
                    except ValueError:
                        continue

    domain = np.stack([domain_min, domain_max], axis=0)
    arr = np.asarray(data, dtype=np.float32)

    if size_3d is not None:
        expected = size_3d ** 3
        if arr.shape[0] != expected:
            raise ValueError(
                f"Invalid 3D .cube LUT {path}: expected {expected} entries for size {size_3d}, got {arr.shape[0]}"
            )
        # 按 IRIDAS .cube 规范，文件中 R 变化最快、其次 G、最后 B，即原始顺序为 (B, G, R, 3)
        # 转置为 (R, G, B, 3) 以与 colour-science 保持一致
        table = arr.reshape((size_3d, size_3d, size_3d, 3)).transpose((2, 1, 0, 3)).copy()
        return OfflineCubeLUT(table=table, domain=domain, name=title, is_3d=True)

    if size_1d is not None:
        if arr.shape[0] != size_1d:
            raise ValueError(
                f"Invalid 1D .cube LUT {path}: expected {size_1d} entries, got {arr.shape[0]}"
            )
        return OfflineCubeLUT(table=arr, domain=domain, name=title, is_3d=False)

    raise ValueError(f"Unsupported .cube LUT {path}: missing LUT_1D_SIZE / LUT_3D_SIZE")
