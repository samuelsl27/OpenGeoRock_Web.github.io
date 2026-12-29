# 2026-12-29. OGR Slip2D: el manual al día con las versiones 0.1.592 a 0.1.629

El manual sigue describiendo la 0.1.591 (`docs_version`). Lo que cambió después va en presente y con su número, «desde la versión 0.1.6xx»
(decisión de la propietaria, 2026-12-29). El tope del anclaje helicoidal (0.1.629) ya tenía su propia nota.

## Qué cambia

- **1.3 La interfaz**: cómo se escriben los números (punto decimal, límites, aviso de lo que leían las versiones anteriores a la 0.1.592),
  motivo de las entradas en gris, símbolo de nivel de agua, autor y empresa en Preferences.
- **2.1 Proyecto**: límites de las tolerancias, unidades del retroanálisis, autor y empresa vacíos desde la 0.1.623.
- **2.2 Geometría**: lentes con Add Material Boundary, extremos que se prolongan, contornos que se cruzan o se tocan (apartado nuevo).
- **2.3 Materiales**: resistencias guardadas en una forma antigua y Adopt This Form (apartado nuevo); orden de las tablas.
- **2.5 y 3.9 Sismo**: registros de paso irregular, con sus ecuaciones y un ejemplo.
- **2.6 Soportes**: aviso sobre los tipos de soporte borrados con versiones anteriores a la 0.1.620; notas y unidades del retroanálisis.
- **2.7 Superficies**: los objetos de foco se dibujan. Corregido: la tangente filtra con la recta entera, no con el segmento.
- **2.8 Resultados**: cargar un cálculo más reciente, datos bajo el puntero, valores sobre la superficie, tabla del panel Slice Data, sólido
  libre con su polígono, factor por método y en función de λ, contornos del agua, leyenda, anotaciones y columnas de Raw Data. La 2.8.11 se
  llama ahora «Commands without effect».
- **2.10 Probabilístico**: aviso cuando las estadísticas son de un modelo anterior.
- **2.12 Informes e impresión**: vista previa a escala con cajetín (apartado nuevo) y vistas de Interpret en el informe.
- **3.1 y 3.3 Teoría**: peso de una dovela en un pie cóncavo; cuándo sale la línea de empujes de la masa y qué significa en cada método.
- **5.1, 5.4 e IA**: campos nuevos de las herramientas MCP, archivos que no abren en un núcleo anterior y el menú actual de Open WebUI.
- Cuatro capturas de la 0.1.629 en `assets/img/shots/slip2d/`.

## Comprobado

- Cada rótulo, límite y mensaje, en el código de la 0.1.629 (`ff9bb8d7`) y en el del núcleo que fija (v0.2.38).
- Las capturas salen del programa con el modelo del inicio rápido (`../desarrollo/herramientas/capturas_v5/slip2d_interpret.py`): Spencer da
  F = 1.290, y las dos curvas de λ se cruzan en 0.3434.
- La tabla de la línea de empujes (3.3.8), calculada para esta nota con la 0.1.629 en el círculo crítico de Spencer del modelo del inicio rápido.
  Las cifras del changelog de la 0.1.596 no se usan: no se pudieron repetir con el talud de demostración.
- Duncan, Wright y Brandon (2014), pp. 235-236, para la línea de empujes.
- `sitio.py --check` con 0 errores. Las 16 páginas en los dos idiomas a 375, 768 y 1440 px: el texto nuevo no se sale y no quedan ecuaciones
  sin dibujar. A 1440 px la caja lateral «Code cited on this page» se sale 7 px en tres páginas de teoría; ya pasaba en lo publicado.

## Sin comprobar

- El factor de Bishop del pie cóncavo (3.1.2), 0.9445 y 0.9458, y las fuerzas de Janbu de la nota de la 2.8.7 son las del changelog de la
  0.1.600 y de la 0.1.624; no se han vuelto a calcular. El peso de la dovela sí tiene un test que lo compara con el cálculo a mano.
- La figura 2.8.1 es de una versión anterior: no se ha rehecho.
