# Revisión final de la rama v5

Paso 6 del traspaso (`../desarrollo/RETOMAR-WEB-V5.md`), con el comando `/revisar` sobre todo lo que `v5` lleva
por delante de `main` (52 commits, 813 archivos). Rama sin fusionar.

## Corregido

- **Portadas de los manuales de FEM2D, InfraBlock y SupraBlock sin título.** Usan la maqueta de página del
  manual, y `sitio.py` solo rellenaba su región `dochead` en las páginas del árbol, así que salían sin `h1`,
  sin ruta y sin «Describes …». Ahora `docindex_head_html()` las rellena (en inglés y en español).
- **InfraBlock sin versión.** `site.json` no tenía `version`, y las cabeceras del manual decían «Describes OGR
  InfraBlock» sin número. Ahora es 0.0.0, la `__version__` del programa en el commit 221c156, la misma que ya
  daban la ficha y la portada del manual.
- **Logo de InfraBlock.** Terminado el 2026-12-20 en `../desarrollo/iconos/svg/ogr-infrablock.svg`; copiado a
  `assets/img/iconos/` y puesto donde la web usaba el cuadrado «IB» (megamenú, menú móvil, barra lateral de
  la documentación, catálogo, página de familia, ficha). AGENTS.md y la skill `diseno-web`, al día.
- **Tarjetas de Slip2D en el catálogo y en la página de familia.** Decían «Version 0.1.549 · Tests 8222», pero
  8222 es la cuenta de la versión de desarrollo. Vuelven a 7934, la del README de la 0.1.549 (como en `main`).

## Revisión de la lógica de textos y figuras

Cinco revisores (uno por manual, y otro para Data y las páginas generales) leyeron las páginas en inglés y las
contrastaron con el código de cada programa en su commit fijado. Cada hallazgo se verificó antes de corregirlo,
en inglés y en español.

- **FEM2D.** Figura 3.1.3: el triedro x–y–z de deformación plana era levógiro (z hacia el fondo); ahora z sale
  hacia el lector. En axisimetría «y = z» y «σzz = σθ» daban dos sentidos a la z: ahora «y (axis)» y «σθ is
  stored as σzz». La guía de juntas decía que la reducción de resistencia deja ψ igual; el código la reduce como
  φ (`joint.py`, `reduced`). En el bulón, τ es la fuerza que la barra transmite a la roca (la roca actúa con
  −τ, la q de la figura 3.11.3). Casos 076 y 089: el error es −0.13 % y −0.607 % (referencia antes que FEM2D).
- **Slip2D.** Figura 3.1.2: X_L y X_R estaban dibujadas al revés del convenio del programa (X positiva empuja
  hacia abajo en la cara de aguas arriba, `interslice.py`); invertidas y pie corregido. Janbu generalizado avisa
  de que su X tiene el signo contrario. En las ecuaciones 3.10.1 y 3.6.17, α es la inclinación geométrica de la
  cuerda (como la guarda el programa) y U_L, U_R son módulos. «All ten methods» ya decía once. Newmark: la
  resistencia se opone al movimiento relativo. Figura 3.8.1: d_ini y d_fin, como en la ecuación.
- **SupraBlock.** «Percent filled» en cuñas: la presión media sobre la cara entera es γw·p³·H/6 (solo se moja
  p² de la cara, `water/blocks.py`), y el plano de agua se acerca al vértice más bajo, no al punto del máximo.
  El caso de Miller con Barton-Bandis va sin ondulación. Figura 3.5.1: U en la resultante de su diagrama, a dos
  tercios del plano. Bulón del tutorial 2 a 26.11 m de la coronación por la cara (20 m por debajo). La raíz
  cerrada del vuelco supone juntas sin cohesión. El sismo con dirección dada es una opción de CoreBlock que
  SupraBlock no usa. La sección de rotura plana es la perpendicular a la coronación. Fisher: 18 % y 8 %. 185°
  es sur. Dos referencias cruzadas que apuntaban al capítulo equivocado.
- **InfraBlock.** El razonamiento del vértice de la cuña máxima estaba al revés (más cerca da una cuña menor;
  más lejos, un bloque infinito). Los códigos 100 y 011 acaban en la esquina del suelo y en un vértice de la
  bóveda, no los dos en el suelo. Rótulos m_A y m_B en la figura 3.3.2. La cuña del frente del tutorial 1 tiene
  FS 0.05: cae, no «barely holds». Las tensiones in situ coinciden con el libro dentro de 0.01. Una propiedad de
  junta creada con Add empieza con c = 0. La resistencia al corte de la gunita es pasiva; su peso, activo.
- **Data y páginas generales.** Las tarjetas de Slip2D con «Version 0.1.549» dicen 10 métodos (11 en la versión
  de desarrollo). FEM2D: 86 casos de validación y 8 comparaciones, no «94 validation cases». Clasificador USCS:
  nota de defecto conocido para los suelos orgánicos (el código solo da OL/OH bajo la línea A y con IP < 4).
  FEM2D 0.0.179, no 0.0.66. El catálogo nombra las 86 herramientas MCP de SupraBlock. Erm a GSI 100: 91 y 97
  GPa, y la ecuación de 2002 sí lee σci. Gráfico cuantificado del GSI: RQD/2 de 40 arriba a 0 abajo. «Marinos
  and Hoek (2000)».

Sin cambiar, por decisión o por duda (anotado en `../desarrollo/notas/`):
- InfraBlock: el aviso «can only raise its factor of safety» es fiel al programa, que da el mayor de los dos FS.
- FEM2D: la redacción de las fuerzas internas de juntas y barras («forces of the pair on the nodes»).
- SupraBlock: la procedencia del 8262.8 / 1.751 del ejemplo de Hoek y Bray, la tabla de notación 5.5.8, la
  fuerza en el pie del ejemplo de vuelco 1a.
- InfraBlock: el 1.3 a 1.5 «que recomienda Hoek» y el FS igual con 7 y 8 bulones del tutorial 3.

## Comprobado

- Estética: los cambios de `site.css`, `docs.css` y `site.js` son los de la v5 aprobada (`9cfeb8d`), la
  limpieza de numeración (`2d28e15`) y la regla de bordes de `.atlas` (`cf8e1de`, con OK).
- Lo generado es idempotente: `render_math` y `sitio.py` de nuevo no cambian ningún contenido.
- `sitio.py --check`: 532 páginas, 0 errores, 0 avisos.
- Ningún `PENDIENTE`, ningún `/cdn-cgi/`, ningún programa comercial nombrado; solo Google Fonts como dominio
  de terceros.
- `check.mjs` sobre las 458 páginas que no son redirecciones (y otra vez sobre las 87 tocadas en la revisión), a 375, 768 y 1440 px: desbordamiento, errores de
  consola, recursos que no cargan, referencias cruzadas vacías e imágenes rotas.

## Deuda que queda (baja)

- Saltos de encabezado del pie (`h5`) y de algunas tarjetas (`h4` tras `h2`), heredados de `main`.
- El selector de programas de la barra lateral de la documentación da la versión instalable de Slip2D
  (0.1.549) aunque el manual describa la 0.1.591; la cabecera de cada página sí lo dice.
