#!/usr/bin/env python3
"""
Compila KardoCSS en memoria y muestra los tamaños (sin tocar dist/).

v1.7.0: antes escribía en dist/. Para compilar usa `python build.py`;
para probar, `python -m pytest -q`.
"""
import gzip
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from kardocss import KardoCSSCompiler, __version__


def main() -> int:
    compiler = KardoCSSCompiler()
    for name, minify in (("kardocss.css", False), ("kardocss.min.css", True)):
        css = compiler.compile(minify=minify)
        gz = len(gzip.compress(css.encode("utf-8"), 9))
        print(f"{name}: {len(css) / 1024:.1f} KB · {gz / 1024:.1f} KB gzip")
    print(f"KardoCSS {__version__}: compilación correcta")
    return 0


if __name__ == "__main__":
    sys.exit(main())
