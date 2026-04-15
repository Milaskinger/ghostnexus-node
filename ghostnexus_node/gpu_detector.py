"""
GhostNexus - Provider Node
GPU detection module (fake/mock for development without NVIDIA hardware).
"""

import logging
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class GPUInfo:
    """GPU hardware information."""

    model: str
    vram_mb: int
    temperature_c: Optional[int] = None
    utilization_pct: Optional[int] = None


def detect_gpu() -> Optional[GPUInfo]:
    """
    Detect available GPU. Uses pynvml if NVIDIA GPU present, otherwise returns mock data.
    Mock data allows development/testing without physical GPU.
    """
    try:
        import pynvml

        pynvml.nvmlInit()
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        name = pynvml.nvmlDeviceGetName(handle)
        if isinstance(name, bytes):
            name = name.decode("utf-8", errors="replace")
        mem_info = pynvml.nvmlDeviceGetMemoryInfo(handle)
        vram_mb = mem_info.total // (1024 * 1024)

        temp = None
        try:
            temp = pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)
        except Exception:
            pass

        util = None
        try:
            util = pynvml.nvmlDeviceGetUtilizationRates(handle)
            util = util.gpu if util else None
        except Exception:
            pass

        pynvml.nvmlShutdown()
        return GPUInfo(
            model=name.strip(),
            vram_mb=vram_mb,
            temperature_c=temp,
            utilization_pct=util,
        )
    except ImportError:
        logger.info("pynvml not installed, using mock GPU for development")
        return _get_mock_gpu()
    except Exception as e:
        logger.warning(f"GPU detection failed: {e}, using mock GPU")
        return _get_mock_gpu()


def _get_mock_gpu() -> GPUInfo:
    """Return fake GPU info for development/testing without NVIDIA hardware."""
    return GPUInfo(
        model="NVIDIA GeForce RTX 4090 (Mock)",
        vram_mb=24576,
        temperature_c=45,
        utilization_pct=0,
    )
