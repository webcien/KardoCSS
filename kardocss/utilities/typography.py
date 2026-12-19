"""
Generador de Utilidades de Tipografía
"""

from typing import List
from kardocss.core.config import KardoCSSConfig


def generate_typography_utilities(config: KardoCSSConfig, prefix: str) -> List[str]:
    """Genera utilidades de tipografía."""
    utilities = []
    
    utilities.append("/* Typography Utilities */")
    
    # Font sizes
    sizes = config.get("typography.sizes", {})
    for size_name, size_value in sizes.items():
        utilities.append(f".{prefix}text-{size_name} {{")
        utilities.append(f"  font-size: {size_value};")
        utilities.append("}")
    
    # Font weights
    weights = config.get("typography.weights", {})
    for weight_name, weight_value in weights.items():
        utilities.append(f".{prefix}font-{weight_name} {{")
        utilities.append(f"  font-weight: {weight_value};")
        utilities.append("}")
    
    # Text alignment
    for align in ["left", "center", "right", "justify"]:
        utilities.append(f".{prefix}text-{align} {{")
        utilities.append(f"  text-align: {align};")
        utilities.append("}")

    # v1.7.0: interlineado
    for name, value in (("none", "1"), ("tight", "1.25"), ("snug", "1.375"),
                        ("normal", "1.5"), ("relaxed", "1.625"), ("loose", "2")):
        utilities.append(f".{prefix}leading-{name} {{ line-height: {value}; }}")

    # v1.3.0: desbordamiento, saltos, decoración y listas
    utilities.append(f".{prefix}truncate {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}")
    utilities.append(f".{prefix}whitespace-nowrap {{ white-space: nowrap; }}")
    utilities.append(f".{prefix}whitespace-normal {{ white-space: normal; }}")
    utilities.append(f".{prefix}break-words {{ overflow-wrap: anywhere; }}")
    utilities.append(f".{prefix}underline {{ text-decoration-line: underline; }}")
    utilities.append(f".{prefix}no-underline {{ text-decoration-line: none; }}")
    utilities.append(f".{prefix}list-none {{ list-style: none; padding-left: 0; }}")
    
    utilities.append("")
    return utilities

