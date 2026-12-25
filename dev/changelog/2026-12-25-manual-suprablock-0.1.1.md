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

Sin tocar, a la espera de la Revisión 03 y de la publicación: limitaciones conocidas (4.6), la ficha, la portada, las
descargas, el número de versión y los recuentos de herramientas en portada, productos e IA.
