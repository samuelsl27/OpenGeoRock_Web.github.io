# Manual de OGR SupraBlock (2026-12-20)

Rama `v5`, sin fusionar. Paso 3 del montaje de los borradores v5: el manual de OGR SupraBlock, escrito en
`../desarrollo/borradores/suprablock/` (fase 6; léase su `LEEME.md` y su `pendientes.md`), terminado según su
`LEEME.md`.

## Qué documenta

OGR SupraBlock 0.1.0 (etiqueta `v0.1.0`, commit `4a5d52c`, la release publicada) y OGR CoreBlock v0.1.19
(`8cbd52c`). Las 60 cajas «How it is implemented» (27 de CoreBlock, 33 de SupraBlock) citan esos commits.

## Montado

- La portada `docs/suprablock/index.html` y 47 páginas: 3 de primeros pasos, 12 de guía de usuario, 15 de teoría, 6 de verificación,
  6 de referencia y 5 tutoriales de libro (Hoek y Bray, Kliche, Goodman y Bray, Priest y el probabilístico), cada uno
  con su modelo.
- `tools/site.json` → `programs.suprablock.docs`: el árbol del borrador sustituye al esqueleto provisional de la fase
  2 (otros slugs: `theory/stereographic-projection`, `kinematic-analysis`, `block-geometry`…). Títulos EN del
  `<!-- h1 -->` de cada página; ES escritos aquí.
- 104 capturas WebP (≤ 116 KB) en `assets/img/shots/sb-*.webp` (prefijo `sb-` sobre los nombres del borrador);
  28 figuras SVG en línea; los cinco `.ogrsb` y el CSV de juntas de ejemplo (`suprablock-joints-example.csv`) en
  `assets/models/`.
- `reference/mcp.html`: la del manual, que ya es la fusión de la generada por el borrador MCP (las 86 herramientas)
  con tres secciones propias; sustituye a la montada en el paso 2.
- Ficha: la sección «Documentation» enlaza a los cinco capítulos y a los tutoriales (antes, al README); enlace al
  manual en la tarjeta. Página de familia: teoría y tutoriales de los dos programas.
- Quitados al montar dos comentarios internos (`reference/mcp.html`, `getting-started/installation.html`).
- En la guía de usuario, 14 `dl.symbols` (el componente de la notación) listan campos de los diálogos con varias
  etiquetas `.ui` en el `dt`; su primera columna (`max-content`) se salía a 375 px. Envueltos en `.table-wrap`, que
  hace scroll como las tablas. Sin CSS nuevo.

## Comprobado

`render_math.cjs` y `sitio.py --check`: 0 errores, sin referencias cruzadas vacías. Navegador integrado, las 47
páginas a 375, 768 y 1440 px.

## Abierto

- Las decisiones que Samuel puede revisar y lo que queda para otras fases: `pendientes.md` del borrador, § 3, y
  `../desarrollo/notas/pendientes-docs.md`.
- El español (fase 9).

## Segundo montaje: dudas de la traducción, corregidas en la fuente

Montado de nuevo entero desde el borrador, con los tres retoques del primer montaje (sin comentarios internos,
`dl.symbols` de campos en `.table-wrap`, `suprablock-joints-example.csv`). Cambia: los pares de juntas que se
prueban como cuña (todos los de una familia sola; con varias, solo entre familias distintas); el histograma con el
eje limitado es de otro modelo, y lo dicen su pie y su `alt` en la guía y en la teoría; «Use default length» se
aplica a todos los análisis; vuelco: «by 4.5 % on average (−3.8 % is the signed mean of all fifteen)» y «Five
verification problems»; R02-16 fuera de la lista de 4.6.3; raya corta en Barton–Bandis, Mohr–Coulomb y
Kolmogorov–Smirnov fuera de las etiquetas de la interfaz; `reference/mcp.html` ya corregida en la fuente.
