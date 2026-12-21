# Slip2D: versión instalable y versión de desarrollo; respuestas a la lista de decisiones

Rama `v5`, sin fusionar. Samuel contestó el 2026-12-21 a lo que quedaba abierto en
`../desarrollo/notas/decisiones-para-samuel-2026-12-20.md`.

## Slip2D: no habrá release 0.1.591

La última release (v0.1.549) es la versión instalable; lo demás es desarrollo. La web lo dice así:

- `tools/site.json`: `programs.slip2d.docs_version = "0.1.591"`. `version` sigue en 0.1.549 (descargas, menús,
  catálogo).
- `tools/sitio.py`: `<span data-vdoc="PROG">` se rellena con `docs_version` (o `version` si no hay). La cabecera
  de cada página de un manual dice «Describes OGR Slip2D 0.1.591 · development» («Válido para … · desarrollo»)
  cuando las dos versiones difieren; para los demás programas no cambia nada.
- `docs/slip2d/index.html`: el manual describe la versión de desarrollo, 0.1.591, que es el código de GitHub;
  los instaladores son de la 0.1.549, y lo que el texto dice que llegó en una versión posterior solo está en la
  de desarrollo.
- `docs/slip2d/getting-started/installation.html`: la tabla 1.1.1 daba nombres de archivo de la 0.1.591, que no
  existen; vuelven a ser los de la 0.1.549. Los 8 222 tests son de la versión de desarrollo, no de la 0.1.549.
- `products/slip2d.html`: la ficha técnica se tomó de la versión de desarrollo (ya lista Janbu generalized) y
  de OGR-Core v0.2.33, no de la 0.1.549 con v0.2.21; «Documented 0.1.591 · development».
- `docs/slip2d/reference/mcp.html`: el comentario de `--version` ya no da un número fijo.
- `verification/index.html`: la etiqueta escrita a mano «Version 0.1.591» pasa a `data-vdoc` con
  «· development», igual que la frase de los tests.
- Las cajas de código siguen fijadas al commit `e3454f4` (la 0.1.591, HEAD de `main` de Slip2D), con OGR-Core
  v0.2.33. No hace falta pasarlas a una etiqueta.

## Respuestas

- 6: el repositorio de Slip2D es público desde la v0.1.59 (2026-08-07). La página de IA da la fecha del
  servidor MCP: «since 0.1.195, 24 September 2026».
- 8: son once. Sarma también suma la cohesión por succión (`sarma/wedges.py`, a través de `local_c_phi`), así
  que `theory/pore-pressure` dice «all eleven methods». «The other ten methods», más abajo, ya era correcto
  (son los once menos el ordinario).
- 13: la lectura del FS de diseño con norma es la de Samuel; `infrablock/theory/partial-factors` ya la da, sin
  cambios.
- Error 13 del inglés de FEM2D (§3.12.6): el código (`engine/model.py`, 5a0ac34, l. 1539–1543) rechaza un
  revestimiento o un enlace axial unido a un nudo que la junta XFEM divide en copias. La frase dice ahora eso,
  en inglés y en español.

## Comprobado

`traduccion.py comprobar` OK; `sitio.py --check` 532 páginas, 0 errores, 0 avisos; `check.mjs` limpio en las
94 páginas cambiadas (inglés y español) a 375, 768 y 1440 px.
