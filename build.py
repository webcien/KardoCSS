#!/usr/bin/env python3
"""
KardoCSS Build Script
Compila el CSS desde Python a archivos .css listos para usar
"""

from kardocss.compiler.compiler import KardoCSSCompiler
from examples.backend_theme.theme import generate_admin_theme
import os
import sys

def build_css():
    """Compilar CSS y guardar en dist/"""
    print("🔨 Compilando KardoCSS...")

    # v1.7.0: la versión de kardocss/__init__.py se copia a package.json,
    # composer.json y src/KardoCSS.php antes de compilar.
    import subprocess
    subprocess.run([sys.executable, os.path.join('tools', 'sync_version.py')], check=True)
    
    # Crear directorio dist
    os.makedirs('dist', exist_ok=True)
    
    # Inicializar compilador
    compiler = KardoCSSCompiler()
    
    # Compilar CSS completo
    print("  📝 Generando kardocss.css...")
    css = compiler.compile()
    with open('dist/kardocss.css', 'w', encoding='utf-8', newline='\n') as f:
        f.write(css)
    
    # Compilar y minificar
    print("  ⚡ Generando kardocss.min.css...")
    css_min = compiler.compile(minify=True)
    with open('dist/kardocss.min.css', 'w', encoding='utf-8', newline='\n') as f:
        f.write(css_min)

    # v1.7.0: módulo de formularios aparte y paquete completo (núcleo + formularios + TV)
    outputs = {}
    print("  🧩 Generando kardocss.forms.css...")
    outputs['kardocss.forms.css'] = compiler.compile_module('forms')
    outputs['kardocss.forms.min.css'] = compiler.compile_module('forms', minify=True)
    print("  📚 Generando kardocss.full.css...")
    from kardocss import KardoCSSConfig
    full_config = KardoCSSConfig()
    full_config.set('modules.forms', True)
    full_config.set('modules.tv_breakpoints', True)
    full = KardoCSSCompiler(full_config)
    outputs['kardocss.full.css'] = full.compile()
    outputs['kardocss.full.min.css'] = full.compile(minify=True)
    for name, text in outputs.items():
        with open(os.path.join('dist', name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)

    # Tema de backend (separado del núcleo: paleta/componentes del panel de
    # administración de CEC, que ya NO forman parte del framework agnóstico).
    print("  🎨 Generando examples/backend_theme/theme-backend.example.css ...")
    backend_css = "\n".join(generate_admin_theme(compiler.config, compiler.config.get("prefix", "k-")))
    # v1.3.0: ya no se publica en dist/. El tema de panel vive en el CMS (fuente
    # de verdad); aquí solo queda como ejemplo de cómo tematizar KardoCSS.
    with open('examples/backend_theme/theme-backend.example.css', 'w', encoding='utf-8', newline='\n') as f:
        f.write(backend_css)
    
    # Estadísticas
    css_size_kb = len(css) / 1024
    css_min_size_kb = len(css_min) / 1024
    reduction = ((len(css) - len(css_min)) / len(css)) * 100
    
    print("\n✅ Compilación completada:")
    print(f"  📦 kardocss.css: {css_size_kb:.1f} KB")
    print(f"  📦 kardocss.min.css: {css_min_size_kb:.1f} KB")
    print(f"  💾 Reducción: {reduction:.1f}%")
    for name, text in outputs.items():
        print(f"  📦 {name}: {len(text) / 1024:.1f} KB")
    print(f"  🎨 theme-backend.example.css: {len(backend_css) / 1024:.1f} KB")
    print(f"\n📁 Archivos guardados en: dist/")
    
    return True

if __name__ == "__main__":
    try:
        success = build_css()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Error durante la compilación: {e}")
        sys.exit(1)

