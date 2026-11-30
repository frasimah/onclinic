#!/usr/bin/env python3
"""Собирает все страницы: Главную, услугу и каждую страницу из tools/pages (у модуля есть build() → (имя файла, html))."""
import importlib.util
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

for script in ("build.py", "build_service.py"):
    subprocess.run([sys.executable, str(TOOLS / script)], check=True)

for f in sorted((TOOLS / "pages").glob("*.py")):
    if f.name.startswith("_"):
        continue
    spec = importlib.util.spec_from_file_location(f.stem, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    name, html = mod.build()
    (ROOT / name).write_text(html, encoding="utf-8")
    print(name, len(html) // 1024, "KB")
