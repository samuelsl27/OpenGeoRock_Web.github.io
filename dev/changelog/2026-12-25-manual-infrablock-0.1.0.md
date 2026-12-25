# Manual de OGR InfraBlock: de 221c156 a la 0.1.0

El manual describe ahora la versión 0.1.0 (tag `v0.1.0`, con OGR CoreBlock v0.1.27), en inglés y en español.

- Textos: guía de usuario, teoría, tutoriales, verificación y referencia, contrastados con el código y las specs del
  tag. Apartados nuevos: importar propiedades (2.1.9), calcar un DXF o una imagen (2.2.7), ángulo de ápice de cada
  cuña (ec. 3.2.3), cuñas que caben en varios sitios, malla de agua con excavación que drena, parte de las juntas que
  se abre, desfase aleatorio de los bulones, valores característicos y de cálculo, y la evaluación del 2026-12-24.
- Limitaciones conocidas: fuera los hallazgos ya resueltos; quedan los defectos vigentes de la 0.1.0, las diferencias
  sin explicar y los comportamientos que conviene conocer.
- Cifras: recalculadas con la 0.1.0. Cambia el ángulo de ápice de las cuñas [2] y [7] del tutorial 1 (58.66°, antes
  56.50°), por la definición nueva. Los factores de seguridad y las presiones no cambian.
- Capturas `ib-*`: repetidas con la 0.1.0.
- Modelos descargables `infrablock-01` e `infrablock-02`: guardados con la 0.1.0 (formato 18), con los resultados al día.
- Enlaces y extractos de código fijados a `v0.1.0`; los de OGR CoreBlock, a `v0.1.27`.
- `tools/site.json`: se quita `docs_version` de InfraBlock. Ficha del producto y `AGENTS.md`: fuera las frases que
  decían que el manual describía el commit 221c156.

Fuentes: repositorio de OGR InfraBlock en el tag v0.1.0 (código, specs, README) y el informe de su evaluación.

No se tocó CSS ni JavaScript; el índice de búsqueda lo regenera `tools/sitio.py`.
