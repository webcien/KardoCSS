"""
Pruebas de KardoCSS (v1.7.0).

Compilan en memoria —nunca escriben en dist/— y comprueban que el CSS
tiene las clases clave, no repite reglas, respeta el presupuesto en gzip
y que la versión es la misma en todo el proyecto.

Uso: python -m pytest -q
"""
import gzip
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import kardocss  # noqa: E402
from kardocss import KardoCSSCompiler, KardoCSSConfig  # noqa: E402

# Presupuesto en gzip -9 (bytes). Debe coincidir con .github/workflows/size-check.yml
BUDGET = {"kardocss.css": 30 * 1024, "kardocss.min.css": 26 * 1024}


@pytest.fixture(scope="module")
def css():
    return KardoCSSCompiler().compile()


@pytest.fixture(scope="module")
def css_min():
    return KardoCSSCompiler().compile(minify=True)


def _rules(text):
    """(contexto, selector) de cada regla, con los @media/@container como contexto."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out, stack, buf, i = [], [], "", 0
    while i < len(text):
        ch = text[i]
        if ch == "{":
            head = " ".join(buf.split())
            buf = ""
            if head.startswith("@") and not head.startswith(("@font-face", "@page")):
                stack.append(head)
            else:
                end = text.index("}", i)
                out.append((" > ".join(stack), head))
                i = end
        elif ch == "}":
            if stack:
                stack.pop()
            buf = ""
        else:
            buf += ch
        i += 1
    return out


def test_header_lleva_la_version(css):
    assert f"/* Version: {kardocss.__version__} */" in css.splitlines()[1]


@pytest.mark.parametrize("cls", [
    r".k-container", r".k-flex", r".k-btn", r".k-input", r".k-card",
    r".k-md\:flex", r".k-md\:w-full", r".k-sr-only", r".k-btn-radius-full",
])
def test_clases_clave(css, cls):
    assert re.search(re.escape(cls) + r"[\s{,:.]", css), cls


def test_llaves_equilibradas(css, css_min):
    for text in (css, css_min):
        assert text.count("{") == text.count("}")


def test_sin_reglas_duplicadas(css):
    # Dos :root (tokens y variables del modo oscuro) son intencionales.
    dups = {k: n for k, n in Counter(_rules(css)).items() if n > 1 and k[1] != ":root"}
    assert not dups, dups


@pytest.mark.parametrize("name", list(BUDGET))
def test_presupuesto_gzip(css, css_min, name):
    text = css if name == "kardocss.css" else css_min
    size = len(gzip.compress(text.encode("utf-8"), 9))
    assert size <= BUDGET[name], f"{name}: {size} bytes gzip > {BUDGET[name]}"


def test_version_coherente():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "sync_version.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_purga(tmp_path):
    (tmp_path / "a.html").write_text('<div class="k-flex k-md:grid-cols-2">x</div>', encoding="utf-8")
    purged = KardoCSSCompiler(KardoCSSConfig()).compile(purge=[str(tmp_path / "*.html")])
    full = KardoCSSCompiler().compile()
    assert ".k-flex" in purged and r".k-md\:grid-cols-2" in purged
    assert len(purged) < len(full)


def test_cli_purge_y_safelist(tmp_path):
    (tmp_path / "a.html").write_text('<p class="k-flex">x</p>', encoding="utf-8")
    out = tmp_path / "out.css"
    r = subprocess.run(
        [sys.executable, "-m", "kardocss.cli.build", "-o", str(out),
         "--purge", str(tmp_path / "*.html"), "--safelist", "k-shadow-*"],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
        env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"},
    )
    assert r.returncode == 0, r.stderr
    text = out.read_text(encoding="utf-8")
    assert ".k-shadow-md" in text


@pytest.mark.parametrize("cls", [
    r".k-md\:p-8", r".k-md\:mt-4", r".k-lg\:text-xl", r".k-sm\:text-center",
    r".k-md\:font-bold", r".k-2xl\:px-4",
])
def test_variantes_de_reglas_multilinea(css, cls):
    """v1.7.0: espaciado y texto (reglas de varias líneas) tienen variantes."""
    assert cls + " {" in css


def test_xxl_uhd_solo_con_modulo_tv(css):
    assert r".k-xxl\:flex" not in css and r".k-uhd\:flex" not in css
    config = KardoCSSConfig()
    config.set("modules.tv_breakpoints", True)
    tv = KardoCSSCompiler(config).compile()
    assert r".k-xxl\:flex" in tv and r".k-uhd\:flex" in tv


def test_escala_reducida_de_espaciado(css):
    assert r".k-md\:p-4 {" in css and r".k-md\:mx-auto {" in css
    assert r".k-md\:p-3 {" not in css and r".k-md\:mt-32 {" not in css


@pytest.mark.parametrize("cls", [
    ".k-h-dvh", ".k-pb-safe", ".k-touch-target", ".k-scroll-mt-16", ".k-touch-manipulation",
    ".k-drag-handle", ".k-drop-indicator", ".k-fab", ".k-scroll-x", ".k-no-callout",
])
def test_utilidades_mobile(css, cls):
    assert cls + " {" in css


@pytest.mark.parametrize("rule", [
    ".k-order-first {", r".k-md\:order-last {", ".k-space-y-4 > * + * {", r".k-md\:space-x-2 > * + * {",
    ".k-leading-tight {", r".k-lg\:leading-relaxed {", r".k-md\:static {", r".k-sm\:sticky {",
])
def test_orden_espacio_interlineado_posicion(css, rule):
    assert rule in css


def _compile(**opts):
    config = KardoCSSConfig()
    for key, value in opts.items():
        config.set(key, value)
    return config


def test_purga_exacta_y_dentro_de_media(tmp_path):
    (tmp_path / "a.html").write_text('<div class="k-p-4 k-md:p-4 k-w-1/2">x</div>', encoding="utf-8")
    css = KardoCSSCompiler().compile(purge=[str(tmp_path / "*.html")])
    assert ".k-p-4 {" in css and r".k-md\:p-4 {" in css and r".k-w-1\/2 {" in css
    # coincidencia exacta: k-p-4 no conserva k-px-4 ni k-p-40
    assert ".k-px-4 {" not in css and r".k-md\:p-8 {" not in css
    assert ".btn {" not in css and ".k-modal {" not in css


def test_only(tmp_path):
    css = KardoCSSCompiler()._keep_only(KardoCSSCompiler().compile(), ["k-flex", "k-p-4"])
    assert ".k-flex {" in css and r".k-md\:flex {" in css and ".k-p-4 {" in css
    assert ".k-grid {" not in css and "--k-primary" in css


def test_alias_con_prefijo(css):
    for cls in ("tabs", "tab", "progress-bar", "modal", "modal-header", "dropdown-menu",
                "pagination", "spinner", "navbar", "sidebar"):
        assert re.search(rf"\.k-{cls}[ ,.:{{]", css), cls


def test_legacy_false():
    css = KardoCSSCompiler(_compile(legacy=False)).compile()
    assert not re.search(r"(^|[\s,])\.(btn|card|modal|tabs)[\s,.:{]", css, re.M)
    assert ".k-modal" in css and ".k-btn" in css


def test_base_false():
    css = KardoCSSCompiler(_compile(base=False)).compile()
    assert "box-sizing: border-box" not in css.split("/* Utilities */")[0]


def test_scope_y_layer():
    css = KardoCSSCompiler(_compile(scope=".kf-root", layer="kardo")).compile()
    assert css.startswith("@layer kardo {")
    assert ".kf-root .k-flex {" in css
    assert ".kf-root {" in css                      # :root y body pasan al contenedor
    assert ".dark .kf-root .dark\\:k-bg-primary" in css
    assert "\nbody {" not in css and "\n:root {" not in css


def test_modulo_forms_aparte(css):
    assert ".k-option-card {" not in css            # no va en el núcleo
    forms = KardoCSSCompiler().compile_module("forms")
    for cls in ("option-card", "range", "rating", "stepper", "step-done", "toast", "sheet",
                "dialog", "skeleton", "input-date", "checklist", "check-input", "check-label"):
        assert f".k-{cls}" in forms, cls
    full = KardoCSSCompiler(_compile(**{"modules.forms": True})).compile()
    assert ".k-option-card {" in full
    assert len(gzip.compress(forms.encode(), 9)) <= 4 * 1024


@pytest.mark.parametrize("cls", [".k-btn-icon {", ".k-note {", ".k-panel-title {"])
def test_clases_de_kardo_nav_en_el_nucleo(css, cls):
    assert cls in css
