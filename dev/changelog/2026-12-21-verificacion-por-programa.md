# Verificación: una pestaña por programa

Rama `verificacion-por-programa`. Petición de Samuel: la página `verification/` solo trataba OGR Slip2D; ahora
tiene un apartado por programa.

- Cabecera común («How we verify the programs») y la regla de «What counts as a reference», con ejemplos de
  varios programas.
- Pestañas (el componente `.tabs` de la guía MCP, sin `data-group`, así que se abre siempre en Slip2D):
  OGR Slip2D, OGR Data, OGR FEM2D, OGR SupraBlock y OGR InfraBlock. Sin JavaScript se ven todas; un enlace con
  ancla abre la pestaña que la contiene.
- Slip2D conserva todo lo que tenía (reevaluación, siete casos publicados, comprobaciones exactas, batería de
  tests), con las mismas anclas.
- Los otros cuatro llevan sus tres cifras grandes (`.v-big`), la tabla de lo que se contrasta con qué fuentes y
  enlaces a su capítulo de verificación. Cifras tomadas de las fichas y de los manuales, sin ninguna nueva.
- «Contributing a validation case» enlaza al repositorio de cada programa.
- Ficha de InfraBlock: la tolerancia del ejemplo de Hoek (2007) es 0.01 (decía «figures printed»), como en el
  manual desde la revisión del 21 de diciembre.
- No se tocó CSS ni JavaScript.

Comprobado: `sitio.py --check` (532 páginas, 0 errores, 0 avisos); `traduccion.py comprobar`; `check.mjs` en las
dos páginas, en inglés y en español, a 375, 768 y 1440 px; las pestañas con el ratón, con las flechas y con un
ancla (`#benchmarks` abre Slip2D).
