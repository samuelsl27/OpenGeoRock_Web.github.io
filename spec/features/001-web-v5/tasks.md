# Tareas — [001] Web v5 «Atlas»

## Preparación

- [x] `spec.md` y `plan.md` aprobados (plan de la fase 2, 2026-12-20)
- [x] Datos técnicos verificados contra los repositorios (skill `contenido-tecnico`)
- [x] OK explícito al diseño (maqueta B y color de familia, 2026-12-20)

## Implementación

- [x] Rama `v5`
- [x] `site.css`: borrar rejilla, regla, número de hoja, letras e índice por letras; capa v5
- [x] `docs.css`: `.impl-code`, `.cited`, `ol.subs`, `.pend`
- [x] `site.js`: `.prod-tabs` en el seguimiento de la sección activa
- [x] Parciales EN y ES: familias sin letra, rótulo enlazado, cuadrado de color, icono de SupraBlock
- [x] `site.json`: familias, InfraBlock público, icono, tutoriales y árboles nuevos
- [x] `sitio.py`: `dlmatrix`, `latest:clave`, `latestrow`, `.pend`, tutoriales, `.cited`, `ol.subs`
- [x] Limpieza mecánica EN, `es/` y fuentes de traducción (`limpiar_v5.py`)
- [x] Portada, catálogo, cuatro páginas de familia (EN y ES), cinco fichas, descargas
- [x] AGENTS.md, skill `diseno-web`, `dev/estructura-web.md`, LEEME de las propuestas

## Verificación

- [x] `node tools/render_math.cjs` y `python tools/sitio.py --check`: 0 errores
- [x] Servidor local y navegador integrado a 375, 768 y 1440 px, sin desbordamiento
- [x] Sin errores en la consola
- [x] Página temporal de teoría con `.impl-code` para probar `.cited`, `ol.subs` y `.pend` (borrada)

## Cierre

- [ ] `/revisar` y OK de Samuel para commitear en `v5`
- [x] Nota en `dev/changelog/2026-12-20-web-v5.md`
- [x] `dev/estructura-web.md` actualizado
