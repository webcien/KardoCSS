"""
Transformaciones del CSS compilado (v1.7.0)

- Alias con prefijo de los componentes heredados (.modal -> .k-modal…).
- legacy: False  -> omite las clases sin prefijo.
- scope          -> antepone un selector a todas las reglas (incrustar sin
                    afectar la página anfitriona).
- layer          -> envuelve la salida en @layer.

Trabaja sobre el CSS sin minificar con un recorrido de reglas sencillo:
conoce @media, @container, @supports, @layer y @keyframes; las reglas de
@keyframes y @font-face no se tocan.
"""

import re
from typing import Callable, List, Optional

# Componentes heredados sin prefijo. Los de ALIASED reciben un alias k-*;
# btn, card, alert y table ya tienen su versión k-* propia (1.5.0).
ALIASED = [
    "tabs", "tab", "progress", "progress-bar",
    "modal", "modal-content", "modal-header", "modal-body", "modal-footer",
    "dropdown", "dropdown-menu", "dropdown-item", "pagination",
    "spinner", "spinner-sm", "spinner-lg",
    "navbar", "navbar-brand", "navbar-nav", "nav-link",
    "sidebar", "sidebar-header", "sidebar-nav",
]
LEGACY = set(ALIASED) | {
    "alert", "alert-danger", "alert-info", "alert-success", "alert-warning",
    "breadcrumb", "btn", "btn-danger", "btn-disabled", "btn-fraccionado", "btn-full",
    "btn-lg", "btn-link", "btn-outline", "btn-primary", "btn-secondary", "btn-sm",
    "btn-success", "btn-warning", "btn-white", "btn-xl", "button-group",
    "button-group--horizontal", "button-group--vertical", "card", "card-body",
    "card-footer", "card-header", "feature-card", "feature-icon", "hero-actions",
    "hero-section", "hero-subtitle", "hero-title", "stat-card", "table",
}

_CLASS = re.compile(r"\.((?:\\.|[\w-])+)")
_OPAQUE_AT = ("@keyframes", "@-webkit-keyframes", "@font-face", "@page")


def split_selectors(head: str) -> List[str]:
    """Divide una lista de selectores por comas de primer nivel."""
    out, depth, cur = [], 0, ""
    for ch in head:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def map_rules(css: str, fn: Callable[[str, List[str]], Optional[str]]) -> str:
    """
    Recorre el CSS y llama fn(selectores, contexto) para cada regla de estilo.
    fn devuelve la nueva cabecera, o None para quitar la regla. Los bloques
    at-rule que quedan vacíos se eliminan.
    """
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out: List[str] = []
    i, n = 0, len(css)
    stack: List[tuple] = []   # (cabecera, índice en out, opaco)
    buf_start = 0
    while i < n:
        ch = css[i]
        if ch == "{":
            head = css[buf_start:i].strip()
            opaque = any(s[2] for s in stack)
            if head.startswith("@"):
                stack.append((head, len(out), opaque or head.startswith(_OPAQUE_AT)))
                out.append(head + " {")
                i += 1
                buf_start = i
                continue
            end = css.find("}", i)
            body = css[i + 1:end]
            if opaque:
                out.append(f"{head} {{{body}}}")
            else:
                new_head = fn(head, [s[0] for s in stack])
                if new_head:
                    out.append(f"{new_head} {{{body}}}")
            i = end + 1
            buf_start = i
            continue
        if ch == "}":
            head, idx, _ = stack.pop()
            if len(out) - 1 == idx:   # bloque vacío
                out.pop()
            else:
                out.append("}")
            i += 1
            buf_start = i
            continue
        if ch == ";" and css[buf_start:i].strip().startswith("@"):
            stmt = css[buf_start:i + 1].strip()
            if stmt:
                out.append(stmt)
            i += 1
            buf_start = i
            continue
        i += 1
    return "\n".join(out) + "\n"


def _classes(selector: str) -> List[str]:
    return [c.replace("\\", "") for c in _CLASS.findall(selector)]


def alias_and_legacy(css: str, prefix: str = "k-", legacy: bool = True) -> str:
    """Añade alias k-* de los componentes heredados; con legacy=False quita los heredados."""
    aliased = set(ALIASED)

    def rename(sel: str) -> str:
        return _CLASS.sub(lambda m: f".{prefix}{m.group(1)}" if m.group(1) in aliased else m.group(0), sel)

    def fn(head, ctx):
        result = []
        for sel in split_selectors(head):
            classes = _classes(sel)
            has_legacy = any(c in LEGACY for c in classes)
            if legacy or not has_legacy:
                result.append(sel)
            if has_legacy and any(c in aliased for c in classes):
                alias = rename(sel)
                if not any(c in LEGACY for c in _classes(alias)) and alias not in result:
                    result.append(alias)
        return ", ".join(result) if result else None

    return map_rules(css, fn)


def apply_scope(css: str, scope: str, theme_selectors: List[str]) -> str:
    """
    Antepone `scope` a cada selector. :root, html y body pasan a ser el propio
    contenedor; los selectores de tema (.dark, [data-k-theme=…], :root:not(.light)…)
    se dejan delante del contenedor, porque suelen estar en <html>.
    """
    def scoped(sel: str) -> str:
        s = sel.strip()
        root = re.match(r"^(:root(?::not\([^)]*\))*|html|body)(?![\w-])(.*)$", s)
        if root:
            head, rest = root.groups()
            nots = head[len(":root"):] if head.startswith(":root") else ""
            if nots:   # :root:not(.light)… -> :root:not(.light) scope
                return f":root{nots} {scope}{rest}"
            return f"{scope}{rest}"
        for t in theme_selectors:
            if s == t:
                return f"{t} {scope}, {scope}{t}"
            if s.startswith(t + " "):
                return f"{t} {scope} {s[len(t) + 1:]}"
        if s.startswith(("*", "::")):
            return f"{scope} {s}"
        return f"{scope} {s}"

    def fn(head, ctx):
        return ", ".join(scoped(s) for s in split_selectors(head))

    return map_rules(css, fn)


def wrap_layer(css: str, layer: str) -> str:
    return f"@layer {layer} {{\n{css}\n}}\n"
