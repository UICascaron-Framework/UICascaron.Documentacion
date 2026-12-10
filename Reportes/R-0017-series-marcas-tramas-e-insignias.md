# R-0017 · Faltan series, marcas, tramas y primitivas de gráfico, y la insignia tiene una sola tinta

- **Lo abrió:** un panel de gestión, consumidor que no es un ejemplo. Lo escribe el framework a partir de la revisión de su maqueta (10/12/2026).
- **Versión:** paquetes 0.1.4, más los tokens de la 0.1.5 (guía de estilo).
- **Estado:** abierto. Entra con la hoja de paneles, en el tramo 2. El caso mínimo es público y está hecho de cero. Los tokens de serie van a la fuente de tokens del framework.

## Caso

Un gráfico con cuatro series, barras en cuatro estados (hecho, estimado, tentativo y en pausa), una línea de «ahora», una banda sombreada y un hito con texto. Al lado hay una lista con insignias de cinco clases de asunto.

## Esperado

- **Cuatro colores de serie** con contraste de 3:1 contra la superficie (WCAG 1.4.11), distinguibles con deuteranopía y protanopía, que salgan de los tokens.
- **Marcas que no dependan del color:** llena, rayada, contorno y punteada.
- **Primitivas genéricas,** para no escribir CSS propio ni fijar colores desde el servidor: una línea de referencia con rótulo, una banda, un hito y arcos pendientes o cumplidos.
- **Insignias de tono:** neutro, info, éxito, advertencia y peligro. Además, tintas categóricas sin significado para las clases del consumidor.

## Observado

- Los tokens no traen ningún `--serie-*`, y la insignia tiene una sola tinta: la de la marca.
- **Tramas, medido en Chromium:**
  - `currentColor` dentro de un `pattern` toma el color de donde se define la trama, no de donde se usa: una barra «verde» con trama sale negra;
  - un `pattern` dentro de un SVG con `display: none` no se dibuja.
- **Clases de serie, medido en Chromium:** `fill: var(--c)` funciona por clase y como atributo. Firefox y Firefox para Android no están medidos.

## Propuesta

- **Tokens:** `--serie-1` a `--serie-4` en `estilo/tokens.json`, con sus pares de 3:1 en la lista de contraste y una medida con simulador de daltonismo. Sin esa medida, no se declaran.
- **Clases:**
  - series: `.serie-1` a `.serie-4`;
  - marcas: `marca--llena`, `--rayada`, `--contorno` y `--punteada`;
  - primitivas: `grafico__referencia`, `grafico__banda`, `grafico__evento`, `vinculo--pendiente` y `vinculo--cumplido`.
- **Tramas:** una trama neutra superpuesta, no una por serie. Queda por medir la alternativa, un `pattern` por serie con `fill: var(--serie-n)`.
- **Contrato de las `defs`:** la hoja trae las clases con `fill: url(#trama-…)`, y los `id` se publican fijos y únicos en la página. Las `defs` las emite el consumidor en un único SVG de 0 × 0, con `position: absolute`, `overflow: hidden` y `aria-hidden`, sin `display: none`.
- **Insignias:** `badge--neutro`, `--info`, `--exito`, `--advertencia` y `--peligro`, y además `badge--cat-1` a `--cat-5`. Las clases de asunto las asigna el consumidor en el marcado, y se distinguen también por la palabra.
