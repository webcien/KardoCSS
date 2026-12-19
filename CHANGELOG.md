# Changelog

All notable changes to KardoCSS will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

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

### Added

- **Accessibility utilities** (`kardocss/utilities/accessibility.py`)
  - `k-sr-only`: visually hidden, still announced by screen readers
  - `k-not-sr-only`: reverts it; responsive variants such as `k-md:not-sr-only`
  - `k-sr-only-focusable`: hidden until it receives keyboard focus ("skip to content" links)
- **Attribute-based dark mode**: `dark:` utilities and `color-scheme` now also react to
  `data-k-theme="dark"` on any ancestor (usually `<html>`), in addition to `.dark`.
  Configurable through `darkMode.selectors` / `darkMode.lightSelectors`.
- **Utilities**: `k-text-muted` (uses `--k-text-muted`), `k-bg-transparent`, `k-border-0`,
  `k-border-t`, `k-border-b`, `k-truncate`, `k-whitespace-nowrap`, `k-whitespace-normal`,
  `k-break-words`, `k-underline`, `k-no-underline`, `k-list-none`.
- `tools/regression-check.php`: compares two builds and fails if any previous rule
  disappears or changes. `tools/verify-1.3.cjs` + `examples/v1.3-utilidades.html`:
  browser checks (Playwright) for the new utilities and the six theme combinations.

### Fixed

- A manual light choice (`.light` or `data-k-theme="light"`) now overrides the operating
  system's dark preference for `dark:` utilities too. Before, `dark:` utilities applied
  under `prefers-color-scheme: dark` even when the user had chosen light.

### Changed

- The admin panel theme is no longer published in `dist/`. It now lives in its project
  (Kardo CEC is the source of truth) and is generated as an example at
  `examples/backend_theme/theme-backend.example.css`.

### Notes

- Backward compatible: every 1.2.0 rule is kept with the same declarations, except the
  57 `dark:` utilities and the `color-scheme` root rule, rewritten as described above.
- Responsive variants use the `k-{breakpoint}:{utility}` form (e.g. `k-md:grid-cols-2`).

---

## [1.2.0] - 2025-11-09

### ✨ New Features

- **Optional Modules System**: Modular architecture for advanced features
  - `modules.container_queries` (enabled by default)
  - `modules.tv_breakpoints` (prepared for v1.3.0)
  - `modules.fluid_typography` (planned for v1.4.0)
  - `modules.aspect_ratio` (planned for v1.4.0)
  - Compiler respects module flags before generating utilities
  - Config system supports nested module configuration
- **Container Queries Module**: Now optional, enabled by default
  - New utility classes: `k-cq-{breakpoint}:{utility}`
  - 4 breakpoints: sm (384px), md (512px), lg (768px), xl (1024px) (corrected in 1.7.0)
  - Support for display, flex, grid, text, padding, and gap utilities
  - Named containers: `k-container-card`, `k-container-sidebar`, `k-container-main`
  - Container types: `k-container-inline-size`, `k-container-size`, `k-container-normal`
- **CI/CD Size Check**: GitHub Actions workflow to enforce CSS size limits
  - Automatic size verification on push and pull requests
  - Limits: 130 KB (unminified), 110 KB (minified)
  - Detailed size reports in job summaries
  - Fails build if size limits are exceeded
- **Build & Test Workflow**: Multi-version Python testing (3.10, 3.11, 3.12)
  - Automatic CSS compilation verification
  - Content validation (checks for expected classes)
  - Artifact uploads for debugging
- **KardoTV Preparation**: Structure ready for TV breakpoints module (v1.3.0)
  - `tv_config` in config.py with wide (1600px) and tv (2400px) breakpoints
  - Placeholder module `tv_breakpoints.py`
  - Complete roadmap document

### 📚 Documentation

- **OPTIONAL_MODULES_GUIDE.md**: Complete guide for optional modules system (English)
- **OPTIONAL_MODULES_GUIDE.es.md**: Optional modules guide (Spanish)
- **CONTAINER_QUERIES_GUIDE.md**: Complete guide for container queries (English)
- **SIZE_CHECK_GUIDE.md**: Complete guide for CI/CD size checks (English)
- **KARDOTV_ROADMAP.md**: Detailed roadmap for KardoTV module (v1.3.0)
- **docs/es/CONTAINER_QUERIES_GUIDE.es.md**: Container queries guide (Spanish)
- **docs/es/SIZE_CHECK_GUIDE.es.md**: Size check guide (Spanish)
- **examples/container-queries-demo.html**: Interactive demo with 4 examples
- **README.md**: Updated with v1.2.0 features and optional modules

### 🔄 Changed

- Updated size limit from 100 KB to 110 KB (minified) to accommodate Container Queries
- Optimized Container Queries module to minimize CSS size impact (+5.1 KB)
- CSS size: 105.1 KB minified (from 99.0 KB)

