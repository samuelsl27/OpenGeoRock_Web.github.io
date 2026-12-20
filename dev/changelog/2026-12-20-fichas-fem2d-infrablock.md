# Fichas de OGR FEM2D y OGR InfraBlock en formato v5 (2026-12-20)

Rama `v5`, sin fusionar. Las dos fichas de los programas en desarrollo (`products/fem2d.html`,
`products/infrablock.html` y su copia en `es/`) se rehacen con el esquema de la de SupraBlock: resumen
con lámina y cajetín, galería `.viewer` de ocho capturas, validación `.v-big` con tabla,
limitaciones, IA y API, tarjetas de la documentación y tarjeta lateral.

## Datos

- **FEM2D**: versión 0.0.179 (commit `5a0ac34`), tomados de su manual en esta web: 94 casos (74
  analíticos, 9 publicados, 3 identidades, 8 comparaciones), los 19 del banco cumplen con la 0.0.179,
  2968 tests (la última corrida con todos en verde, la 0.0.175), 149 operaciones, OGR Core 0.2.26 y
  OGR GUI 0.2.0 (`pyproject.toml` de `5a0ac34`). Sustituye a la ficha de diciembre, que decía 41 casos,
  la fase 4 a medias y «no documentation for it on this site yet».
- **InfraBlock**: 0.0.0 en el commit `221c156`, el que documenta su manual: 15 de 15 especificaciones,
  ejemplo de Hoek (2007), revisión 01 (94 % de unos 27 000 campos dentro del 0.1 %, 12 de 36
  hallazgos corregidos), 1198 tests en la última corrida completa, 108 herramientas MCP, OGR
  CoreBlock 0.1.19. Sustituye a la ficha de diciembre (7 de 15 especificaciones, 566 tests).
- Capturas: las del manual de cada programa; no se añade ninguna imagen.
- La descripción (`meta description`) de las dos páginas, puesta al día en los dos idiomas.

## Comprobado

- `traduccion.py comprobar`: OK en las dos.
- `sitio.py --check`: 532 páginas, 0 errores, 0 avisos.
- `check.mjs` a 375, 768 y 1440 px en las cuatro páginas: sin desbordamiento, imágenes rotas ni errores de consola.
