"""
Generador de Utilidades de Colores

Genera clases para background, text y border colors.
"""

from typing import List, Dict, Any
from kardocss.core.config import KardoCSSConfig


def generate_color_utilities(config: KardoCSSConfig, prefix: str) -> List[str]:
    """
    Genera utilidades de colores.
    
    Args:
        config: Configuración de KardoCSS
        prefix: Prefijo para las clases
    
    Returns:
        Lista de reglas CSS
    """
    utilities = []
    colors = config.get("colors", {})
    
    utilities.append("/* Color Utilities */")
    
    # Función helper para procesar colores
    def process_colors(color_dict: Dict[str, Any], parent_key: str = ""):
        """Procesa colores recursivamente para manejar escalas."""
        result = {}
        
        for key, value in color_dict.items():
            if isinstance(value, dict):
                # Es una escala de colores (ej: gray.100, gray.200)
                nested = process_colors(value, key)
                for nested_key, nested_value in nested.items():
                    result[f"{key}-{nested_key}"] = nested_value
            else:
                # Es un color simple
                result[key] = value
        
        return result
    
    # Procesar colores
    flat_colors = process_colors(colors)

    # v1.7.0: los colores semánticos usan las variables del tema (cambian con el
    # tema y con el modo oscuro). El texto de estado usa la variante *-soft-text,
    # legible sobre fondo claro (≥ 4.5:1); success/warning puros no lo son.
    token_bg = {k: f"var(--k-{k})" for k in ("primary", "success", "warning", "danger", "info")}
    token_text = {
        "primary": "var(--k-primary)",
        "success": "var(--k-success-soft-text)",
        "warning": "var(--k-warning-soft-text)",
        "danger": "var(--k-danger)",
        "info": "var(--k-info-soft-text)",
    }

    # Background colors
    utilities.append("/* Background Colors */")
    for color_name, color_value in flat_colors.items():
        utilities.append(f".{prefix}bg-{color_name} {{")
        utilities.append(f"  background-color: {token_bg.get(color_name, color_value)};")
        utilities.append("}")
    
    # Text colors
    utilities.append("")
    utilities.append("/* Text Colors */")
    for color_name, color_value in flat_colors.items():
        utilities.append(f".{prefix}text-{color_name} {{")
        utilities.append(f"  color: {token_text.get(color_name, color_value)};")
        utilities.append("}")
    
    # Border colors
    utilities.append("")
    utilities.append("/* Border Colors */")
    for color_name, color_value in flat_colors.items():
        utilities.append(f".{prefix}border-{color_name} {{")
        utilities.append(f"  border-color: {token_bg.get(color_name, color_value)};")
        utilities.append("}")

    # v1.3.0: colores semánticos ligados a tokens y transparencia
    utilities.append("")
    utilities.append("/* Semantic token colors */")
    utilities.append(f".{prefix}text-muted {{ color: var(--k-text-muted); }}")
    utilities.append(f".{prefix}bg-transparent {{ background-color: transparent; }}")
    
    utilities.append("")
    return utilities

