# Revisión de todas las gráficas

Rama `v5`, sin fusionar. Las 201 figuras dibujadas en SVG de la web (Slip2D 58, FEM2D 73, InfraBlock 25,
SupraBlock 29, Data 14 y dos de páginas generales), una por una sobre su imagen.

## Cómo

- `../desarrollo/herramientas/montaje_v5/figuras.mjs`, nuevo: con Chrome sin interfaz saca una imagen PNG de
  cada figura y avisa de textos fuera del lienzo, textos que se pisan y marcas de eje que no son lineales ni
  logarítmicas (muchos falsos positivos en figuras de varios paneles).
- Cuatro revisores miraron cada imagen junto al pie, el texto y el código del programa. Cada hallazgo se
  verificó antes de corregirlo, en inglés y en español, y las figuras tocadas se volvieron a capturar.
- Las 440 capturas de pantalla del programa no entran: no son gráficas dibujadas para la web.

## Errores de contenido

- InfraBlock, figuras 3.6.1 y 3.1.1: las flechas de kW, Sᵢ y de los ejes X, Y, Z no tenían punta (pedían un
  marcador que no existía). Ninguna otra página del sitio tiene una referencia así.
- SupraBlock, figura 3.7.1: el momento resistente Mr giraba en el sentido del vuelco; ahora se opone.
- FEM2D, figura 4.5.1: faltaba el anillo del caso 030 que describe el pie. Figura 3.11.1: el pie dice cuatro
  capas en tracción, como el dibujo. Figura 4.7.1: el pie avisa de que el caso 064 se dibuja en el borde.
  Figura 3.13.4: «ζ = 0.1», no «ξ».
- Slip2D, figura 3.3.1: el eje decía que la primera pasada para en 1.5; para en 0.4 y es la lista la que acaba
  en 1.5. Figura 2.2.1: una «W» sin explicar sobre el nivel freático, ahora ▽. Figura 3.5.1: σ̄, como el pie.
- SupraBlock, figura 3.1.3: el pie explica los puntos y que el eje del cono no se dibuja; figura 3.1.2: el
  círculo de fricción y la cara superior ya no tienen el mismo trazo.
- Data, figura 3.2.2: el pie describe los trazos que se ven; figura 3.2.1: «Hoek et al. 2002» en verde, como su
  curva, y el otro rótulo junto a la suya.
- InfraBlock, figura 3.3.3: «stable · FS ∞», como la tabla 3.6.1.
- SupraBlock: los pies ya no nombran scripts internos (`herramientas/suprablock_figuras/…`).

## Lo que se leía mal

Textos cortados por el borde (FEM2D 3.17.2 y Cam-Clay; InfraBlock 3.7.1; SupraBlock 3.8.2, 3.2.1 y la cota b de
3.5.1, que no se veía), rótulos tachados por curvas o líneas, y leyendas encima de los datos, en unas cuarenta
figuras: se movieron rótulos y leyendas o se amplió el lienzo, sin cambiar ningún dato ni el estilo.

## Sin cambiar (anotado en `../desarrollo/notas/`)

- Slip2D, figura 4.2.8 (caso 007): el arco rojo no llega a la superficie del terreno (le faltan unos 3 m por
  cada extremo); hay que redibujarlo desde la geometría del caso.
- Slip2D: el talud del inicio rápido se llama «two-layer slope» en tres figuras y tiene tres suelos.
- Rótulos con guion bajo o acento circunflejo en lugar de subíndices (q_f, q_max, ρ_d, e^…) y otros roces
  menores de rótulos con líneas que no impiden leerlos.

## Comprobado

`sitio.py --check`: 532 páginas, 0 errores, 0 avisos. `figuras.mjs` sobre las 104 figuras tocadas: sin textos
fuera del lienzo ni que se pisen. `check.mjs` limpio en las 76 páginas tocadas (inglés y español) a 375, 768 y
1440 px.
