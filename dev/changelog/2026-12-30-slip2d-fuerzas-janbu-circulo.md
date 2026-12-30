# 2026-12-30 · OGR Slip2D: el círculo de las fuerzas de Janbu no era el crítico

La nota «Interslice forces before version 0.1.624» de `user-guide/results` (2.8.7) decía que E = −169 kN/m frente a 1916 salía en el círculo
crítico de un modelo de verificación. Las dos cifras son correctas, pero el círculo no es el crítico: es uno de los de la búsqueda. Venía así en el
registro de cambios de la 0.1.624.

## Comprobado

- Recalculado con el problema 059 del banco y Janbu generalizado: −168,9 y 1915,8 kN/m en el círculo de centro (−17,33; 53,00) y radio 55,76, con
  un factor de 0,9154. El crítico es el de centro (−43,13; 53,00), con 0,8385; ahí los dos cálculos coinciden. Pasa en 3 de los 184 círculos con
  fuerzas entre dovelas.
- También el pie cóncavo de la 3.1.2 (ejemplo 2 de Hammah et al., 2005), con el código de la 0.1.599 y de la 0.1.600: el peso de la primera dovela
  pasa de 0 a 1,2191 kN/m y el factor de Bishop, de 0,944491 a 0,945817. La página está bien.
- `sitio.py --check`: 536 páginas, 0 errores, 0 avisos.
