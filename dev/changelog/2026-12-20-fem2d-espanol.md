# Manual de OGR FEM2D en español (2026-12-20)

Rama `v5`, sin fusionar. Las 53 páginas de `docs/fem2d/` (versión documentada 0.0.179, commit
`5a0ac34`) tienen ya su versión en `es/docs/fem2d/`, montada con `traduccion.py` desde
`../desarrollo/traduccion/docs__fem2d__*.es.html`.

## Commits

| Commit | Qué |
|---|---|
| `0275c63` | Referencia MCP y tutoriales 1 a 3. Desaparecen los cinco enlaces rotos de `es/ai/` y `es/examples/` |
| `e29edc0` | Inglés: la entradilla de `docs/fem2d/index.html` decía «version 0.1.549»; `<span data-v="fem2d">` |
| `2c2c304` | Portada del manual y primeros pasos |
| `b32fbe6` | Guía de usuario (15 páginas) |
| `9de9190` | Referencia: formatos de archivo, API de Python, línea de órdenes, notación y bibliografía |
| `b450913` | Manual de teoría (17 páginas), traducido en cinco sesiones paralelas con un glosario común |
| `bfae016` | Verificación (8 páginas) y etiquetas de caja de la notación |
| `8b0caed` | `sitio.py` completo: `hreflang` y selector de idioma de las páginas inglesas de FEM2D, FEM2D sin «En preparación» en la navegación de la documentación en español, índice de búsqueda y `sitemap.xml` |

## Cómo se hizo

- Glosario y títulos de sección comunes en `../desarrollo/traduccion/FEM2D-ES-v5.md` (restricción,
  revestimiento, bulón, fase, tensiones in situ, prueba, plastificar…). Las etiquetas de caja «What
  this means in practice» y «Worked example» quedan como «En la práctica» y «Ejemplo resuelto».
- Herramientas en `../desarrollo/herramientas/traduccion_fem2d/`: `ensamblar.py` (arma la página
  ES desde el cuerpo traducido) y `segs.py` + `mask.py` (textos únicos de las tablas largas, como la
  notación, con el marcado en línea enmascarado).
- `../desarrollo/traduccion/svg-sueltos.es.json`: el título del eje de las figuras de cocientes de
  la verificación («|error| / tolerancia»).
- Redacción pasada por la skill *humanizer*.

## Comprobado

- `traduccion.py comprobar`: OK en las 53 páginas.
- `sitio.py --check`: 532 páginas, 0 errores, 0 avisos.
- `check.mjs` a 375, 768 y 1440 px en las 53 páginas en español: sin desbordamiento, sin `a.xref`
  vacías, sin imágenes rotas ni errores de consola.

## Pendiente

- Errores del inglés que encontraron las sesiones de traducción (sin corregir, a la espera de
  decisión): en `../desarrollo/notas/` y en el informe de la sesión de montaje.
