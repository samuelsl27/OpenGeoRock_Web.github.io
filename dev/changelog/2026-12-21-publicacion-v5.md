# Comprobación previa a publicar la v5

Pasos de `/publicar` sobre la rama `v5` (55 commits por delante de `main`, que no ha cambiado desde que salió la
rama: la fusión es directa).

- `/revisar`: hecho (`dev/changelog/2026-12-21-revision-final.md` y `2026-12-21-revision-graficas.md`).
- `node tools/render_math.cjs` y `python tools/sitio.py --check` sin `--only`: 532 páginas, 0 errores, 0 avisos;
  lo generado no cambia al regenerarlo.
- Datos: las releases publicadas son las de `tools/site.json` (Slip2D v0.1.549, Data v0.1.3, SupraBlock v0.1.0,
  comprobado con `gh release list`); FEM2D e InfraBlock, sin release, como dice la web.
- De punta a punta, en local: el buscador de la documentación se abre con «/» y responde en inglés y en español;
  el selector EN/ES lleva a la página gemela; el megamenú tiene los siete programas, con el icono de InfraBlock;
  las pestañas de la guía de instalación MCP cambian de panel; el cajón del índice de `docs/` se abre a 1000 px y
  se cierra con Esc; `404.html` carga con su estilo y sin imágenes rotas.
- Despliegue: `CNAME` es exactamente `opengeorock.org`; existe `.nojekyll`; ningún `PENDIENTE` en las páginas.
- Maqueta: `check.mjs` limpio en las 458 páginas que no son redirecciones a 375, 768 y 1440 px; `figuras.mjs`
  limpio en las 402 figuras SVG de los dos idiomas.

No comprobado: el sitio publicado (se mira después del push) y las 440 capturas de pantalla del programa una a
una.
