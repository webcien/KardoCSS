# Changelog

Todos los cambios notables en KardoCSS serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [1.7.0] - 2026-12-18

### Fixed
- Variantes responsivas de reglas de varias líneas: ahora existen `k-md:p-8`, `k-md:mt-4`,
  `k-lg:text-xl`, `k-sm:text-center`, `k-md:font-bold`, etc. El generador leía línea por
  línea y descartaba sin aviso el espaciado y la tipografía.
- Reglas duplicadas: `k-shadow-*` se generaba dos veces, `@keyframes spin` tenía dos
  definiciones y había tres bloques `:root` del modo oscuro.
- CLI: `--purge` se leía pero no se aplicaba. Se añade `--safelist`.
- Purgado: acepta rutas absolutas y `**` (antes fallaba con `NotImplementedError`). Ahora
  compara clases exactas (antes `k-p-4` conservaba `k-px-4` y `k-p-40`), purga dentro de
  `@media` y `@container`, reconoce fracciones (`k-w-1/2`), componentes sin prefijo y el
  prefijo de la configuración.

### Deprecated
- Clases sin prefijo (`.btn*`, `.card*`, `.alert*`, `.table`, `.modal*`, `.navbar*`, `.tabs`,
  `.tab`, `.progress*`, `.dropdown*`, `.pagination`, `.sidebar*`, `.hero-*`, `.spinner*` y
  otras): chocan con Bootstrap y con temas de WordPress. Usa las versiones `k-*`; se retirarán
  en una versión mayor. `legacy: False` ya las omite.

### Changed
- **Variantes responsivas solo en `sm`, `md`, `lg`, `xl` y `2xl`.** Las clases `k-xxl:*` y
  `k-uhd:*` se generan solo con `modules.tv_breakpoints: True`. Configurable con
  `responsive.breakpoints`. Mantiene el CSS dentro del presupuesto de gzip.
- Las variantes responsivas de padding y margin usan la escala 0, 1, 2, 4, 6, 8, 12, 16 y `auto`
  (`responsive.spacing_scale`). La escala base completa sigue igual.
- Versión en un solo lugar (`kardocss/__init__.py`); `tools/sync_version.py` la copia a
  `package.json`, `composer.json` y `src/KardoCSS.php`, y `build.py` la ejecuta.
- El CSS compilado se escribe con fin de línea LF.
- **`--k-primary` pasa de `#3b82f6` a `#356ae6`** (4.82:1 con texto blanco; antes 3.68:1, no
  cumplía WCAG AA). `--k-primary-hover` pasa a `#2a55c9`. Para el color anterior, redefine
  `--k-primary` en tu tema.
- Contraste (WCAG AA): `--k-danger` pasa a `#dc2626` (4.83:1) y `--k-info` a `#2563eb` (5.17:1).
  `k-btn-success` usa texto `--k-success-text`. `k-badge-*` usa las variables con texto legible.
- `k-bg-*`, `k-text-*` y `k-border-*` de primary, success, warning, danger e info usan las
  variables del tema (antes colores fijos). `k-text-success/warning/info` usan `--k-*-soft-text`.
- Los campos (`k-input`, `k-textarea`, `k-select`) usan el borde `--k-input-border` y
  transiciones solo de color, borde y sombra (antes `transition: all`).
- `k-checkbox` y `k-radio` usan `accent-color` (el borde y el fondo anteriores no se aplicaban).
- `k-input-sm` mide 16 px en móvil para evitar el zoom de iOS; 14 px desde `sm`.
- `k-form-row` es mobile-first: una columna por defecto y fila desde 768 px.
- Modo oscuro: también cambian `--k-danger`, `--k-info` y los fondos y textos suaves de estado.
- `body` usa `--k-font-sans`, `--k-font-size-base`, `--k-line-height`, `--k-text` y `--k-bg`.
  El color del texto pasa de `#212529` a `--k-text` (`#111827`) y el fondo cambia con el modo oscuro.

