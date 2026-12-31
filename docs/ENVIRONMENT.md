# InferTune Development Environment

## Overview

This document describes the verified Python development environment for **InferTune** on Windows 11.

## Tooling & Runtime

- **Operating System:** Microsoft Windows 11 Home Single Language (Build 26200, 64-bit)
- **Git:** `2.56.1.windows.1`
- **Python (Virtual Environment):** `3.11.9` (`py -3.11 -m venv .venv`)
- **pip (in `.venv`):** `26.3.1`
- **WSL2:** Not installed (not required for CPU-based Python development; deferred to avoid unnecessary RAM overhead on a 5.92 GB usable RAM system)

## Installed Core Packages (`.venv`)

| Package | Version | Notes |
| --- | --- | --- |
| `torch` | `2.16.0+cpu` | CPU-only build (`--index-url https://download.pytorch.org/whl/cpu`) |
| `numpy` | `2.4.6` | Installed |
| `pandas` | `3.1.2` | Installed |
| `matplotlib` | `3.11.2` | Installed |
| `psutil` | `7.2.2` | Installed |
| `pytest` | `9.2.0` | Installed |
| `fastapi` | `0.170.8` | Installed |

Full pinned dependencies are recorded in [`requirements.txt`](../requirements.txt).

## Reproducing the Environment

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Verification

Run the environment verification script from the project root:

```powershell
.\.venv\Scripts\python.exe tests\verify_env.py
```

## Remaining Setup & Future Additions

- **ASGI Server (when needed):** Install `uvicorn` when implementing and serving FastAPI endpoints.
- **GPU / vLLM Tooling:** `vLLM` and CUDA-enabled PyTorch are **not** installed locally because this machine has no NVIDIA GPU. Cloud GPU instances (Linux + NVIDIA CUDA) will be needed for real GPU profiling and vLLM serving experiments.
- **Git Repository:** Initialize Git (`git init`) in the `infertune/` directory when ready to begin version-controlled development.
