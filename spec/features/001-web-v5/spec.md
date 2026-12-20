# [001] Web v5 «Atlas»: familias, fichas, descargas y andamiaje de los manuales

> **Qué** se construye. El **cómo** va en `plan.md`. Fase 2 del plan
> `../desarrollo/notas/plan-web-v5-2026-12-20.md`; diseño en `../desarrollo/propuestas/v5/`.

## Problema

El visitante llega a una web ordenada por familias de método, pero las familias no tienen página
propia, las fichas no dicen de un vistazo qué versión se documenta ni cómo descargarla, y la página
de descargas hay que tocarla a mano en cada versión. Los manuales de FEM2D, SupraBlock e InfraBlock
no tienen todavía sitio en la estructura.

## Alcance

Entra:
- [x] Diseño v5 elegido por Samuel el 2026-12-20 (maqueta B «Atlas», página de familia de la A,
      código sobre papel), sin letras de familia, sin numeración de cuaderno y sin rejilla.
- [x] Color de familia por tinte de estrato (OK explícito de Samuel, regla 1).
- [x] Cuatro páginas de familia (EN y ES).
- [x] Portada, catálogo, cinco fichas y descargas al formato v5 (fichas con su contenido de antes).
- [x] Botón «última versión» a `releases/latest` y matriz de instaladores con tamaño y SHA-256
      desde `site.json`; botón bloqueado sin release.
- [x] `sitio.py`: matriz, botones, páginas pendientes sin enlace, tutoriales sin número, «Code cited
      on this page», subapartados en el árbol.
- [x] Esqueleto del árbol de los manuales de FEM2D, SupraBlock e InfraBlock y grupo `tutorials`.

**No** entra:
- El contenido nuevo de las fichas y los manuales (fases 5–8), la página de IA y MCP (fase 4).
- El español de las páginas reescritas, salvo las páginas de familia (fase 9).
- La release de SupraBlock y su tabla de descargas (fase 9).
- El traslado de los ejemplos de Slip2D a `docs/slip2d/tutorials/` (fase 8).

## Datos que muestra

| Dato | Fuente exacta |
|---|---|
| Comandos MCP de FEM2D, SupraBlock, InfraBlock | `pyproject.toml` de cada repo, `[project.scripts]` |
| 75 y 40 herramientas MCP (Slip2D 0.1.549, Data 0.1.3) | las de la web v4 (`ogr_mcp/profiles.py`, `ogr_data/mcp_server/server.py`) |
| OGR CoreBlock v0.1.19 en SupraBlock e InfraBlock | sus `pyproject.toml` |
| Tabla «Which program» de Cuñas y bloques | README de SupraBlock (0.1.0) e InfraBlock (0.0.0) |
| Fuentes de la teoría de cada familia | citas `a.cite` de las páginas de teoría de Data y Slip2D |
| Afirmación del MCP, fechada | `../desarrollo/propuestas/v5/arquitectura.md` § 6 |
| Repositorios públicos | `gh repo view --json visibility` (2026-12-20) |

## Impacto visual

- [ ] Reutiliza solo componentes existentes → no requiere aprobación de diseño
- [x] Necesita componentes nuevos → **OK explícito de Samuel el 2026-12-20** (elección de la
      maqueta B y del color de familia; plan de la fase 2 aprobado el mismo día)

## Criterios de aceptación

- [x] `python tools/sitio.py --check`: 0 errores
- [x] `node tools/render_math.cjs` y `sitio.py` idempotentes
- [x] Sin desbordamiento horizontal a 375, 768 y 1440 px en las páginas tocadas (EN y una muestra
      ES), salvo el `.chat` de `ai/index.html` a 768 px, que ya estaba en la v4
- [x] Sin errores en la consola
- [x] Ninguna página muestra «§ 0X», «Sheet/Hoja 0X», la regla 1–8, códigos «A-1» ni letras de
      familia; la documentación conserva su numeración
- [x] Un programa sin release no tiene ningún enlace de descarga vivo
- [x] Imágenes nuevas < 300 KB, con `alt`, `width` y `height`
