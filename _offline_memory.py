"""离线自定义节点的运行前内存/显存预检工具。

在分配大张量（放大图像、批量扩展、拼接帧、创建大尺寸遮罩等）之前，
优先通过 ComfyUI 内置的 `comfy.memory_management.check_cpu_allocation` 或容器 cgroup 限额检查剩余可用内存；
超出预算时主动抛出 `RAMPressureInterrupt` / `MemoryBudgetExceeded`，避免触发容器 OOM Killer 导致整个服务重启。
"""

import torch


def tensor_bytes(tensor):
    """计算张量实际占用的字节数。"""
    return tensor.numel() * tensor.element_size()


def checked_mul(*dims):
    """安全连乘多个非负整数维度，防止负数或异常尺寸绕过内存预检。"""
    total = 1
    for d in dims:
        d = int(d)
        if d < 0:
            raise ValueError(f"Negative dimension or count: {d}")
        total *= d
    return total


class MemoryBudgetExceeded(RuntimeError):
    """目标工作集超出当前设备（RAM/VRAM）可用预算时抛出的异常。"""


def _check_cpu_fallback(required_bytes, operation):
    """当基础 ComfyUI 版本尚未提供 check_cpu_allocation 时的容器级 cgroup 回退检查。"""
    avail = estimate_cgroup_cpu_available_bytes()
    if avail is None:
        return
    if required_bytes > avail:
        raise MemoryBudgetExceeded(
            f"{operation} needs {required_bytes / 2**20:.1f} MiB of additional CPU RAM, "
            f"but the available container budget is {avail / 2**20:.1f} MiB. "
            "Reduce the dimensions, batch size, or frame count and try again."
        )


def check_allocation(required_bytes, device, operation):
    """在真正分配张量前预检目标设备是否有足够空闲内存/显存。

    - CPU：优先调用 ComfyUI 主仓的 `check_cpu_allocation`（会抛出 RAMPressureInterrupt），
      旧版镜像无该函数时自动退化到 cgroup v2/v1 + /proc/meminfo 估算。
    - CUDA/MPS：通过 `model_management.get_free_memory` / MPS API 预留 10% 安全余量。
    - 注意：所有 `comfy.*` 导入均延后到调用期，防止 CPU-only 容器启动导入阶段触发 CUDA 初始化报错。
    """
    required_bytes = int(required_bytes)
    if required_bytes <= 0:
        return
    target = torch.get_default_device() if device is None else torch.device(device)
    if target.type == "cpu":
        from comfy import memory_management

        check_cpu = getattr(memory_management, "check_cpu_allocation", None)
        if check_cpu is not None:
            check_cpu(required_bytes, target, operation)
        else:
            _check_cpu_fallback(required_bytes, operation)
        return
    if target.type == "meta":
        return
    if target.type == "mps":
        from comfy import memory_management

        check_cpu = getattr(memory_management, "check_cpu_allocation", None)
        if check_cpu is not None:
            check_cpu(required_bytes, torch.device("cpu"), operation)
        else:
            _check_cpu_fallback(required_bytes, operation)
        if not hasattr(torch.mps, "recommended_max_memory"):
            return
        available = torch.mps.recommended_max_memory() - torch.mps.driver_allocated_memory()
    else:
        from comfy import model_management

        available = model_management.get_free_memory(target)
    available = max(0, int(available))
    # 预留 10% 余量，给分配器对齐和相邻算子留出缓冲空间
    budget = available - available // 10
    if required_bytes > budget:
        raise MemoryBudgetExceeded(
            f"{operation} needs {required_bytes / 2**20:.1f} MiB of additional memory on "
            f"{target}, but the available budget is {budget / 2**20:.1f} MiB. "
            "Reduce the dimensions, batch size, or frame count and try again."
        )


def estimate_cgroup_cpu_available_bytes():
    """估算当前进程可用的保守 CPU 物理内存（尊重容器 cgroup 限额，不把 swap 计入安全预算）。"""
    try:
        from comfy import system_memory

        avail = int(system_memory.virtual_memory_available())
        # 与 check_allocation 保持一致，预留 10% 余量
        return max(0, avail - avail // 10)
    except Exception:
        pass

    candidates = []
    # 读取 Linux cgroup v2 内存上限与当前用量（扣减可回收的 inactive_file 页缓存）
    try:
        with open("/sys/fs/cgroup/memory.max", "r", encoding="utf-8") as f:
            raw_max = f.read().strip()
        if raw_max != "max":
            cg_max = int(raw_max)
            with open("/sys/fs/cgroup/memory.current", "r", encoding="utf-8") as f:
                cg_cur = int(f.read().strip())
            reclaimable = 0
            try:
                with open("/sys/fs/cgroup/memory.stat", "r", encoding="utf-8") as f:
                    for line in f:
                        if line.startswith(("inactive_file ", "file ")):
                            parts = line.split()
                            if parts[0] == "inactive_file":
                                reclaimable = int(parts[1])
                                break
            except OSError:
                pass
            cg_avail = max(0, cg_max - max(0, cg_cur - reclaimable))
            candidates.append(cg_avail)
    except (OSError, ValueError):
        pass

    # 若非 cgroup v2，尝试读取 cgroup v1 限额
    if not candidates:
        try:
            with open("/sys/fs/cgroup/memory/memory.limit_in_bytes", "r", encoding="utf-8") as f:
                cg_max = int(f.read().strip())
            if cg_max < (1 << 60):
                with open("/sys/fs/cgroup/memory/memory.usage_in_bytes", "r", encoding="utf-8") as f:
                    cg_cur = int(f.read().strip())
                candidates.append(max(0, cg_max - cg_cur))
        except (OSError, ValueError):
            pass

    # 同时参考宿主机 /proc/meminfo 中的 MemAvailable，取二者较小值
    try:
        with open("/proc/meminfo", "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("MemAvailable:"):
                    candidates.append(int(line.split()[1]) * 1024)
                    break
    except (OSError, ValueError):
        pass

    if not candidates:
        try:
            import psutil

            candidates.append(int(psutil.virtual_memory().available))
        except Exception:
            pass

    if not candidates:
        return None
    avail = min(candidates)
    # 额外保留 10% + 128 MiB 安全底线，避免边缘触发 OOM Kill
    return max(0, avail - avail // 10 - (128 * 1024 * 1024))
