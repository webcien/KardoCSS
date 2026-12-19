"""
Compilador de KardoCSS

Genera CSS a partir de la configuración y las utilidades definidas.
Optimizado para rendimiento y tamaño de archivo.
"""

import re
from typing import List, Dict, Any
import kardocss
from kardocss.core.config import KardoCSSConfig
from kardocss.utilities.tokens import generate_tokens
from kardocss.utilities.spacing import generate_spacing_utilities
from kardocss.utilities.colors import generate_color_utilities
from kardocss.utilities.typography import generate_typography_utilities
from kardocss.utilities.layout import generate_layout_utilities
from kardocss.utilities.borders import generate_border_utilities
from kardocss.utilities.sizing import generate_sizing_utilities
from kardocss.utilities.accessibility import generate_accessibility_utilities
from kardocss.utilities.mobile import generate_mobile_utilities
from kardocss.utilities.forms_module import generate_forms_module
from kardocss.utilities.forms import generate_form_utilities
from kardocss.utilities.badges import generate_badge_utilities
from kardocss.utilities.gradients import generate_gradient_utilities
from kardocss.utilities.effects import generate_effect_utilities
from kardocss.utilities.components import generate_components
from kardocss.utilities.nav import generate_nav_utilities
from kardocss.utilities.menu import generate_menu_utilities
from kardocss.utilities.data import generate_data_list_utilities
from kardocss.utilities.dark_mode import generate as generate_dark_mode
from kardocss.utilities.container_queries import generate as generate_container_queries
from kardocss.utilities.tv_breakpoints import generate as generate_tv_breakpoints
from kardocss.compiler.responsive import ResponsiveGenerator


