# Manual de OGR FEM2D (2026-12-20)

Rama `v5`, sin fusionar. Paso 3 del montaje de los borradores v5: el manual de OGR FEM2D, escrito en
`../desarrollo/borradores/fem2d/` (fase 5; léase su `LEEME.md` y su `pendientes.md`), completo según su `LEEME.md`.

## Qué documenta

OGR FEM2D 0.0.179, sin release, commit `5a0ac34`, que fija `ogr-core` v0.2.26 y `ogr-gui` v0.2.0. Las 130 cajas
«How it is implemented» citan ese commit (121 de OGR FEM2D, 115 en Python y 6 en Rust) y OGR Core v0.2.26 (9);
se regeneran con la etiqueta en la fase 9 (`codigo_citado.py refrescar --sha`). `site.json` → `programs.fem2d.version`
pasa de 0.0.66 a 0.0.179, que es lo que documenta el manual (menús, pie y cabecera de cada página).

## Montado

- 53 páginas en `docs/fem2d/`: portada, 3 de primeros pasos, 15 de guía de usuario, 17 de teoría, 8 de verificación,
  6 de referencia y 3 tutoriales (túnel circular frente a Kirsch, SSR de un talud, pozo confinado frente a Thiem).
- `tools/site.json` → `programs.fem2d.docs`: el árbol del borrador (§ 2 de su LEEME) sustituye al esqueleto de la
  fase 2; títulos EN de cada página y ES escritos aquí.
- 48 capturas WebP (≤ 115 KB) en `assets/img/shots/fem2d/`; 64 figuras SVG en línea; los tres modelos de los
  tutoriales (`.ogrfem2d`, JSON) en `assets/models/fem2d/`, sacados del commit fijado.
- `reference/mcp.html`: la del manual con las tablas de herramientas del borrador MCP (las 149, por grupos, con su
  anotación), porque la del manual solo nombraba 21. Sustituye a la generada montada en el paso 2.

## Comprobado

`render_math.cjs` (9776 ecuaciones, 0 errores) y `sitio.py --check`: 0 errores, sin referencias cruzadas vacías
(avisos: el español y el manual de SupraBlock aún sin montar). Navegador integrado, las 53 páginas a 375, 768 y
1440 px.

## Abierto antes de publicar (`pendientes.md` del borrador)

- Medidas de la verificación de varias versiones (0.0.37 a 0.0.179, cada celda dice la suya): rehacerlas con una
  sola versión en la fase 9; 19 casos sin medir desde la 0.0.37–0.0.87.
- 15 entradas incompletas en la bibliografía: completarlas o quitar su cita.
- Decisiones y posibles defectos del programa para Samuel (§ 1 y § 2: SSR de las juntas, Import Record, unidades
  sin convertir en varios diálogos, instrucciones del servidor MCP que dicen «elastic in this version»).
- Capturas que faltan (§ 4).
- La ficha `products/fem2d.html` conserva el contenido de la 0.0.66: hay que rehacerla en el formato v5.
- El español (fase 9).

## Segundo montaje (2026-12-20, noche)

El borrador pasó a «TERMINADO Y LISTO PARA MONTAR» y se montó de nuevo entero con
`../desarrollo/herramientas/montaje_v5/montar_fem2d.py` (mismo commit `5a0ac34`, misma versión 0.0.179, mismo árbol
de 53 páginas, así que `site.json` no cambia).

- Verificación con el banco recalculado con la 0.0.179: los 19 casos, todos dentro de tolerancia; tablas y figuras de
  `verification/` regeneradas y la página 3.7 al día. Bibliografía cotejada (84 entradas) y teoría revisada.
- 108 capturas WebP (≤ 115 KB) en `assets/img/shots/fem2d/`: 72 nuevas (menús, diálogos de dinámico, térmico,
  probabilístico, juntas y sostenimiento, pasos de los tutoriales 1 y 3) y fuera las 3 que ya no usa ninguna página.
- Un cuarto modelo, `assets/models/fem2d/tunnel-supported.ogrfem2d`, que descarga `user-guide/support.html#example`.
- `reference/mcp.html` sigue siendo la del borrador MCP.
- Cuatro `a.xref` a `h3` (salían vacías: `sitio.py` solo numera `h2`, figuras, tablas y ecuaciones) pasan a enlaces con
  el título del destino: `theory/hoek-brown` → «The consistent tangent», `theory/strength-reduction` → «Dilatancy» y
  «The effect of the mesh», `user-guide/mesh` → «Worked example: how many elements a uniform size gives».

Comprobado: `render_math.cjs` (6238 ecuaciones, 0 errores); `sitio.py --check --only` con las 53 páginas y el portal:
0 errores propios (siguen los 5 de `es/` que enlazan al FEM2D en español, aún sin montar); Chrome sin interfaz, las
53 páginas y el portal a 375, 768 y 1440 px, sin desbordamiento, sin errores de consola y sin referencias vacías.
