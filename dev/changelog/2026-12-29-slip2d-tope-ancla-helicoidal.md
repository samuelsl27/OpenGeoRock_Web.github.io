# 2026-12-29. OGR Slip2D: el tope en las placas del anclaje helicoidal

La propietaria pide que lo que ya tiene la versión de desarrollo esté en la documentación, aunque la instalable no lo tenga.

## Qué cambia

- **Teoría, 3.10.4**: apartado nuevo «Cap on the bearing of the plates», con la regla de OGR-Core v0.2.38 (Perko 2009, ec. 4.18), qué partes
  son decisión del proyecto, una figura, una tabla con los ensayos y una caja de código. El aviso «Known limitation» habla ahora de la forma
  sin tope y de las versiones anteriores a la 0.1.629. La nota de φ = 0 cubre las dos formas.
- **Guía, 2.6.1**: la propiedad «Plate Bearing», qué pasa con los archivos guardados y desde qué versión.
- **Guía, 2.6.4 y 2.8.11**: `Support Force Analysis…` solo enumera los soportes con la capacidad de sus propiedades; la fuerza la da
  `Support Force Diagram…`. La 2.6.4 decía que las dos la mostraban.
- **Referencia**: la clave `plate_bearing` en el formato de archivo y en `support_type_set`; Hansen (1970) y Vesić (1973) en la bibliografía.
- **Portada del manual**: describe la 0.1.591, el código de GitHub va por delante, y lo que añade una versión posterior lleva su número.
- **Verificación y ficha de Slip2D**: desde la 0.1.629, todo anclaje nuevo lleva el tope.

## Comprobado

- Las cifras de la figura y de la tabla salen de las funciones de OGR-Core v0.2.38
  (`../desarrollo/herramientas/slip2d_fig_ancla_helicoidal.py`). Las de «toda la tensión» coinciden con las que ya se habían publicado.
- Los rótulos, el valor por defecto, la clave del archivo y el aviso, contra el código y los tests de la v0.1.629 de OGR Slip2D (`ff9bb8d7`, en `main` de GitHub).
- Lo que hace cada una de las dos órdenes de Interpret, en `ogr_gui/interpret_window.py`, igual en `e3454f4` y en la 0.1.629.
- Vesić (1973), en Crossref; Hansen (1970), en TRID.
- `sitio.py --check` con 0 errores. Diez páginas en los dos idiomas a 375, 768 y 1440 px, sin desbordes.

## Sin comprobar

- El diálogo de la 0.1.629 no se ha abierto en pantalla para esta nota: se ha leído el código.