class KardoCSSCompiler:
    """
    Compilador principal de KardoCSS.
    
    Genera CSS completo a partir de la configuración y las utilidades.
    Soporta minificación, purging y optimización.
    """
    
    def __init__(self, config: KardoCSSConfig = None):
        """
        Inicializa el compilador.
        
        Args:
            config: Configuración de KardoCSS (usa default si no se proporciona)
        """
        self.config = config or KardoCSSConfig()
        self.utilities: List[str] = []
        self.base_styles: List[str] = []
    
    def compile(self, minify: bool = False, purge: List[str] = None, only: List[str] = None) -> str:
        """
        Compila el CSS completo.
        
        Args:
            minify: Si debe minificar el CSS
            purge: Lista de archivos HTML/templates para purging (opcional)
            only: Lista de clases a emitir (v1.7.0, opcional): solo esas clases
                y sus variantes, más la base, las variables y @keyframes
        
        Returns:
            CSS compilado como string
        """
        # Generar estilos base
        self._generate_base_styles()
        
        # Generar utilidades
        self._generate_utilities()
        
        # Combinar todo
        css = self._combine_styles()
        
        # Purge si se especificó
        if purge:
            css = self._purge_unused(css, purge)

        # v1.7.0: compilación por lista de clases
        if only:
            css = self._keep_only(css, only)

        # v1.7.0: incrustar en un contenedor y capa de cascada
        scope = self.config.get("scope")
        if scope:
            from kardocss.compiler.transform import apply_scope
            themes = list(self.config.get("darkMode.selectors", [])) + list(self.config.get("darkMode.lightSelectors", []))
            css = apply_scope(css, scope, themes)
        layer = self.config.get("layer")
        if layer:
            from kardocss.compiler.transform import wrap_layer
            css = wrap_layer(css, layer)
        
        # Minificar si se especificó
        if minify:
            css = self._minify(css)
        
        return css
    
    def _generate_base_styles(self) -> None:
        """Genera estilos base (reset, normalize, etc.)."""
        if not self.config.get("base", True):
            # v1.7.0: base: False omite el reinicio de *, html, body, img y controles
            self.base_styles = [
                "/* KardoCSS - Framework CSS Mobile-First */",
                f"/* Version: {kardocss.__version__} */",
                "",
            ]
            return
        self.base_styles = [
            "/* KardoCSS - Framework CSS Mobile-First */",
            f"/* Version: {kardocss.__version__} */",
            "",
            "/* Base Styles */",
            "*, *::before, *::after {",
            "  box-sizing: border-box;",
            "  margin: 0;",
            "  padding: 0;",
            "}",
            "",
            "html {",
            "  font-size: 16px;",
            "  -webkit-text-size-adjust: 100%;",
            "}",
            "",
            "body {",
            f"  font-family: var(--k-font-sans, {self.config.get('typography.families.sans')});",
            "  font-size: var(--k-font-size-base, 1rem);",
            "  line-height: var(--k-line-height, 1.5);",
            "  color: var(--k-text, #111827);",
            "  background-color: var(--k-bg, #ffffff);",
            "}",
            "",
            "img, picture, video, canvas, svg {",
            "  display: block;",
            "  max-width: 100%;",
            "}",
            "",
            "input, button, textarea, select {",
            "  font: inherit;",
            "}",
            "",
        ]
    
    def _generate_utilities(self) -> None:
        """Genera todas las utilidades CSS."""
        prefix = self.config.get("prefix", "k-")
        
        # Generar utilidades de cada categoría
        utilities = []

        # Design tokens (neutral cores)
        utilities.extend(generate_tokens(self.config))

        # Spacing (margin, padding)
        utilities.extend(generate_spacing_utilities(self.config, prefix))
        
        # Colors (background, text, border)
        utilities.extend(generate_color_utilities(self.config, prefix))
        
        # Typography (font-size, weight, family)
        utilities.extend(generate_typography_utilities(self.config, prefix))
        
        # Layout (display, flex, grid)
        utilities.extend(generate_layout_utilities(self.config, prefix))
        
        # Borders (radius, width, style)
        utilities.extend(generate_border_utilities(self.config, prefix))
        
        # Sizing (width, height)
        utilities.extend(generate_sizing_utilities(self.config, prefix))

        # Accessibility (sr-only, focusable)
        utilities.extend(generate_accessibility_utilities(self.config, prefix))

        # Mobile (v1.7.0): dvh, zonas seguras, áreas táctiles, gestos y arrastre
        utilities.extend(generate_mobile_utilities(self.config, prefix))
        
        # Forms (inputs, buttons, etc.)
        utilities.append(generate_form_utilities())

        # Módulo de formularios (v1.7.0, opcional): también en dist/kardocss.forms.css
        if self.config.get("modules.forms", False):
            utilities.extend(generate_forms_module(self.config, prefix))
        
        # Badges
        utilities.append(generate_badge_utilities(self.config))
        
        # Gradients
        utilities.append(generate_gradient_utilities(self.config))
        
        # Effects (shadows, opacity, transitions, animations)
        utilities.extend(generate_effect_utilities(self.config, prefix))
        
        # Components (cards, navbar, sidebar, tables, alerts, modals, etc.)
        # v1.7.0: alias k-* de los componentes heredados; legacy: False los omite
        from kardocss.compiler.transform import alias_and_legacy
        utilities.append(alias_and_legacy(generate_components(), prefix,
                                          legacy=self.config.get("legacy", True)))
        
        # Nav / Sticky / Glassmorphism utilities
        utilities.extend(generate_nav_utilities(self.config, prefix))
        
        # Mobile off-canvas menu utilities (hamburger, drawer, overlay)
        utilities.extend(generate_menu_utilities(self.config, prefix))
        
        # Data list (responsive card list)
        utilities.extend(generate_data_list_utilities(self.config, prefix))
        
        # Dark Mode
        utilities.append(generate_dark_mode(self.config))
        
        # Container Queries (opcional)
        if self.config.get("modules.container_queries", True):
            utilities.append(generate_container_queries())

        # TV Breakpoints (opcional; por defecto desactivado)
        utilities.append(generate_tv_breakpoints(self.config))
        
        self.utilities = utilities
    
    def _combine_styles(self) -> str:
        """Combina estilos base y utilidades."""
        all_styles = []
        
        # Agregar base styles
        all_styles.extend(self.base_styles)
        
        # Agregar separador
        all_styles.append("")
        all_styles.append("/* Utilities */")
        all_styles.append("")
        
        # Agregar utilidades
        all_styles.extend(self.utilities)
        
        # Generar responsive variants
        all_styles.append("")
        all_styles.append("/* Responsive Variants */")
        all_styles.append("")
        all_styles.extend(self._generate_responsive_variants())
        
        return "\n".join(all_styles)
    
    def _generate_responsive_variants(self) -> List[str]:
        """Genera variantes responsive de las utilidades."""
        prefix = self.config.get("prefix", "k-")
        
        # Crear generador responsive
        generator = ResponsiveGenerator(self.config, prefix)
        
        # Generar variantes responsive de todas las utilidades
        variants = generator.generate_responsive_variants(self.utilities)
        
        # Agregar variantes específicas del container
        variants.extend(self._generate_container_responsive())
        
        return variants
    
    def _generate_container_responsive(self) -> List[str]:
        """Genera media queries específicas para el container."""
        variants = []
        prefix = self.config.get("prefix", "k-")
        breakpoints = self.config.get("breakpoints", {})
        container_config = self.config.get("container", {})
        max_widths = container_config.get("maxWidth", {})
        
        for bp_name, bp_value in breakpoints.items():
            if bp_name in max_widths:
                max_width = max_widths[bp_name]
                variants.append(f"@media (min-width: {bp_value}) {{")
                variants.append(f"  .{prefix}container {{ max-width: {max_width}; }}")
                variants.append("}")
        
        return variants
    
    def _purge_unused(self, css: str, files: List[str]) -> str:
        """
        Elimina clases CSS no utilizadas.
        
        Args:
            css: CSS completo
            files: Lista de archivos para escanear (glob patterns)
        
        Returns:
            CSS purgado
        """
        from kardocss.compiler.purge import CSSPurger
        
        purger = CSSPurger(css, self.config.get("prefix", "k-"))
        purger.scan_files(files)
        
        # Safelist: clases que siempre deben mantenerse (más las de config "safelist")
        safelist = list(self.config.get("safelist", [])) + [
            'k-container',
            'k-btn',
            'k-input',
            'k-select',
            'k-textarea',
            'k-checkbox',
            'k-radio',
            'k-form-label',
            'k-badge',
        ]
        purger.add_safelist(safelist)
        
        return purger.purge(keep_base_styles=True)
    
    def compile_module(self, name: str, minify: bool = False) -> str:
        """
        Compila solo un módulo opcional (v1.7.0), para cargarlo junto al núcleo:
        <link href="kardocss.css"> + <link href="kardocss.forms.css">.
        """
        prefix = self.config.get("prefix", "k-")
        generators = {"forms": generate_forms_module}
        if name not in generators:
            raise ValueError(f"Módulo desconocido: {name}")
        css = "\n".join([
            f"/* KardoCSS {kardocss.__version__} — módulo {name} (requiere kardocss.css) */",
            *generators[name](self.config, prefix),
        ])
        scope = self.config.get("scope")
        if scope:
            from kardocss.compiler.transform import apply_scope
            css = apply_scope(css, scope, [])
        layer = self.config.get("layer")
        if layer:
            from kardocss.compiler.transform import wrap_layer
            css = wrap_layer(css, layer)
        return self._minify(css) if minify else css

    def _keep_only(self, css: str, classes: List[str]) -> str:
        """Conserva solo las clases listadas (y sus variantes k-md:…, dark:…)."""
        from kardocss.compiler.purge import CSSPurger

        purger = CSSPurger(css, self.config.get("prefix", "k-"))
        wanted = set(c.strip().lstrip(".") for c in classes if c.strip())
        prefix = self.config.get("prefix", "k-")
        for name in purger.all_classes:
            base = name
            if name.startswith("dark:"):
                base = name[len("dark:"):]
            m = re.match(rf"^{re.escape(prefix)}[\w-]+:(.+)$", base)
            if m:
                base = prefix + m.group(1)
            if name in wanted or base in wanted:
                purger.used_classes.add(name)
        return purger.purge()

    def _minify(self, css: str) -> str:
        """
        Minifica el CSS.
        
        Args:
            css: CSS a minificar
        
        Returns:
            CSS minificado
        """
        # Eliminar comentarios
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.DOTALL)
        
        # Eliminar espacios en blanco innecesarios
        css = re.sub(r'\s+', ' ', css)
        css = re.sub(r'\s*{\s*', '{', css)
        css = re.sub(r'\s*}\s*', '}', css)
        css = re.sub(r'\s*:\s*', ':', css)
        css = re.sub(r'\s*;\s*', ';', css)
        css = re.sub(r';\s*}', '}', css)
        
        return css.strip()
    
    def compile_to_file(self, output_path: str, minify: bool = False, purge: List[str] = None,
                        only: List[str] = None) -> None:
        """
        Compila y guarda el CSS en un archivo.
        
        Args:
            output_path: Path del archivo de salida
            minify: Si debe minificar el CSS
            purge: Patrones glob de archivos a escanear para purgar (opcional)
        """
        css = self.compile(minify=minify, purge=purge, only=only)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(css)
        
        print(f"✅ CSS compilado: {output_path}")
        print(f"📦 Tamaño: {len(css)} bytes")

