#!/usr/bin/env python3
"""Run both exact independent finite diagnostics shipped with this manuscript."""
from pathlib import Path
import runpy
base = Path(__file__).resolve().parent
for name in ("verify_averaging.py", "verify_counterexample.py"):
    runpy.run_path(str(base / name), run_name="__main__")
