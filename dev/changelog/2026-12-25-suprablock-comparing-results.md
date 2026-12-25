# Manual de OGR SupraBlock: comparar resultados con otros programas

- Página nueva, 4.7 «Comparing results with other programs», en inglés y en español: por qué el mismo talud puede dar
  otro factor de seguridad en otro programa. Lleva una tabla resumen, 15 ecuaciones y 12 figuras.
- La 4.7 describe el código de GitHub en `afcffcf` y dice, tema por tema, qué hace distinto la 0.1.0. El resto del
  manual sigue describiendo la 0.1.0.
- Apartados nuevos en la guía, con el rótulo «Development version»: diagramas de fuerza de los bulones (2.6.7) y cómo
  encontrar el sostenimiento que necesita un talud (2.8.3), con una figura cada uno.
- Enlaces a la 4.7 desde la 2.7, las páginas de teoría de vuelco, agua, sostenimiento, probabilístico y coeficientes
  parciales, y las limitaciones conocidas (4.6).
- Corregido en 2.6.4 y 3.11.9: en el vuelco, la 0.1.0 toma la fuerza del diagrama del bulón donde entra en la roca, y no
  solo su capacidad a tracción.

Las figuras salen de cálculos del programa (`desarrollo/herramientas/suprablock_figuras/comparar_datos.py` y
`comparar_figuras.py`), y las ecuaciones se contrastan con ellos en `comprobar_formulas.py`.

No se tocó CSS ni JavaScript; el índice de búsqueda lo regenera `tools/sitio.py`.

Comprobado: `sitio.py --check` y `render_math.cjs` en toda la web sin errores; las 10 páginas, en los dos idiomas, sin
desplazamiento horizontal a 375, 768 y 1440 px; buscador, selector de idioma y 404 en local. No comprobado: los tests del
programa, que no cambia.
