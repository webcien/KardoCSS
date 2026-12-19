#!/usr/bin/env python3
"""
KardoCSS — versión en un solo lugar (v1.7.0).

La única fuente de la versión es `__version__` en kardocss/__init__.py.
Este script la copia a package.json, composer.json y src/KardoCSS.php.
(setup.py y la cabecera de dist/ ya la leen directamente.)

Uso:
  python tools/sync_version.py          # escribe la versión en los archivos
  python tools/sync_version.py --check  # solo comprueba; sale con 1 si algo no coincide (CI)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_version() -> str:
    text = (ROOT / "kardocss" / "__init__.py").read_text(encoding="utf-8")
    return re.search(r'^__version__\s*=\s*"([^"]+)"', text, re.M).group(1)


def _rw(path: Path, transform) -> bool:
    raw = path.read_bytes().decode("utf-8")
    new = transform(raw)
    if new != raw:
        path.write_bytes(new.encode("utf-8"))
        return True
    return False


def targets(version: str):
    major_minor = ".".join(version.split(".")[:2])
    return {
        "package.json": lambda s: re.sub(r'("version"\s*:\s*")[^"]+(")', rf'\g<1>{version}\2', s, count=1),
        "composer.json": lambda s: re.sub(
            r'("dev-main"\s*:\s*")[^"]+(")', rf'\g<1>{major_minor}.x-dev\2',
            re.sub(r'("version"\s*:\s*")[^"]+(")', rf'\g<1>{version}\2', s, count=1), count=1),
        "src/KardoCSS.php": lambda s: re.sub(
            r"(const VERSION = ')[^']+(')", rf"\g<1>{version}\2",
            re.sub(r"(@version )\S+", rf"\g<1>{version}", s, count=1), count=1),
    }


def main() -> int:
    check = "--check" in sys.argv
    version = read_version()
    stale = []
    for rel, transform in targets(version).items():
        path = ROOT / rel
        raw = path.read_bytes().decode("utf-8")
        if transform(raw) != raw:
            stale.append(rel)
            if not check:
                _rw(path, transform)
    if check:
        if stale:
            print(f"❌ Versión {version} no coincide en: {', '.join(stale)}. Ejecuta: python tools/sync_version.py")
            return 1
        print(f"✅ Versión {version} coherente en todos los archivos")
        return 0
    print(f"✅ Versión {version}" + (f" escrita en: {', '.join(stale)}" if stale else " ya estaba al día"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
