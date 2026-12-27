# 2026-12-27 · OGR SupraBlock: aviso de la malla optimizada que no se recalcula

La página de fiabilidad y limitaciones conocidas (4.6), en los dos idiomas, avisa de otro defecto de la 0.1.1: en un
análisis probabilístico, o con varias mallas, cambiar el espaciado de una malla con la optimización marcada deja los
resultados anteriores como actuales, y «Compute» no los rehace. Lleva el modo de evitarlo.

- Apartado nuevo «Changing the spacing of an optimised pattern» (`#stale-spacing`) en 4.6.2.
- La línea de los análisis probabilísticos de 4.6.1 remite a él.

Comprobado con el código de las etiquetas `v0.1.0` y `v0.1.1`: las dos dan 1.484 donde lo correcto es 0.816, y al desmarcar
la optimización dan 0.816. En la ventana de la 0.1.1, el fallo sale en probabilístico; con varias mallas, solo por la API o
el servidor MCP. El código de `main` del programa ya lo corrige (`f8b8150`).
