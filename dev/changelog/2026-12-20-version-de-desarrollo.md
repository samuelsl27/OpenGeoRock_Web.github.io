# La versión con instalador y la de desarrollo (2026-12-20)

Rama `v5`, sin fusionar. Criterio de Samuel: una cosa es la versión con instalador y otra el punto en
que va el desarrollo. La web no explica lo que está pendiente, solo en qué es fiable un programa y en
qué no, y dice que el código de GitHub es la versión de desarrollo, siempre la más reciente.

## Cambios

- `tools/sitio.py`: la caja de los programas sin instaladores (tarjeta lateral y fila de descargas)
  dice «No installers yet» / «Aún sin instaladores» y enlaza el repositorio como versión de
  desarrollo, en lugar de anunciar la primera versión en su página de versiones.
- Fichas de Slip2D, Data y SupraBlock: una frase que dice que el código de GitHub va por delante de
  los instaladores; el enlace «Source code» de la tarjeta lateral pasa a «Development version on GitHub».
- Fichas de FEM2D e InfraBlock: fuera los instaladores construidos y no publicados y la nota «No
  release»; la etiqueta de versión dice «development».
- Catálogo y familias: las tarjetas de FEM2D (94 casos, versión 0.0.179) e InfraBlock (0.0.0) al día;
  fuera la frase «el estado a 8 de diciembre»; la familia de elementos finitos ya no anuncia la
  teoría ni los tutoriales «in preparation»: enlaza el manual y sus tres tutoriales; la de materiales
  enlaza el tutorial de Data que ya existe.
- `ai/`: la nota de FEM2D e InfraBlock ya no habla de cambios antes de la primera versión.
- Manuales de FEM2D e InfraBlock: portada e instalación sin lo que falta de los instaladores (FEM2D:
  fuera «What has been built so far» y la nota sobre el plan; InfraBlock: fuera «Installers (with the
  first release)»), con la frase de la versión de desarrollo. Estos retoques no están en
  `borradores/`: hay que repetirlos si se vuelve a montar desde allí.

## Comprobado

- `traduccion.py comprobar`: OK en las 14 páginas.
- `sitio.py --check`: 532 páginas, 0 errores, 0 avisos.
- `check.mjs` a 375, 768 y 1440 px en las 30 páginas (inglés y español): limpias.
