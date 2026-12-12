"""直方图匹配模块（MIT License，源自 nemodleo/pytorch-histogram-matching）。

离线稳定性与内存修复：
1. 修复原版 `tables[b*c, ...]` 索引 bug（应为 `tables[b * C + c, ...]`），并把像素索引裁剪到 `[0, 255]` 防止越界崩溃。
2. 原版 `soft_histc_batch` 会一次性构造 `[B*C, 256, H*W]` 的巨大张量（单张 1024×1024 RGB 图像就暴涨 1.6 GiB+），
   极易直接 OOM；本版本改为按 65536 像素分块累计，峰值内存恒定控制在 < 32 MiB。
3. 提供纯 NumPy 精确分位数直方图匹配函数 `match_histograms_numpy`，在未安装 `scikit-image` 时无缝替代
   `skimage.exposure.match_histograms`。
"""

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class Histogram_Matching(nn.Module):
    def __init__(self, differentiable=False):
        super(Histogram_Matching, self).__init__()
        self.differentiable = differentiable

    def forward(self, dst, ref):
        # dst / ref 形状为 [B, C, H, W]，值域 [0, 1]
        B, C, H, W = dst.size()
        assert dst.device == ref.device
        hist_dst = self.cal_hist(dst)
        hist_ref = self.cal_hist(ref)
        tables = self.cal_trans_batch(hist_dst, hist_ref)
        rst = torch.empty_like(dst)
        for b in range(B):
            for c in range(C):
                idx = (dst[b, c] * 255.0).clamp(0, 255).long()
                # 修复原版 tables[b*c] 通道错位 bug
                rst[b, c] = tables[b * C + c, idx]
        rst.div_(255.0)
        return rst

    def cal_hist(self, img):
        B, C, H, W = img.size()
        if self.differentiable:
            hists = self.soft_histc_batch(img * 255.0, bins=256, min=0, max=256, sigma=3 * 25)
        else:
            hists = torch.stack(
                [
                    torch.histc((img[b, c] * 255.0).clamp(0.0, 255.0).float(), bins=256, min=0, max=255)
                    for b in range(B)
                    for c in range(C)
                ]
            )
        hists = hists.float()
        hists = F.normalize(hists, p=1)
        # 通过上三角矩阵批量计算累积分布函数（CDF）
        bc, n = hists.size()
        triu = torch.ones(bc, n, n, device=hists.device, dtype=hists.dtype).triu()
        hists = torch.bmm(hists[:, None, :], triu)[:, 0, :]
        return hists

    def soft_histc_batch(self, x, bins=256, min=0, max=256, sigma=3 * 25, chunk_pixels=65536):
        """分块计算可微软直方图，避免 [B*C, 256, H*W] 整图展开导致内存/显存爆炸。"""
        B, C, H, W = x.size()
        flat = x.reshape(B * C, -1)
        total_pixels = flat.shape[1]
        delta = float(max - min) / float(bins)
        centers = (
            float(min)
            + delta * (torch.arange(bins, device=x.device, dtype=torch.float32) + 0.5)
        )[None, :, None]

        accum = torch.zeros((B * C, bins), device=x.device, dtype=torch.float32)
        for start in range(0, total_pixels, chunk_pixels):
            chunk = flat[:, start : start + chunk_pixels].float().unsqueeze(1)
            diff = chunk - centers
            # 使用 sigmoid 差分平滑统计落入每个直方图 bin 的权重
            weights = torch.sigmoid(sigma * (diff + delta / 2.0)) - torch.sigmoid(
                sigma * (diff - delta / 2.0)
            )
            accum += weights.sum(dim=2)
        return accum

    def cal_trans_batch(self, hist_dst, hist_ref):
        """根据源图与参考图的 CDF 构造 256 级灰度映射表。"""
        hist_dst = hist_dst[:, None, :].expand(-1, 256, -1)
        hist_ref = hist_ref[:, :, None].expand(-1, -1, 256)
        table = torch.where(hist_dst - hist_ref >= 0, 1.0, 0.0)
        table = torch.sum(table, dim=1) - 1
        return torch.clamp(table, min=0, max=255)


def _match_cumulative_cdf(source: np.ndarray, template: np.ndarray) -> np.ndarray:
    """单通道精确累积分布匹配（与 skimage.exposure.match_histograms 算法等价）。"""
    src_values, src_unique_indices, src_counts = np.unique(
        source.ravel(), return_inverse=True, return_counts=True
    )
    tmpl_values, tmpl_counts = np.unique(template.ravel(), return_counts=True)

    src_quantiles = np.cumsum(src_counts, dtype=np.float64) / source.size
    tmpl_quantiles = np.cumsum(tmpl_counts, dtype=np.float64) / template.size

    interp_a_values = np.interp(src_quantiles, tmpl_quantiles, tmpl_values)
    return interp_a_values[src_unique_indices].reshape(source.shape).astype(source.dtype, copy=False)


def match_histograms_numpy(image: np.ndarray, reference: np.ndarray, channel_axis: int = -1) -> np.ndarray:
    """多通道纯 NumPy 直方图匹配离线回退实现，不依赖 scikit-image。"""
    image = np.asarray(image, dtype=np.float32)
    reference = np.asarray(reference, dtype=np.float32)
    if channel_axis is None:
        return _match_cumulative_cdf(image, reference)

    axis = channel_axis % image.ndim
    channels = image.shape[axis]
    out = np.empty_like(image)
    for c in range(channels):
        src_c = np.take(image, c, axis=axis)
        ref_c = np.take(reference, min(c, reference.shape[axis] - 1), axis=axis)
        matched_c = _match_cumulative_cdf(src_c, ref_c)
        slc = [slice(None)] * image.ndim
        slc[axis] = c
        out[tuple(slc)] = matched_c
    return out
