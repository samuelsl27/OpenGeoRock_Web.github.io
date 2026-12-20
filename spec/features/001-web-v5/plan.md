# Plan — [001] Web v5 «Atlas»

**Cómo** se construye lo que describe `spec.md`. Aprobado por Samuel el 2026-12-20.

## Dónde va

- Rama corta `v5`; nada se fusiona ni se publica sin OK.
- Páginas nuevas: `products/materials.html`, `products/limit-equilibrium.html`,
  `products/finite-elements.html`, `products/blocks.html` (y su par en `es/`).
- Páginas rehechas: `index.html`, `products/index.html`, las cinco fichas, `download/index.html`.
- Limpieza mecánica del resto (EN, `es/` y fuentes de traducción) con
  `../desarrollo/herramientas/limpiar_v5.py`.

## Componentes que se reutilizan

| Componente | Para qué | ¿Sirve tal cual? |
|---|---|---|
| `.page-hero`, `.crumbs`, `.hero-grid`, `figure.sheet` + `.titleblock` | Cabeceras de familia y de ficha | sí |
| `.family`, `.fam-grid`, `.pcard`, `.flow-card` | Catálogo y tarjetas de las páginas de familia | sí, con el tinte de familia |
| `.sec-bar`, `.sec-head`, `.grid-3` + `.card`, `.table-wrap` + `table.data` | Secciones | sí, sin «§ 0X» ni número de hoja |
| `.dl-rows` (región `dl:clave`) | Tabla de descarga de las fichas de Slip2D y Data | sí |
| `.chat`, `.claim` | Bloque MCP de la portada | sí, dentro de `.mcp-feature` |

## Componentes nuevos

Los de la maqueta B, aprobados con ella (lista en la skill `diseno-web`, «Componentes v5»).

## Rejillas afectadas

- `.atlas`: 4 → 2 (≤ 1100) → 1 (≤ 720); cuatro familias.
- `.latest-row`: una casilla por programa con release (hoy 2; 3 con SupraBlock), en columna ≤ 960.
- `.grid-3` de la portada y de Equilibrio límite: 3 tarjetas.
- `.fam-grid.two`: 2 tarjetas en cada página de familia.

## Assets nuevos

| Archivo | Origen | Tamaño servido | Peso |
|---|---|---|---|
| `assets/img/iconos/ogr-suprablock.svg` | `OGR-SupraBlock/ogr_suprablock/gui/icons/app/` (spec 020) | 22–84 px | SVG |
| `assets/img/shots/sb-all-analyses.webp` | `docs/images` de SupraBlock, vía `propuestas/v5/comun/img/shots/` | 1400 × 841 | 44 KB |
| `assets/img/shots/ib-wedges-3d.webp` | `docs/images/wedges-3d-en.png` de InfraBlock, misma vía | 1400 × 886 | 56 KB |

## Riesgos

- Los bloques de la v4 dentro de la columna estrecha de la ficha: se pasan a una columna en
  `.prod-main` y se revisan a los tres anchos.
- Las páginas `es/` que siguen en v4 pierden la rejilla y la regla: se limpian con el mismo script
  para que no queden marcas sueltas.
- Un árbol de manual con páginas aún no escritas: `sitio.py` las saca sin enlace para no romper
  `--check`.
