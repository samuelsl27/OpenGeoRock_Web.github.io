# Manual de OGR InfraBlock (2026-12-20)

Rama `v5`, sin fusionar. Paso 3 del montaje de los borradores v5: el manual de OGR InfraBlock, escrito en
`../desarrollo/borradores/infrablock/` (fase 7; léase su `LEEME.md` y su `pendientes.md`), terminado según su sesión.

## Qué documenta

OGR InfraBlock 0.0.0, sin release, en el commit `20aa090` de `main` (2026-12-20), y OGR CoreBlock v0.1.19
(`8cbd52c`). Los enlaces al código van fijados a esos commits; cuando haya etiqueta se regeneran con
`codigo_citado.py refrescar --sha` (fase 9).

## Montado

- 41 páginas en `docs/infrablock/`: portada, 3 de primeros pasos, 12 de guía de usuario, 13 de teoría (34 cajas
  «How it is implemented»), 4 de verificación, 5 de referencia y 3 tutoriales.
- `tools/site.json` → `programs.infrablock.docs`: el árbol del borrador sustituye al esqueleto de la fase 2
  (títulos EN del `<!-- h1 -->` de cada página; títulos ES escritos aquí, para la fase 9).
- 34 capturas WebP (≤ 200 KB) en `assets/img/shots/ib-*.webp`; los dos modelos en
  `assets/models/infrablock-*.ogrib`; las 20 figuras SVG van en línea en las páginas.
- `reference/mcp.html`: la del manual, no la generada del borrador MCP montada en el paso 2. Cubre las 108
  herramientas (las 102 operaciones, en `python-api.html#operations`, y las seis del servidor) y explica además el
  trabajo en la ventana, la carpeta de trabajo, los trabajos largos y el registro en los clientes.
- Página de familia Cuñas y bloques: enlaces a la teoría y a los tutoriales de InfraBlock. Ficha de InfraBlock:
  enlace al manual en la tarjeta lateral.

## Cambios al montar (anotados en el `pendientes.md` del borrador)

- Tutorial 1 como `tutorials/01-d-shaped-tunnel.html` (el borrador lo llama `01-hoek-d-shaped-tunnel`): la fuente
  del caso está sin confirmar (decisión 1 de Samuel) y el nombre no la atribuye. En primeros pasos, «A published
  case» pasa a «A tunnel with three joint sets».
- Títulos de los apartados de los tutoriales sin «1. », «2. »: ya los numera `sitio.py`.
- 17 referencias `a.xref` a `h3`, cajas o apartados sin número salían vacías: enlaces normales con el título
  del destino.
- Un mensaje largo en `span.ui` desbordaba a 768 px: pasado a `<q>`. Título de la portada como el de los demás
  manuales.
- Los 13 `<!-- PENDIENTE -->` salen de las páginas a `../desarrollo/notas/pendientes-docs.md` (regla 6).

## Comprobado

`render_math.cjs` (6699 ecuaciones, 0 errores) y `sitio.py --check`: 0 errores (avisos: las páginas ES de la
fase 9 y las de los manuales aún sin escribir). Navegador integrado, las 41 páginas a 375, 768 y 1440 px: sin
desbordamiento horizontal, sin referencias vacías, sin imágenes rotas y sin errores de consola.

## Abierto antes de publicar (decisiones de Samuel, `pendientes.md` del borrador)

1. Fuente del caso del tutorial 1 (¿Hoek, *Practical rock engineering*?).
2. «Swellex» y «Split set», nombres de producto que muestra la interfaz.
3. Publicar o no el resumen de la Revisión 01 (`verification/independent-review.html`).
4. Seis entradas de la bibliografía sin cotejar del todo.
5. El README del programa dice que el repositorio es privado (la web lo da por público).

Además: la ficha `products/infrablock.html` conserva el contenido de diciembre y hay que rehacerla en el formato
v5, como la de SupraBlock; capturas sacadas de un árbol con cambios sin confirmar (rehacerlas con la versión
publicada); el español (fase 9).