### Added
- Variables de diseño: `--k-font-sans`, `--k-font-mono`, `--k-font-size-base`,
  `--k-line-height`, `--k-focus` (contorno de foco sólido, 6.7:1), `--k-input-border`
  (`#858d95`, ≥ 3:1 en blanco, `--k-surface-2` y `--k-surface-3`) y `--k-touch-target` (44 px).
- Modo oscuro de las variables semánticas (`--k-bg`, `--k-surface*`, `--k-text*`, `--k-border`,
  `--k-input-border`, `--k-primary*`, `--k-focus*`) en `prefers-color-scheme: dark` (salvo
  `.light`), `.dark` y `[data-k-theme="dark"]`: los componentes con variables cambian solos.
- Foco visible (WCAG 2.4.7): `:focus-visible` con contorno sólido `--k-focus` en `k-input`,
  `k-textarea`, `k-select`, `k-btn`, `k-checkbox`, `k-radio` y `k-switch`; `Highlight` en modo de
  alto contraste (`forced-colors`). Nueva clase `k-focus-ring` para cualquier elemento.
- `aria-invalid="true"` en `k-input`, `k-textarea` y `k-select` se ve como `k-input-error`.
- `k-btn-warning` (texto `--k-warning-text`).
- Utilidades mobile (`kardocss/utilities/mobile.py`): `k-h-dvh`, `k-min-h-dvh`, `k-h-svh`,
  `k-min-h-svh`; zonas seguras `k-pt/pb/pl/pr/px-safe`; `k-touch-target` (44 px), `-sm` y `-lg`;
  `k-scroll-mt-*`, `k-scroll-smooth`, `k-overscroll-*`; `k-touch-*` (`touch-action`),
  `k-no-callout`, `k-cursor-grab/grabbing`; carrusel `k-scroll-x` y `k-snap-x/y/start/center`;
  arrastre `k-drag-handle`, `k-dragging`, `k-drop-target`, `k-drop-indicator`; botón flotante
  `k-fab` con zona segura.
- `k-order-first`, `k-order-last`, `k-order-none`, `k-order-1` … `k-order-6`; `k-space-x-*` y
  `k-space-y-*` (0–12); `k-leading-none/tight/snug/normal/relaxed/loose`. Con variantes
  responsivas, igual que la posición (`k-sticky k-md:static`).
- Opciones de compilación para incrustar KardoCSS (`config` o CLI):
  `scope` / `--scope .kf-root` antepone un contenedor a todas las reglas (`:root` y `body`
  pasan al contenedor; `.dark` y `data-k-theme` se quedan delante); `layer` / `--layer kardo`
  envuelve la salida en `@layer`; `base: False` / `--no-base` omite el reinicio;
  `legacy: False` / `--no-legacy` omite las clases sin prefijo; `--only clases.txt` emite solo
  las clases listadas y sus variantes.
- Alias con prefijo de los componentes heredados: `k-tabs`, `k-tab`, `k-progress`,
  `k-progress-bar`, `k-modal` y `k-modal-*`, `k-dropdown*`, `k-pagination`, `k-spinner*`,
  `k-navbar*`, `k-nav-link`, `k-sidebar*`.
- **Módulo de formularios** (`modules.forms`), también publicado como `dist/kardocss.forms.css`
  para cargarlo junto al núcleo: `k-option-card` (radio o casilla grande, con `:has(:checked)`),
  `k-range`, `k-rating` y `k-rating-item` (estrellas o NPS), `k-stepper` y `k-step-active/done`,
  `k-toast` y `k-toast-region`, hoja inferior `k-sheet`, `k-sheet-backdrop` y `k-sheet-handle`,
  `k-dialog` para `<dialog>`, `k-skeleton` y `k-skeleton-text`, `k-input-date`, y `k-checklist`,
  `k-check-label` y `k-check-input` (antes en `kardo-nav.css`).
- `k-btn-icon` (área táctil de 44 px y foco visible), `k-note` y `k-panel-title` en el núcleo,
  con variables (antes en `dist/kardo-nav.css`, que se retira).
