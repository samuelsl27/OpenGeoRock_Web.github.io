# 2026-12-29 · OGR Slip2D: qué capacidad da al anclaje helicoidal en arena

El manual atribuía a Perko (2009) la fórmula de la placa con toda la tensión vertical. Es al revés: la compara con 54 ensayos,
ve que da de más y la limita a dos diámetros de suelo (pp. 112–114, ec. 4.18). Corregido en los dos idiomas (RF-8 de la spec 013 de Slip2D).

- **Teoría, 3.10.4, «Helical anchors»**: fuera la atribución. Dice qué tres partes son decisión del proyecto: toda la tensión
  vertical en la placa, la rotura somera en cilindro (Perko describe un cono, pp. 158–161) y los cilindros sin coeficiente de empuje.
- **`note warn` nueva**: la fórmula crece sin límite y da de más en arena, del lado inseguro. Lleva las cifras de los ensayos y un cálculo a mano.
- **Nota de φ = 0**: decía que la placa vale 6.68 veces la resistencia sin drenaje; el programa le suma además σ'v.
- **Guía, 2.6.1**: aviso con enlace a la teoría.
- **Verificación y ficha de Slip2D**: una frase donde dicen en qué es fiable el programa.
- **Bibliografía**: `tsuha2010`, cotejada con Crossref.

La fórmula se cotejó con OGR-Core `v0.2.33` (el manual, 0.1.591) y `v0.2.21` (los instaladores, 0.1.549): es la misma. Las medias de los
ensayos se recalcularon con `v0.2.33`: 2.88 (Tsuha y Aoki, 18), 1.88 (Mitsch y Clemence, 13) y, en los 24 a tamaño real de Perko, 2.87 con
φ de su ec. 3.14 y 1.30 con φ y peso específico de su tabla 3.7.

La fuente española de `verification/index.html` (`../desarrollo/traduccion/`) iba por detrás de lo publicado; se puso al día antes de montar.

Lo que falta cuando el manual suba a una versión con el tope está en `../desarrollo/notas/pendientes-docs.md`.
