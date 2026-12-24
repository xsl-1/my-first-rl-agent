"""Day 1 environment verification script for embodied AI / RL workspace."""

import platform
import sys
from pathlib import Path


def check_package(name: str) -> str:
    try:
        mod = __import__(name)
        return getattr(mod, "__version__", "installed")
    except ImportError:
        return "not installed yet"


def main() -> None:
    print("=== Local Environment Check ===")
    print(f"OS         : {platform.system()} {platform.release()}")
    print(f"Python     : {sys.version.split()[0]}")
    print(f"Executable : {sys.executable}")
    print(f"Working Dir: {Path.cwd()}")
    print("--- Packages ---")
    for pkg in ("numpy", "matplotlib", "torch", "gymnasium"):
        print(f"{pkg:<11}: {check_package(pkg)}")


if __name__ == "__main__":
    main()
