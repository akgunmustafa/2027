#!/usr/bin/env python3
"""Thin CLI entrypoint invoking araclar.site_build without shadowing stdlib 'site'."""
from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from araclar.site_build import main

if __name__ == "__main__":
    raise SystemExit(main())
