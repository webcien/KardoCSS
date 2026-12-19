"""
Módulo de formularios (v1.7.0) — activable con modules.forms

Componentes táctiles para formularios largos y móviles: tarjetas de opción,
rango, valoración, pasos, avisos, hoja inferior, diálogo nativo, esqueletos de
carga, fechas y listas de casillas. Usa solo variables del tema, así funciona
en modo claro y oscuro. Se publica también como dist/kardocss.forms.css.
"""

from typing import List
from kardocss.core.config import KardoCSSConfig


def generate_forms_module(config: KardoCSSConfig, prefix: str = "k-") -> List[str]:
    p = prefix
    return [f"""
/* ==========================================================================
   KardoCSS — módulo de formularios (v1.7.0)
   ========================================================================== */

/* Tarjeta de opción: radio o casilla grande para el dedo.
   <label class="{p}option-card"><input class="{p}option-card-input" type="radio">
   <span class="{p}option-card-body">…</span></label> */
.{p}option-card {{
    position: relative;
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    min-height: var(--k-touch-target, 2.75rem);
    padding: 1rem;
    border: 1px solid var(--k-input-border);
    border-radius: var(--k-radius);
    background-color: var(--k-surface);
    color: var(--k-text);
    cursor: pointer;
    transition: border-color 0.2s ease, background-color 0.2s ease, box-shadow 0.2s ease;
}}
.{p}option-card:hover {{ border-color: var(--k-primary); }}
.{p}option-card-input {{
    flex-shrink: 0;
    width: 1.25rem;
    height: 1.25rem;
    margin-top: 0.125rem;
    accent-color: var(--k-primary);
}}
.{p}option-card-body {{ flex: 1; min-width: 0; }}
.{p}option-card:has(.{p}option-card-input:checked) {{
    border-color: var(--k-primary);
    background-color: var(--k-primary-soft);
    box-shadow: inset 0 0 0 1px var(--k-primary);
}}
.{p}option-card:has(.{p}option-card-input:focus-visible) {{
    outline: 2px solid var(--k-focus);
    outline-offset: 2px;
}}
.{p}option-card:has(.{p}option-card-input:disabled) {{ opacity: 0.6; cursor: not-allowed; }}

/* Lista de casillas (antes en kardo-nav.css), con altura configurable */
.{p}checklist {{
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    max-height: var(--k-checklist-max-h, 12.5rem);
    overflow-y: auto;
    overscroll-behavior: contain;
}}
.{p}check-label {{
    display: flex;
    align-items: center;
    gap: 0.5rem;
    min-height: var(--k-touch-target, 2.75rem);
    font-weight: 400;
    cursor: pointer;
}}
.{p}check-input {{
    flex-shrink: 0;
    width: var(--k-check-size, 1.125rem);
    height: var(--k-check-size, 1.125rem);
    accent-color: var(--k-primary);
}}

/* Rango: pista y control estilizados, área táctil de 44 px */
.{p}range {{
    width: 100%;
    height: var(--k-touch-target, 2.75rem);
    background: transparent;
    accent-color: var(--k-primary);
    cursor: pointer;
    -webkit-appearance: none;
    appearance: none;
}}
.{p}range::-webkit-slider-runnable-track {{
    height: 0.375rem;
    border-radius: var(--k-radius-full);
    background-color: var(--k-surface-3);
}}
.{p}range::-moz-range-track {{
    height: 0.375rem;
    border-radius: var(--k-radius-full);
    background-color: var(--k-surface-3);
}}
.{p}range::-moz-range-progress {{
    height: 0.375rem;
    border-radius: var(--k-radius-full);
    background-color: var(--k-primary);
}}
.{p}range::-webkit-slider-thumb {{
    -webkit-appearance: none;
    width: 1.5rem;
    height: 1.5rem;
    margin-top: -0.5625rem;
    border: 2px solid var(--k-surface);
    border-radius: 50%;
    background-color: var(--k-primary);
    box-shadow: var(--k-shadow);
}}
.{p}range::-moz-range-thumb {{
    width: 1.5rem;
    height: 1.5rem;
    border: 2px solid var(--k-surface);
    border-radius: 50%;
    background-color: var(--k-primary);
    box-shadow: var(--k-shadow);
}}
.{p}range:focus-visible {{ outline: 2px solid var(--k-focus); outline-offset: 2px; }}

/* Valoración: estrellas o escala 0-10 (NPS) con radios ocultos.
   <div class="{p}rating"><label class="{p}rating-item"><input type="radio" name="n"><span>1</span></label>… */
.{p}rating {{ display: flex; flex-wrap: wrap; gap: 0.25rem; }}
.{p}rating-item {{ position: relative; }}
.{p}rating-item input {{ position: absolute; opacity: 0; width: 1px; height: 1px; }}
.{p}rating-item span {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: var(--k-touch-target, 2.75rem);
    min-height: var(--k-touch-target, 2.75rem);
    padding: 0 0.5rem;
    border: 1px solid var(--k-input-border);
    border-radius: var(--k-radius-sm);
    background-color: var(--k-surface);
    color: var(--k-text);
    font-weight: 600;
    cursor: pointer;
}}
.{p}rating-item input:checked + span {{
    border-color: var(--k-primary);
    background-color: var(--k-primary);
    color: var(--k-text-inverse);
}}
.{p}rating-item input:focus-visible + span {{ outline: 2px solid var(--k-focus); outline-offset: 2px; }}

/* Pasos de un formulario */
.{p}stepper {{
    display: flex;
    gap: 0.5rem;
    margin: 0;
    padding: 0;
    list-style: none;
    counter-reset: k-step;
}}
.{p}step {{
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 0.375rem;
    color: var(--k-text-muted);
    font-size: 0.875rem;
    counter-increment: k-step;
}}
.{p}step::before {{
    content: counter(k-step);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 2rem;
    height: 2rem;
    border: 2px solid var(--k-input-border);
    border-radius: 50%;
    background-color: var(--k-surface);
    font-weight: 600;
}}
.{p}step-active {{ color: var(--k-text); font-weight: 600; }}
.{p}step-active::before {{ border-color: var(--k-primary); color: var(--k-primary); }}
.{p}step-done::before {{
    content: "✓";
    border-color: var(--k-primary);
    background-color: var(--k-primary);
    color: var(--k-text-inverse);
}}

/* Avisos ("Guardado en este dispositivo", "Enviado") */
.{p}toast-region {{
    position: fixed;
    left: 50%;
    bottom: max(1rem, env(safe-area-inset-bottom, 0px));
    z-index: 60;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    width: min(100% - 2rem, 28rem);
    transform: translateX(-50%);
    pointer-events: none;
}}
.{p}toast {{
    padding: 0.75rem 1rem;
    border-radius: var(--k-radius);
    background-color: var(--k-inverse);
    color: #ffffff;
    box-shadow: var(--k-shadow-lg);
    pointer-events: auto;
}}

/* Hoja inferior (los k-drawer son laterales) */
.{p}sheet-backdrop {{
    position: fixed;
    inset: 0;
    z-index: 50;
    background-color: var(--k-overlay);
}}
.{p}sheet {{
    position: fixed;
    left: 0;
    right: 0;
    bottom: 0;
    z-index: 51;
    max-height: 90dvh;
    overflow-y: auto;
    overscroll-behavior: contain;
    padding: 0.5rem 1rem max(1rem, env(safe-area-inset-bottom, 0px));
    border-radius: var(--k-radius-lg) var(--k-radius-lg) 0 0;
    background-color: var(--k-surface);
    color: var(--k-text);
    box-shadow: var(--k-shadow-lg);
}}
.{p}sheet-handle {{
    width: 2.5rem;
    height: 0.3125rem;
    margin: 0.25rem auto 0.75rem;
    border-radius: var(--k-radius-full);
    background-color: var(--k-input-border);
}}

/* Diálogo nativo <dialog class="{p}dialog"> */
.{p}dialog {{
    width: min(100% - 2rem, 32rem);
    max-height: calc(100dvh - 2rem);
    padding: 1.5rem;
    border: none;
    border-radius: var(--k-radius-lg);
    background-color: var(--k-surface);
    color: var(--k-text);
    box-shadow: var(--k-shadow-lg);
}}
.{p}dialog::backdrop {{ background-color: var(--k-overlay); }}

/* Esqueletos de carga */
.{p}skeleton {{
    border-radius: var(--k-radius-sm);
    background-color: var(--k-surface-3);
    animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}}
.{p}skeleton-text {{ height: 0.875rem; margin-bottom: 0.5rem; border-radius: var(--k-radius-sm); }}

/* Fecha y hora: alto uniforme en iOS y Android */
.{p}input-date {{
    min-height: calc(1.5em + 1.5rem + 2px);
    -webkit-appearance: none;
    appearance: none;
}}
.{p}input-date::-webkit-date-and-time-value {{ text-align: left; }}
.{p}input-date::-webkit-calendar-picker-indicator {{ cursor: pointer; }}
"""]
