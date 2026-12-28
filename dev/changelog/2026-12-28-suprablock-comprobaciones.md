# 2026-12-28 · OGR SupraBlock: avisos de las comprobaciones de la 0.1.1

La página de fiabilidad y limitaciones conocidas (4.6), en los dos idiomas, recoge todo lo que encontraron las
comprobaciones del 28 de diciembre de 2026. Todos los defectos están en la 0.1.1 publicada.

- Aviso al principio: en macOS el programa se cierra solo con un proyecto nuevo, y en la mayoría de los Linux actuales
  no dibuja la vista 3D.
- 4.6.2, tres apartados nuevos del lado de la inseguridad: bulones activos con una junta oblicua (`#active-oblique`),
  longitud de traza en la plana oblicua (`#oblique-trace`) y posición de la malla en la probabilidad de rotura
  (`#pattern-position`). 4.6.1 remite a ellos.
- 4.6.3, dos filas: persistencia en la plana con espaciado grande y junta mal nombrada en un aviso.
- Secciones nuevas: 4.6.4 macOS y Linux, 4.6.5 el informe y la impresión, 4.6.6 unidades, mensajes y pantallas pequeñas.
  «Qué corrige la 0.1.1» y «Resultados que difieren…» pasan a 4.6.7 y 4.6.8; las demás páginas citan ya esos números.
- 4.6.8, tres diferencias con otros programas: desfase vertical, búsqueda del espaciado y malla de 7.5 × 7.5 m en el vuelco.

Comprobado: `sitio.py --check` con 0 errores; la página a 375, 768 y 1440 px, sin desbordes ni errores en la consola.
Sin probar en un Mac ni en un Linux físicos: los fallos se vieron en máquinas virtuales.