---

## [1.1.4] - 2025-11-07

### 🐛 Bug Fixes

- **Transform utilities**: Fixed scale, rotate, and translate classes to apply transform directly instead of just setting CSS variables
- **Gradient utilities**: Added missing predefined gradient classes (primary, sunset, ocean, fire, purple, green, warm, cool)
- **Examples**: Fixed transitions-demo.html and index.html to work correctly

### ✨ Enhancements

- **dark-mode-demo.html**: Made header sticky for better navigation
- **All examples**: Added KardoCSS logo to all example pages

### 📦 Package Updates

- Version bumped to 1.1.4 across all package managers
- CSS size: 101.0 KB minified

---

## [1.1.3] - 2025-11-07

### ✨ New Features

- **npm Support**: KardoCSS is now available on npm! Install with `npm install kardocss`.
- **English Documentation**: All documentation is now primarily in English.

### 📚 Documentation

- **NPM_GUIDE.md**: Complete guide for npm installation and usage.
- **README.md**: Updated with npm installation instructions.

---

## [1.1.3] - 2025-11-07

### ✨ New Features

- **npm Support**: KardoCSS is now available on npm! Install with `npm install kardocss`.
- **English Documentation**: All documentation is now primarily in English.
- **Spanish Documentation**: Spanish documentation moved to `docs/es/` directory.
- **Logo**: Official KardoCSS logo added to `assets/` directory.

### 📚 Documentation

- **NPM_GUIDE.md**: Complete guide for npm installation and usage with React, Vue, Vite, Next.js, Nuxt, and Astro.
- **README.md**: Now in English with npm installation instructions.
- **CONTRIBUTING.md**: Updated to English.
- **All Guides**: Translated to English (CHANGELOG, COMPOSER_GUIDE, TRANSITIONS_GUIDE, DARK_MODE_GUIDE, PURGE_GUIDE).

### 📦 Package Managers

- **npm**: `npm install kardocss`
- **Composer**: `composer require webcien/kardocss`
- **PyPI**: `pip install kardocss`
- **CDN**: `https://cdn.jsdelivr.net/npm/kardocss@latest/dist/kardocss.min.css`

---

## [1.1.2] - 2025-11-07

### ✨ New Features

- **Composer/Packagist Support**: KardoCSS is now available on Packagist.
- **PHP Class**: `WebCien\KardoCSS\KardoCSS` for integration with PHP projects.
- **composer.json**: Full configuration for Packagist.
- **PHP Example**: `examples/php-example.php` with full usage.

### 📚 Documentation

- **COMPOSER_GUIDE.md**: Complete guide for Composer installation and usage.
- **README.md**: Updated with Composer installation section.

---

## [1.1.1] - 2025-11-07

### ✨ New Features (Issue #1)

In response to community [Issue #1](https://github.com/webcien/KardoCSS/issues/1), missing transition utilities have been added:

- `k-transition-none`: Disables all transitions.
- `k-delay-*`: Transition delays (75ms to 1000ms).
- `k-ease-bounce`, `k-ease-back-*`: New easing functions.

### 📚 Documentation

- **TRANSITIONS_GUIDE.md**: Complete guide for transitions and animations.
- **examples/transitions-demo.html**: Interactive demo with 30+ examples.

### 🙏 Acknowledgements

Thanks to [@screwtape151](https://github.com/screwtape151) for reporting Issue #1 and suggesting these improvements.

---

## [1.1.0] - 2025-10-26

### 🎉 New Features

- **Native Dark Mode**: Full support for automatic and manual dark mode.
- **Integrated PurgeCSS**: Automatic tree-shaking to reduce CSS size by 80-90%.
- **Accessibility**: Support for `prefers-reduced-motion`.

### 📚 Documentation

- **DARK_MODE_GUIDE.md**: Complete guide for dark mode.
- **PURGE_GUIDE.md**: Complete guide for PurgeCSS.

---

## [1.0.0] - 2025-10-26

### 🎉 First Stable Release

- **Responsive System**: Full responsive system with breakpoints.
- **Container Class**: Responsive `k-container` class.
- **New Utilities**: `max-width`, `gap`, `shadow`.
- **Effects**: Full transitions, animations, and opacity utilities.

---

## [0.1.0-alpha] - 2024-10-21

### Added

- **Modern Forms**: 50+ classes for inputs, selects, checkboxes, etc.
- **Badges**: 16+ variants for solid and outline badges.
- **Gradients**: 12 predefined gradients.

---

## [0.0.1-alpha] - 2024-10-20

### Added

- Initial version of KardoCSS.
- Core utilities (spacing, colors, typography).
- Layout system (flex, grid).
- Borders and sizing.
- Customizable configuration.
- Python compiler.