- Archivos de `dist/`: `kardocss.css` (núcleo), `kardocss.forms.css` (módulo) y
  `kardocss.full.css` (núcleo + formularios + puntos de corte TV), cada uno minificado y con su
  propio límite de tamaño en CI.
- `tests/test_build.py` (pytest, `npm test`) y `tools/regression-allow-X.Y.Z.txt` con los
  cambios previstos de cada versión para `tools/regression-check.php`.

---

## [1.6.0] - 2026-12-17

### Added
- Radio de borde por botón: `.k-btn-radius-none`, `-sm` (0.25rem), `-md` (0.5rem), `-lg` (1rem),
  `-xl` (1.5rem) y `-full` (9999px), para `.btn` y `.k-btn`. Se escriben con dos clases
  (`.btn.k-btn-radius-*`), así prevalecen sobre el radio propio del botón, sobre
  `--k-btn-radius` y sobre las variantes que un tema defina con una sola clase. Permiten
  elegir el radio de un botón concreto sin estilos en línea (`style=""`).

## [1.5.0] - 2026-11-13

### Added
- Componentes con prefijo `k-`, siguiendo la convención actual del framework: `.k-card` y
  `.k-card-header`; `.k-alert` con `.k-alert-error`, `.k-alert-success`, `.k-alert-warning` y
  `.k-alert-info`; `.k-table`; `.k-chip`. Solo usan tokens; los avisos derivan sus colores del
  color semántico con `color-mix`, así funcionan en modo claro y oscuro (los tokens `--k-*-soft`
  no tienen variante oscura). Los nombres heredados sin prefijo (`.card`, `.alert`, `.table`)
  no cambian.

### Fixed
- Clases de fracciones (`.k-w-1\/2`, `.k-h-1\/3`…): la barra se escapa en el selector. Sin
  escapar el selector no era válido y el navegador descartaba la regla. Se retiran las fracciones
  duplicadas (2/4, 3/6, 6/12…), que nunca llegaron a funcionar por ese motivo.
- Alturas de la escala de espaciado (`.k-h-0` … `.k-h-32`): la reescritura de las fracciones las
  había eliminado por error; se restauran.

### Changed
- CI: los límites de tamaño se miden en gzip (`gzip -9`), que es lo que se transfiere: 30 KB para
  `kardocss.css` y 26 KB para `kardocss.min.css`. El tamaño sin comprimir solo se informa.

---
## [1.4.0] - 2026-11-13

### Added
- `.k-btn-ghost`: botón fantasma, sin fondo ni borde visibles (borde transparente de 1px
  para alinearse con los botones con borde) y fondo suave (`--k-primary-soft`) al pasar.
- `.k-btn-danger.k-btn-ghost`: variante de peligro que conserva el rojo, con fondo rojo
  translúcido al pasar, válido en modo claro y oscuro.

### Changed
- Versión alineada a 1.4.0 en `package.json`, `composer.json`, `setup.py`,
  `kardocss/__init__.py` y la cabecera compilada (las tres intermedias seguían en 1.2.0).

---
## [1.3.0] - 2026-11-13

### Añadido
- Utilidades de accesibilidad: `k-sr-only`, `k-not-sr-only` (con variantes responsivas) y `k-sr-only-focusable`.
- Modo oscuro por atributo: las utilidades `dark:` y `color-scheme` también responden a `data-k-theme="dark"`.
- Utilidades: `k-text-muted`, `k-bg-transparent`, `k-border-0`, `k-border-t`, `k-border-b`, `k-truncate`,
  `k-whitespace-nowrap`, `k-whitespace-normal`, `k-break-words`, `k-underline`, `k-no-underline`, `k-list-none`.
- `tools/regression-check.php` y `tools/verify-1.3.cjs` con `examples/v1.3-utilidades.html`.

### Corregido
- Elegir claro (`.light` o `data-k-theme="light"`) anula también la preferencia oscura del sistema en las utilidades `dark:`.

### Cambiado
- El tema del panel de administración ya no se publica en `dist/`; queda como ejemplo en `examples/backend_theme/`.

