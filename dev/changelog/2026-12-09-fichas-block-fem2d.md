# Fichas «en desarrollo» de OGR SupraBlock, OGR InfraBlock y OGR FEM2D (web v4, 2026-12-09)

Páginas nuevas `products/suprablock.html` y `products/infrablock.html`, y `products/fem2d.html`
rehecha con el diseño v4 (EN y ES). Ninguna lleva descargas: estado `.tag.dev`, marcador `.mk`
(SB, IB) en lugar de icono para los dos programas de bloques, y todas las capturas rotuladas
«Preview · in development». Familias según la clasificación nueva: SupraBlock e InfraBlock en
«D · Wedges and blocks» (fichas D-1 y D-2); FEM2D en «C · Finite elements» (ficha C-1).
Prosa revisada con las reglas del humanizer (sin rayas en la prosa, sin contrastes «X, no Y»).

## De dónde sale cada cifra

OGR SupraBlock (repositorio público, commit `d9229c7`, versión 0.0.0, sin release):
- Especificaciones hechas 001–005 de 17: `spec/completed/`, `spec/features/`.
- Validación: `tests/test_wedge_validation.py` (Hoek y Bray 1981: V 8262.8 m³, FS 1.751; Priest 1993,
  problemas 6 y 7: 45.201 y 81.741 m³; Kovári y Fritz 1976; Kumsar, Aydan y Ulusay 2000: 1.6325,
  0.7123, 2.0203) y `tests/test_planar_validation.py` (Hoek 2007 Sau Mau Ping; Sharma et al. 1993 y
  1995; Watts y West 1985: 0.364, 0.644, 1.260; Miller 1988, 96 FS). Tolerancias, las de cada test.
- 318 tests pasados y 1 omitido: ejecutados por nosotros el 2026-12-09 con
  `.venv\Scripts\python tests\_runner.py` (QT_QPA_PLATFORM=offscreen), OGR CoreBlock 0.1.2.
- Hoja de ruta: `../Block/00_ROADMAP.md` (siete fases, sin fechas).

OGR InfraBlock (repositorio privado, no enlazado; commit `933e10e`, versión 0.0.0):
- Especificaciones hechas 001–007 de 15 (la 007, agua en las juntas, está ya en `spec/completed/`).
- Validación: `tests/test_wedges_compute.py`, `test_wedges_reference04.py`, `test_wedges_solid.py`
  y `spec/completed/005-.../tasks.md` («Validación»): tutoriales y manual de teoría de un programa de
  referencia (sin nombrarlo) y casos cerrados.
- 566 tests pasados: ejecutados por nosotros el 2026-12-09, mismo procedimiento.

OGR CoreBlock (público, v0.1.2): `ogr_coreblock/orientation/stereonet.py` (igual ángulo e igual
área), `strength/models.py` (Mohr-Coulomb, Barton-Bandis, curva potencial).

OGR FEM2D (público; la web documenta la 0.0.66 de `tools/site.json`, commit `978b6ff`):
- 41 casos de validación (001–041; la carpeta 000 es la plantilla): `validacion/casos/*/esperado.json`.
- 101 operaciones de la API y del servidor MCP: contadas con `ogr_fem2d.api.OPERATIONS` sobre una
  copia `git archive 978b6ff`.
- 1854 de 1854 tests: mensaje del commit `978b6ff`. Banco 13 de 13: `docs/changelog/CHANGELOG_v0.0.37.md`.
- Caso 041 (SSR 1.145 frente a 1.138): `docs/changelog/CHANGELOG_v0.0.66.md`.
- Leyes, juntas, bulones, revestimientos, k(ψ): `ogr_fem2d/model/model.py`. Fases: `spec/constitution/roadmap.md`.
- OGR Data: FEM2D 0.0.66 no lee el formato de «Copy material» (comprobado por el coordinador).

## Capturas (todas del propio código de cada programa)

Scripts en `../desarrollo/herramientas/`, originales en `../desarrollo/capturas-raw/block/` y
`.../fem2d/`, WebP en `assets/img/shots/`:
- `vista_previa_suprablock.py` → `suprablock-ventana`, `-geometria`, `-juntas`, `-norma` (modelo por
  defecto del programa).
- `vista_previa_infrablock.py` → `infrablock-ventana`, `-juntas`, `-combinaciones`, `-info` (modelo
  propio: herradura r 5 m, trend 30°, juntas 45/180, 45/060, 45/300, 70/020, 30/240).
- `vista_previa_fem2d.py` → `fem2d-kirsch-modelo`, `fem2d-kirsch-interpret` (caso 005, motor Rust de
  la 0.0.66; σ1 en la pared 60.04 MPa frente a 60 MPa).
- Reutilizadas: `block-cuna-3d.webp`, `block-estereografica.webp`.
