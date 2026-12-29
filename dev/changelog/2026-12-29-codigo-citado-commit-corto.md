# 2026-12-29 · «Código citado en esta página»: el commit, con siete letras

En la columna derecha de la documentación, cada entrada de «Código citado en esta página» escribía el identificador entero del commit: 40 letras
sin un espacio, 252 px en una columna de 230. Se salía por la derecha y aparecía una barra de desplazamiento horizontal. Pasaba en todas las
páginas con código citado: 67 en cada idioma, de los cinco programas con documentación.

- `tools/sitio.py` (`cited_html`) escribe ahora las siete primeras letras, como ya hacen las cajas de código del artículo («Pinned to commit
  e3454f4»). El enlace conserva el identificador entero. Una etiqueta de versión se escribiría completa, como antes.
- No cambian ni el CSS ni la maqueta. En las 134 páginas solo cambia ese texto, que es generado.

## Comprobado

- `sitio.py --check`: 536 páginas, 0 errores, 0 avisos.
- Las 134 páginas, comparadas con las publicadas: no cambia nada más que el identificador.
- En el navegador a 1440 px, las 134 páginas y sus 814 entradas caben en la columna. Por debajo de 1280 px la columna no se muestra; visto a 375
  y 768 px en 14 páginas de los cinco programas, en los dos idiomas.

## Seguimiento

- `sitio.py` sin `--check` escribe 56 avisos, todos en SupraBlock, de referencias cruzadas «sin destino numerado» que `--check` no da. Salen igual sin este cambio.
