"""Environment verification script for InferTune."""

from __future__ import annotations

import importlib
import platform
import subprocess
import sys
from typing import Any


REQUIRED_PACKAGES = [
    "torch",
    "numpy",
    "pandas",
    "matplotlib",
    "psutil",
    "pytest",
    "fastapi",
]


def check_imports() -> dict[str, str]:
    """Import all required packages and return their versions."""
    versions: dict[str, str] = {}
    for pkg in REQUIRED_PACKAGES:
        module = importlib.import_module(pkg)
        versions[pkg] = getattr(module, "__version__", "unknown")
    return versions


def get_windows_gpus() -> list[str]:
    """Query Windows WMI/CIM for display adapters without assuming NVIDIA."""
    if platform.system() != "Windows":
        return []
    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if result.returncode == 0:
            return [line.strip() for line in result.stdout.splitlines() if line.strip()]
    except Exception:
        pass
    return []


def collect_environment_report() -> dict[str, Any]:
    """Collect verified Python, PyTorch, CPU, RAM, and GPU details."""
    import psutil
    import torch

    vm = psutil.virtual_memory()
    cpu_freq = psutil.cpu_freq()

    report: dict[str, Any] = {
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "os": f"{platform.system()} {platform.release()} ({platform.version()})",
        "architecture": platform.machine(),
        "cpu_processor": platform.processor(),
        "cpu_physical_cores": psutil.cpu_count(logical=False),
        "cpu_logical_processors": psutil.cpu_count(logical=True),
        "cpu_max_freq_mhz": round(cpu_freq.max, 1) if cpu_freq else None,
        "ram_total_gb": round(vm.total / (1024**3), 2),
        "ram_available_gb": round(vm.available / (1024**3), 2),
        "torch_version": torch.__version__,
        "cuda_available": torch.cuda.is_available(),
        "cuda_device_count": torch.cuda.device_count(),
        "system_gpus": get_windows_gpus(),
        "packages": check_imports(),
    }
    return report


def main() -> int:
    report = collect_environment_report()

    print("=== InferTune Environment Verification ===")
    print(f"Python Version      : {report['python_version']}")
    print(f"Python Executable   : {report['python_executable']}")
    print(f"OS                  : {report['os']} [{report['architecture']}]")
    print(f"CPU                 : {report['cpu_processor']}")
    print(
        f"CPU Cores           : {report['cpu_physical_cores']} physical / "
        f"{report['cpu_logical_processors']} logical"
    )
    print(f"CPU Max Freq (MHz)  : {report['cpu_max_freq_mhz']}")
    print(
        f"System RAM          : {report['ram_total_gb']} GB total / "
        f"{report['ram_available_gb']} GB available"
    )
    print(f"PyTorch Version     : {report['torch_version']}")
    print(f"CUDA Available      : {report['cuda_available']}")
    print(f"CUDA Device Count   : {report['cuda_device_count']}")
    print(f"Detected System GPUs: {', '.join(report['system_gpus']) or 'None detected'}")
    print("\nRequired Package Imports:")
    for pkg, ver in report["packages"].items():
        print(f"  - {pkg}: {ver} (OK)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
