"""
Utilidades mobile-first (v1.7.0)

Viewport dinámico, zonas seguras, áreas táctiles, gestos y arrastre.
Incluye ideas de la antigua rama `master` (FAB, sin menú contextual en iOS,
carrusel horizontal con snap), reescritas con prefijo y variables.
"""

from typing import List
from kardocss.core.config import KardoCSSConfig


def generate_mobile_utilities(config: KardoCSSConfig, prefix: str) -> List[str]:
    p = prefix
    u: List[str] = ["/* Mobile: viewport, zonas seguras, tacto y arrastre (v1.7.0) */"]

    # Alto del viewport con las barras del navegador (dvh: dinámico, svh: pequeño).
    # La primera declaración es el respaldo para navegadores sin dvh/svh.
    for unit in ("dvh", "svh"):
        u.append(f".{p}h-{unit} {{ height: 100vh; height: 100{unit}; }}")
        u.append(f".{p}min-h-{unit} {{ min-height: 100vh; min-height: 100{unit}; }}")

    # Zonas seguras (muesca, isla, barra de inicio). Requiere viewport-fit=cover.
    for side in ("top", "bottom", "left", "right"):
        u.append(f".{p}p{side[0]}-safe {{ padding-{side}: env(safe-area-inset-{side}, 0px); }}")
    u.append(f".{p}px-safe {{ padding-left: env(safe-area-inset-left, 0px); padding-right: env(safe-area-inset-right, 0px); }}")

    # Áreas táctiles (WCAG 2.5.5 / 2.5.8)
    for name, size in (("touch-target-sm", "2.25rem"), ("touch-target", "var(--k-touch-target, 2.75rem)"), ("touch-target-lg", "3rem")):
        u.append(f".{p}{name} {{ min-height: {size}; min-width: {size}; }}")

    # Desplazamiento
    for v in (0, 4, 8, 16, 20, 24):
        u.append(f".{p}scroll-mt-{v} {{ scroll-margin-top: {v * 0.25:g}rem; }}")
    u.append(f".{p}scroll-smooth {{ scroll-behavior: smooth; }}")
    for name, value in (("auto", "auto"), ("contain", "contain"), ("none", "none")):
        u.append(f".{p}overscroll-{name} {{ overscroll-behavior: {value}; }}")
    u.append(f".{p}overscroll-y-contain {{ overscroll-behavior-y: contain; }}")

    # Gestos
    for name, value in (("auto", "auto"), ("none", "none"), ("pan-x", "pan-x"), ("pan-y", "pan-y"), ("manipulation", "manipulation")):
        u.append(f".{p}touch-{name} {{ touch-action: {value}; }}")
    u.append(f".{p}no-callout {{ -webkit-touch-callout: none; }}")
    u.append(f".{p}cursor-grab {{ cursor: grab; }}")
    u.append(f".{p}cursor-grabbing {{ cursor: grabbing; }}")

    # Carrusel horizontal con snap
    u.append(f".{p}scroll-x {{ display: flex; overflow-x: auto; scroll-snap-type: x mandatory; overscroll-behavior-x: contain; -webkit-overflow-scrolling: touch; }}")
    u.append(f".{p}snap-x {{ scroll-snap-type: x mandatory; }}")
    u.append(f".{p}snap-y {{ scroll-snap-type: y mandatory; }}")
    u.append(f".{p}snap-start {{ scroll-snap-align: start; }}")
    u.append(f".{p}snap-center {{ scroll-snap-align: center; }}")

    # Arrastrar y soltar
    u.append(f".{p}drag-handle {{ cursor: grab; touch-action: none; -webkit-user-select: none; user-select: none; }}")
    u.append(f".{p}drag-handle:active {{ cursor: grabbing; }}")
    u.append(f".{p}dragging {{ opacity: 0.7; box-shadow: var(--k-shadow-lg); }}")
    u.append(f".{p}drop-target {{ outline: 2px dashed var(--k-primary); outline-offset: 2px; }}")
    u.append(f".{p}drop-indicator {{ height: 4px; background-color: var(--k-primary); border-radius: var(--k-radius-full); }}")

    # Botón flotante (FAB), respetando la zona segura inferior
    u.append(f".{p}fab {{ position: fixed; right: max(1rem, env(safe-area-inset-right, 0px)); bottom: max(1rem, env(safe-area-inset-bottom, 0px)); z-index: 40; display: inline-flex; align-items: center; justify-content: center; min-width: 3.5rem; min-height: 3.5rem; padding: 0 1rem; border: none; border-radius: var(--k-radius-full); background-color: var(--k-primary); color: var(--k-text-inverse); box-shadow: var(--k-shadow-lg); cursor: pointer; }}")
    u.append(f".{p}fab:hover {{ background-color: var(--k-primary-hover); }}")
    u.append(f".{p}fab:focus-visible {{ outline: 2px solid var(--k-focus); outline-offset: 2px; }}")

    u.append("")
    return u