---

## [1.2.0] - 2025-11-09

### Añadido
- Sistema de módulos opcionales (`modules.*`) y módulo de consultas de contenedor (`k-cq-{bp}:…`,
  puntos de corte de 384, 512, 768 y 1024 px).
- Comprobación de tamaño en CI y flujo de compilación y pruebas.
- Preparación del módulo de puntos de corte TV.

---

## [1.1.2] - 2025-11-07

### 📦 Nuevas Características

- ✨ **Soporte para Composer/Packagist** - KardoCSS ahora disponible en Packagist
- ✨ **Clase PHP** - `WebCien\KardoCSS\KardoCSS` para integración con proyectos PHP
- ✨ **composer.json** - Configuración completa para Packagist
- ✨ **Ejemplo PHP** - `examples/php-example.php` con uso completo

### 📚 Documentación

- ✨ **COMPOSER_GUIDE.md** - Guía completa de instalación y uso con Composer
- 📖 README actualizado con sección de instalación con Composer
- 📖 Novedades actualizadas en README

### 📊 Métricas

- **Archivos nuevos**: 3 (composer.json, src/KardoCSS.php, COMPOSER_GUIDE.md)
- **Compatibilidad**: PHP >= 7.4
- **Packagist**: `composer require webcien/kardocss`

---

## [1.1.1] - 2025-11-07

### ✨ Características Nuevas (Issue #1)

