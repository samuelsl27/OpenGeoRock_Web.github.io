# OGR SupraBlock 0.1.0 disponible (2026-12-20)

Rama `v5`, sin fusionar. Paso 1 del montaje de los borradores v5: la primera release de OGR SupraBlock
(publicada en GitHub el 2026-12-20 a las 14:33, etiqueta `v0.1.0` = commit `4a5d52c`).

## Datos y fuentes

- `tools/site.json` → `programs.suprablock`: `status: available`, `version 0.1.0`, `date 2026-12-20` y
  `release` con los tres archivos de Windows (setup, msi, zip), tamaños y SHA-256 tomados de
  `gh release view v0.1.0 -R samuelsl27/OGR-SupraBlock` (campo `digest`).
- Ficha: README de la etiqueta `v0.1.0` (`git show v0.1.0:README.md`): 1549 tests, 164/164 y 57/65 de la
  Revisión 02, 27 hallazgos abiertos (los dos del lado inseguro), flexión calibrada, 82 operaciones de la
  API, `pyproject.toml` (órdenes `ogr-suprablock`, `-mcp`, `-batch`; OGR CoreBlock v0.1.19; Python ≥ 3.11).
  86 herramientas MCP: `tools/list` del servidor (borrador MCP, `datos/tools-suprablock.json`).
- Capturas de la galería: las de `docs/images/*-en.png` del repositorio (sin cambios desde `v0.1.0`),
  en WebP de la maqueta B (`propuestas/v5/comun/img/shots/sb-*.webp`, 20–65 KB).

## Cambios

- Parciales EN y ES: SupraBlock *Available · 0.1.0* en el megamenú y en el menú móvil, su botón
  `releases/latest` en «Latest versions» y su versión en el pie («Available»).
- Portada: «Three can be installed today», versión en la tarjeta de Cuñas y bloques, sin «in
  development» en «What are you analysing?»; descripción.
- Catálogo, página de familia Cuñas y bloques: estado, versión, fecha y 86 herramientas MCP.
- Ficha `products/suprablock.html` reescrita en el formato v5: resumen con la lámina de los tres
  análisis, galería `.viewer` de ocho capturas, validación (`.v-big`), limitaciones (los hallazgos
  abiertos del lado inseguro), IA y API, y documentación (enlace al README de 0.1.0 mientras el manual
  no esté montado). Sin tutorial: llega con el manual (paso 3).
- Descargas: la matriz y la tarjeta se generan solas desde `site.json`; nueva sección «Installing
  OGR SupraBlock», pestaña y órdenes en «From source»; SupraBlock sale de «Programs in development».
- `es/download/index.html` (v4) y su fuente `../desarrollo/traduccion/download__index.es.html`: sección
  `#suprablock` con su tabla `dl:suprablock` y SupraBlock fuera de «en desarrollo», solo para que el
  ancla que genera el portal de documentación exista (`--check`). El resto del español, en la fase 9.
- `AGENTS.md`: estado de la regla 3 y presentación.

## Comprobado

`render_math.cjs` (0 cambios) y `sitio.py --check`: 0 errores (avisos: páginas de los manuales aún sin
escribir). Navegador integrado a 375, 768 y 1440 px: portada, ficha, familia, catálogo, descargas (EN y
ES) y portal de documentación (EN y ES), sin desbordamiento horizontal ni errores de consola.

## Pendiente

- Fase 9: el español de la ficha, la portada, el catálogo y las descargas; enlaces al código fijados a
  `v0.1.0`.
- La tabla «MCP servers» de la portada y `ai/` (paso 2, guía MCP).
