# Decisiones de la lista del 2026-12-20, aplicadas

Rama `v5`, sin fusionar. Samuel aceptó las recomendaciones de
`../desarrollo/notas/decisiones-para-samuel-2026-12-20.md`. Lo que cambia en la web:

## FEM2D: errores del inglés (12 de 13)

- Caso 073: cuatro celdas en español («fracción de U») pasan al inglés.
- `theory/rust-engine`: ×2.58 y ×2.45, como la figura 3.17.2 (antes ×2.56 y ×2.46).
- `theory/hoek-brown`, axisimetría: la frase de la deformación circunferencial, reescrita.
- `theory/thermal`, figura 3.14.1: «the three kinds of curve other than the table».
- Casos 063 y 064: «Not measured yet» en lugar de «Measured in nowhere yet».
- Casos 025 y 035 (y la descripción de la página): «Schwartz and Einstein».
- `verification/water-and-consolidation`: doce casos analíticos y la identidad del 040, no «thirteen».
- `verification/strength-reduction`: «referee» en los dos sitios que decían «arbiter».
- Caso 084: «a column of frozen water» en el título, el resumen y la guía térmica (antes «water» e «ice»).
- `verification/water-and-consolidation` y `constitutive-models`: notación ASCII a símbolos (φ, ν, ψ, γ, °,
  m³/s, 10⁻⁸, ×…), solo en el texto visible.
- En todo el manual, «six-noded» → «six-node» (y tres, cuatro, ocho) y «regularized» → «regularised».
- Queda el 13 (§3.12.6, «with a liner or a link on a node they separate»): hace falta saber qué quiere decir.

## Cajas de código sin «the reference»

`codigo_citado.py` admite `data-omit`: quita el bloque de comentario que contiene el texto dado, y el pie de
la caja dice «Some lines are left out here». Usado en siete cajas de Slip2D (`methods`, `pore-pressure` ×2,
`strength`, `search`) y Data (`criteria`, `critical-state`).

## InfraBlock

`user-guide/support.html` nombra la norma canadiense CSA A23.3 para τ = 0,2·√f′c. Sin entrada en la
bibliografía: el código no dice la edición.

## Comprobado

`traduccion.py comprobar` OK; `sitio.py --check` 532 páginas, 0 errores, 0 avisos; `check.mjs` limpio en
las 46 páginas cambiadas (inglés y español) a 375, 768 y 1440 px.
