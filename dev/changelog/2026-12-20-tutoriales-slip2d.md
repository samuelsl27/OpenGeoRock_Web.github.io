# Tutoriales 3 a 5 de Slip2D e índice común de tutoriales (2026-12-20)

Rama `v5`, sin fusionar. Borrador `../desarrollo/borradores/tutoriales/` (sesión `web-v5-tutoriales`), terminado
según su `LEEME.md`; léase también su `pendientes.md`.

## Montado

- Tres tutoriales nuevos de OGR Slip2D 0.1.591 (`e3454f4`), los ejemplos 2, 3 y 5 de la página antigua:
  `tutorials/03-embankment-weak-seam.html` (terraplén sobre una capa débil, desde un proyecto vacío; Spencer
  0,991 y 1,184 con berma), `04-earth-dam-seepage.html` (presa con filtración estacionaria; Bishop 1,800) y
  `05-rapid-drawdown.html` (desembalse rápido como filtración transitoria; mínimo 1,469 el día 10). Añadidos al
  árbol de `site.json` con sus títulos ES.
- `examples/index.html` pasa a ser el índice común de los 18 tutoriales de los cinco programas, por familia, con
  componentes que ya existen (`.atlas`, `.sec-bar`, `.theory-list`). Conserva las anclas `#ex1`…`#ex5` de los
  ejemplos antiguos para los enlaces publicados.
- 29 capturas WebP (< 70 KB) en `assets/img/shots/slip2d/`. Sin modelos nuevos: enlazan los `ej0*.ogr` que ya
  publica la web.
- `products/limit-equilibrium.html`: la sección de ejemplos («They will become the first tutorials») pasa a
  tutoriales y enlaza los tutoriales 1, 4 y 5.

## Comprobado

`render_math.cjs` y `sitio.py --check --only` sobre las páginas de `docs/slip2d/`, el índice y la página de familia:
0 errores propios (los 2 conocidos de `es/ai/` hacia FEM2D). Sin referencias cruzadas a `h3`. Chrome sin interfaz a
375, 768 y 1440 px: sin desbordamiento.

## Cambio de CSS (con el OK de Samuel, 2026-12-20)

Con más de cuatro tarjetas `.atlas` (Slip2D y SupraBlock tienen cinco tutoriales) la primera de la segunda fila
heredaba el borde izquierdo de `.atlas > a + a`. En `assets/css/site.css`: `.atlas > a:nth-child(4n+1)` sin borde
izquierdo en escritorio (cuatro columnas) y, en la vista de dos columnas (≤ 1100 px), `nth-child(2n+1)` en lugar de
`nth-child(3)`. Comprobado con los bordes calculados a 1440, 1000 y 375 px en el índice y en la portada, que tiene
cuatro tarjetas y no cambia.

## Abierto

- Decisiones del programa del `pendientes.md` del borrador (§ B): casillas invisibles en tablas con el tema de
  Windows 11, tiempos de las etapas en segundos, el dren que no se asigna desde el diálogo.
- Los enlaces de la teoría de Slip2D a `examples/index.html#ex1`…`#ex5` siguen funcionando por las anclas antiguas;
  pueden apuntar a los tutoriales cuando se toque la teoría.
- El español de los tres tutoriales y del índice.
