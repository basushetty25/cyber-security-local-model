"""Verify local Python, hardware, directory structure, and tool readiness.

Uses only the Python standard library so it can run on Day 1 before any
third-party packages are installed.
"""

from __future__ import annotations

import ctypes
import platform
import shutil
import subprocess
import sys
from pathlib import Path

REQUIRED_DIRS = [
    "models",
    "datasets/raw",
    "datasets/processed",
    "data_preprocessing",
    "training",
    "rag",
    "embeddings",
    "backend",
    "frontend",
    "integrations",
    "evaluation",
    "reports",
    "notebooks",
    "scripts",
    "tests",
    "docs",
]


def get_total_ram_gb() -> float | None:
    """Return total physical system RAM in GiB on Windows, or None elsewhere."""
    if platform.system() != "Windows":
        return None

    class MemoryStatusEx(ctypes.Structure):
        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    status = MemoryStatusEx()
    status.dwLength = ctypes.sizeof(MemoryStatusEx)
    if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        return round(status.ullTotalPhys / (1024**3), 2)
    return None


def run_version_check(command: list[str]) -> str:
    """Run a quick CLI version check safely and return one-line output."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        output = (result.stdout or result.stderr).strip().splitlines()
        return output[0] if output else f"exit code {result.returncode}"
    except FileNotFoundError:
        return "NOT FOUND"
    except Exception as exc:  # noqa: BLE001 - diagnostic output only
        return f"ERROR: {exc}"


def main() -> int:
    """Print environment diagnostics and return 0 if Day 1 checks pass."""
    project_root = Path(__file__).resolve().parent.parent
    print("=== Day 1 Environment Verification ===")
    print(f"Project Root : {project_root}")
    print(f"OS           : {platform.platform()}")
    print(f"Python       : {sys.version.split()[0]} ({sys.executable})")

    py_ok = (3, 10) <= sys.version_info[:2] <= (3, 12)
    if not py_ok:
        print("  [WARN] Recommended Python version is 3.10 - 3.12 for ML libraries.")

    ram_gb = get_total_ram_gb()
    if ram_gb is not None:
        print(f"Total RAM    : {ram_gb} GiB")

    disk_usage = shutil.disk_usage(project_root)
    free_gb = round(disk_usage.free / (1024**3), 2)
    print(f"Free Disk    : {free_gb} GiB on workspace drive")
    if free_gb < 15:
        print("  [WARN] Less than 15 GiB free; clean space before downloading datasets.")

    print(f"Git          : {run_version_check(['git', '--version'])}")
    print(f"Ollama       : {run_version_check(['ollama', '--version'])}")

    missing_dirs = [d for d in REQUIRED_DIRS if not (project_root / d).is_dir()]
    if missing_dirs:
        print(f"[FAIL] Missing directories: {missing_dirs}")
        return 1

    print(f"Directories  : All {len(REQUIRED_DIRS)} required directories present.")
    print("Status       : Day 1 structure check PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
