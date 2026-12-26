# Manual de OGR SupraBlock: puesta al día para la 0.1.1

Describe el programa en el commit `cdb2ab2` (con OGR CoreBlock 0.1.31), en inglés y en español.

- Teoría: sostenimiento (3.11) escrita de nuevo, con un bloque de referencia que se sigue a mano, los modos de rotura
  del bulón, el vuelco con bulones y el paso del factor de diseño a la malla. Apartados nuevos: agua embalsada que entra
  en las juntas (3.9.7), la grieta y la anchura de berma (3.5.5), resistencia a corte aleatoria y probabilidad de rotura
  a mano (3.14.2), qué dato pesa más (3.13.4) y qué cambia la longitud de las juntas (3.15.4). El ejemplo de Goodman y
  Bray (3.6) se rehace bloque a bloque.
- Guía: diálogos y opciones nuevas, con capturas nuevas o repetidas. Modelos de ejemplo en el inicio rápido.
- Tutorial 6, nuevo: diseño del sostenimiento de un desmonte, con su modelo para descargar.
- Referencia: formato 30, 88 operaciones de la API y 92 herramientas MCP.
- Corregido en 2.6.1 y en el tutorial 2: un bulón se acorta cuando su inmersión supera la de la normal al plano, no la
  del propio plano.
- Ecuaciones largas partidas para que quepan en el móvil. Bibliografía: Barrett y McCreath (1995).

Figuras: `desarrollo/herramientas/suprablock_figuras/v011_*.py`. Capturas: `capturas_v5/suprablock_011.py`,
`suprablock_tutorial06.py` y las de la 0.1.0. Textos de partida: `desarrollo/borradores/suprablock-0.1.1/`.

Comprobado: `sitio.py --check` sin errores; las 100 páginas cambiadas sin desplazamiento horizontal a 375 y 768 px;
ecuaciones y rótulos de figura a 375, 768 y 1440 px; mismos `id`, ecuaciones y cifras en los dos idiomas.

## 2026-12-26 · Fiabilidad, versión y descargas

La Revisión 03 terminó y Samuel decidió que la 0.1.1 sale con los cambios de la Revisión 02 y con una sola corrección de la
03: el vuelco con una anchura de berma dada (R03-01, commit `55fd76e` del programa).
La web dice en qué es fiable y en qué falla, con las mismas cifras que el README y las notas de la 0.1.1.

- **Fiabilidad y limitaciones conocidas (4.6)**, reescrita: en qué confiar, dónde falla, qué usar con cuidado, qué corrige
  la 0.1.1 y diferencias con otros programas.
- **Versiones**: OGR CoreBlock `v0.1.32`, la que fija ya el programa, en los textos y en los enlaces al código; 1898 tests en 223
  archivos; y las tres capturas del informe, hechas de nuevo con la 0.1.1 (`capturas_v5/suprablock_informe.py`).
- **Dos avisos más en la 4.6**: cuñas con grieta de tracción y longitud del talud dada (también en la 2.2, la 3.3, el índice, la
  ficha y la verificación general) y mallas de más de 600 bulones.
- **Regla de la anchura de berma en el vuelco** (3.6 y 4.7), con la de la R03-01. Las demás figuras y cifras con berma dada
  tienen la cara a 65° y no cambian.
- **Avisos cortos con enlace a la 4.6** en teoría, guía, inicio rápido, tutoriales 3, 4 y 6 y casos de verificación.
- **Metodología (4.1)**: tres revisiones. Los hallazgos de la Revisión 02 se cuentan como corregidos.
- **Instalación, ficha, portada, productos, IA, descargas y verificación**: versión 0.1.1, tres sistemas, seis archivos,
  88 operaciones de la API y 92 herramientas MCP.
- **Pie**: el de la rama `no-institution`, sin institución, en todas las páginas. El resto de aquella rama no está aquí.
- **`tools/sitio.py`**: admite una versión sin fecha, tamaños ni sumas. `--check` avisa mientras falten.

**Antes de publicar**: poner en `tools/site.json` la fecha, `bytes` y `sha256` de los seis archivos de la 0.1.1 y volver a
pasar `sitio.py`. Los enlaces a la etiqueta `v0.1.1` no funcionan hasta que exista la versión en GitHub.