En respuesta al [Issue #1](https://github.com/webcien/KardoCSS/issues/1) de la comunidad, se han agregado utilidades de transición faltantes:

- ✨ **`k-transition-none`** - Deshabilita todas las transiciones
- ✨ **`k-delay-*`** - Retardos de transición (75ms, 100ms, 150ms, 200ms, 300ms, 500ms, 700ms, 1000ms)
- ✨ **`k-ease-bounce`** - Función de easing con efecto bounce
- ✨ **`k-ease-back-in`** - Función de easing back-in
- ✨ **`k-ease-back-out`** - Función de easing back-out
- ✨ **`k-ease-back-in-out`** - Función de easing back-in-out

### 📚 Documentación

- ✨ **`TRANSITIONS_GUIDE.md`** - Guía completa de transiciones y animaciones
- ✨ **`examples/transitions-demo.html`** - Demo interactivo con 30+ ejemplos
- 📖 README actualizado con sección de transiciones

### 📊 Métricas

- **Tamaño**: 121.6 KB (sin minificar), 99.0 KB (minificado)
- **Clases nuevas**: 13 (1 transition-none + 8 delays + 4 easings)
- **Incremento**: +0.6 KB vs v1.1.0

### 🚀 Agradecimientos

Gracias a [@screwtape151](https://github.com/screwtape151) por reportar el Issue #1 y sugerir estas mejoras.

---

## [1.1.0] - 2025-10-26

### 🎉 Características Nuevas

#### Dark Mode Nativo
- ✨ Soporte completo para modo oscuro automático usando `prefers-color-scheme`
- ✨ Toggle manual de dark mode con clase `.dark` en `<html>`
- ✨ Utilidades `dark:` para backgrounds, texto y bordes
- ✨ Paleta de colores optimizada para modo oscuro
- ✨ Variables CSS personalizadas para dark mode
- ✨ Persistencia de preferencia en localStorage
- ✨ Transiciones suaves entre temas
- 📚 Guía completa: `DARK_MODE_GUIDE.md`
- 🎨 Demo interactiva: `examples/dark-mode-demo.html`

#### PurgeCSS / Tree-Shaking
- ✨ Sistema integrado de purging para eliminar CSS no utilizado
- ✨ Reducción de 80-90% en tamaño de producción (98.4 KB → ~8-12 KB)
- ✨ Escaneo automático de archivos HTML/JSX/Vue/etc.
- ✨ Safelist configurable para clases dinámicas
- ✨ API simple de Python para integración en build tools
- ✨ Estadísticas detalladas del proceso de purging
- 📚 Guía completa: `PURGE_GUIDE.md`

#### Accesibilidad
- ♿ Soporte para `prefers-reduced-motion`
- ♿ Deshabilita animaciones automáticamente para usuarios sensibles al movimiento
- ♿ Cumplimiento WCAG 2.1 Nivel AA en ambos modos (light/dark)

### 📝 Mejoras

- 📖 Documentación expandida con guías detalladas
- 📖 Ejemplos actualizados con dark mode
- 📖 README mejorado con información de v1.1.0
- 🎨 Mejor organización de módulos
- 🔧 Refactorización del compilador para mejor extensibilidad

### 📊 Métricas

- **Tamaño completo**: 120.9 KB (sin minificar), 98.4 KB (minificado)
- **Tamaño con PurgeCSS**: ~8-12 KB (típico en producción)
- **Clases totales**: ~3500+ (incluyendo variantes dark mode)
- **Overhead de dark mode**: +12.5 KB (~13%)

### 🚀 Migración desde v1.0.0

Si usas KardoCSS desde CDN o archivos pre-compilados, no necesitas cambiar nada. El dark mode está incluido automáticamente.

Para habilitar dark mode, agrega clases `dark:` a tus elementos:
```html
<div class="k-bg-white dark:k-bg-gray-900">
  Contenido
</div>
```

Para usar PurgeCSS en compilación Python:
```python
css = compiler.compile(minify=True, purge=['**/*.html'])
```

---

## [1.0.0] - 2025-10-26

### 🎉 Primera Versión Estable

- ✨ Sistema responsive completo (sm, md, lg, xl, 2xl)
- ✨ Clase `k-container` responsive
- ✨ Utilidades de `max-width`, `gap`, `shadow`
- ✨ Efectos completos (transitions, animations, opacity)
- 🏭 Módulo `responsive.py` para generación de variantes
- 📖 Documentación completa
- 📦 Disponible en PyPI y jsDelivr CDN

**Métricas**: 87.8 KB minificado, ~3000+ clases

---

## [0.1.0-alpha] - 2024-10-21

### Agregado

#### Utilidades de Formularios Modernos (50+ clases)
- **Inputs y Textareas**: Estilos modernos con estados de focus, disabled y error
  - `.k-input` - Input base con bordes redondeados y transiciones suaves
  - `.k-textarea` - Textarea con auto-resize opcional
  - Estados de focus con ring azul sutil
  - Estados disabled con opacidad reducida
  - Placeholders estilizados

- **Selects**: Select estilizado con flecha personalizada
  - `.k-select` - Select moderno con icono de flecha
  - Consistente con el diseño de inputs

- **Checkboxes y Radio Buttons**: Controles personalizados
  - `.k-checkbox` - Checkbox personalizado con checkmark animado
  - `.k-radio` - Radio button con círculo interior
  - Estados checked con colores primarios
  - Transiciones suaves en todos los estados

- **Toggle Switch**: Interruptor moderno tipo iOS
  - `.k-switch` - Toggle switch animado
  - Estados on/off con transiciones
  - Diseño moderno y accesible

- **Grupos de Inputs**: Inputs con iconos y addons
  - `.k-input-group` - Contenedor para inputs con iconos
  - `.k-input-icon` - Input con icono integrado
  - `.k-input-addon` - Addons para inputs (prefijos/sufijos)

- **Labels y Mensajes**: Elementos de formulario complementarios
  - `.k-form-label` - Label estilizado para formularios
  - `.k-form-error` - Mensaje de error en rojo
  - `.k-form-help` - Texto de ayuda en gris
  - `.k-form-success` - Mensaje de éxito en verde

- **Estados Especiales**: Indicadores visuales
  - `.k-input-loading` - Spinner de carga para inputs
  - `.k-input-error` - Estado de error con borde rojo
  - `.k-input-success` - Estado de éxito con borde verde

#### Sistema de Badges (16+ variantes)
- **Badges Sólidos**: 8 variantes de color
  - `.k-badge-primary` - Badge azul
  - `.k-badge-secondary` - Badge gris
  - `.k-badge-success` - Badge verde
  - `.k-badge-danger` - Badge rojo
  - `.k-badge-warning` - Badge amarillo
  - `.k-badge-info` - Badge cyan
  - `.k-badge-light` - Badge claro
  - `.k-badge-dark` - Badge oscuro

- **Badges con Borde**: 8 variantes outline
  - `.k-badge-outline-{color}` - Badge con borde y fondo transparente
  - Todas las variantes de color disponibles
  - Perfecto para estados secundarios

- **Características**:
  - Tamaño consistente y legible
  - Padding y border-radius optimizados
  - Transiciones suaves en hover
  - Tipografía clara y accesible

#### Sistema de Gradientes (12 gradientes predefinidos)
- **Gradientes Principales**:
  - `.k-gradient-primary` - Azul a índigo (profesional)
  - `.k-gradient-sunset` - Naranja a rosa (cálido)
  - `.k-gradient-ocean` - Azul a verde (fresco)
  - `.k-gradient-fire` - Rojo a naranja (energético)
  - `.k-gradient-purple` - Púrpura a rosa (elegante)
  - `.k-gradient-green` - Verde a cyan (natural)

- **Gradientes Temáticos**:
  - `.k-gradient-warm` - Amarillo a rojo (cálido)
  - `.k-gradient-cool` - Azul a púrpura (frío)
  - `.k-gradient-night` - Oscuro a azul (nocturno)
  - `.k-gradient-dawn` - Rosa a amarillo (amanecer)
  - `.k-gradient-forest` - Verde oscuro a claro (naturaleza)
  - `.k-gradient-sky` - Azul claro a blanco (cielo)

- **Características**:
  - Gradientes lineales de 135 grados
  - Colores armoniosos y profesionales
  - Listos para usar en backgrounds
  - Combinables con otras utilidades

### Modificado
- **Compiler**: Actualizado para manejar tipos mixtos de utilidades (listas y strings)
  - Soporte para funciones que retornan strings completos
  - Mejor manejo de utilidades complejas
  - Optimización del proceso de compilación

- **README.md**: Documentación completa actualizada
  - Ejemplos de uso de todas las nuevas utilidades
  - Tabla de tamaños del framework
  - Guías de uso para formularios, badges y gradientes
  - Roadmap actualizado

- **CSS Compilado**: Recompilado con todas las nuevas utilidades
  - kardocss.css: 32,276 caracteres (32 KB)
  - kardocss.min.css: 25,295 caracteres (24.7 KB)
  - Reducción del 21.6% con minificación
  - Estimado ~5 KB gzipped

### Rendimiento
- **Tamaño total**: 24.7 KB minificado (sin gzip)
- **Estimado gzipped**: ~5 KB
- **Utilidades totales**: 200+ clases disponibles
- **Sin dependencias**: CSS puro generado desde Python

### Notas de Actualización
- Todas las nuevas utilidades usan el prefijo `k-` estándar
- Compatible con versiones anteriores
- No se requieren cambios en código existente
- Las nuevas utilidades son completamente opcionales

### Roadmap para v0.2.0
- [ ] Animaciones y transiciones predefinidas
- [ ] Sistema de shadows y effects
- [ ] Grid system avanzado con 12 columnas
- [ ] Dark mode utilities
- [ ] Purge CSS automático para optimización
- [ ] CLI para compilación y watch mode
- [ ] Plugin para PostCSS
- [ ] Más variantes responsive

---

## [0.0.1-alpha] - 2024-10-20

### Agregado
- Versión inicial de KardoCSS
- Utilidades básicas (spacing, colors, typography)
- Sistema de layout (flex, grid)
- Borders y sizing
- Configuración personalizable
- Compilador Python

[0.1.0-alpha]: https://github.com/webcien/KardoCSS/compare/v0.0.1-alpha...v0.1.0-alpha
[0.0.1-alpha]: https://github.com/webcien/KardoCSS/releases/tag/v0.0.1-alpha

