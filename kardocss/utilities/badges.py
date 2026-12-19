"""
Generador de utilidades de Badges para KardoCSS
"""

def generate_badge_utilities(config):
    """Genera utilidades para badges y etiquetas"""
    css = []
    
    css.append("/* Badges y Etiquetas */")
    
    # Badge base
    css.append("""
.k-badge {
    display: inline-flex;
    align-items: center;
    padding: 0.25rem 0.75rem;
    border-radius: 9999px;
    font-size: 0.75rem;
    font-weight: 600;
    line-height: 1;
}
""")
    
    # Badge con colores (v1.7.0: variables del tema y texto con contraste ≥ 4.5:1)
    badge_colors = {
        "primary": ("var(--k-primary)", "var(--k-text-inverse)"),
        "secondary": ("var(--k-secondary)", "#ffffff"),
        "success": ("var(--k-success)", "var(--k-success-text)"),
        "warning": ("var(--k-warning)", "var(--k-warning-text)"),
        "danger": ("var(--k-danger)", "var(--k-text-inverse)"),
    }
    for color_name, (bg, fg) in badge_colors.items():
        css.append(f"""
.k-badge-{color_name} {{
    background-color: {bg};
    color: {fg};
}}
""")
    
    # Badge con colores de fondo claros
    css.append("""
.k-badge-light {
    background-color: #f3f4f6;
    color: #374151;
}

.k-badge-dark {
    background-color: #1f2937;
    color: white;
}
""")
    
    return '\n'.join(css)

