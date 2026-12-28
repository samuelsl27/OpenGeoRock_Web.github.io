# 2026-12-28 · OGR SupraBlock: aviso de macOS y Linux donde se descarga

Las páginas de descargas e instalación, en los dos idiomas, avisan de los fallos de la 0.1.1 en macOS y Linux, que hasta
ahora solo estaban en la página de limitaciones conocidas (4.6.4).

- **Descargas:** aviso bajo la tabla de archivos y frases en «Instalar OGR SupraBlock»: macOS se cierra solo, la vista 3D de
  Linux necesita una orden más y los paquetes piden glibc 2.35 o posterior.
- **Instalación (1.1):** aviso al principio, en macOS y en Linux, con la orden de `libstdc++`. RHEL 9 deja de figurar entre
  los sistemas que sirven, y openSUSE lleva su orden con `zypper`.
- Al publicar la versión que corrija estos fallos, quitar los avisos de las dos páginas junto con los de la 4.6.

Comprobado: `sitio.py --check` con 0 errores; las páginas entre 375 y 1440 px, sin desbordes ni errores en la consola;
los enlaces y anclas de las cuatro páginas. La orden de `zypper` se deduce de las pruebas en openSUSE Tumbleweed.
