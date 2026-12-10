# R-0016 · Un gráfico SVG queda ilegible en el teléfono y no hay cómo pasarlo a lista

- **Lo abrió:** un panel de gestión, consumidor que no es un ejemplo. Lo escribe el framework a partir de la revisión de su maqueta (10/12/2026).
- **Versión:** paquetes 0.1.4, más los tokens de la 0.1.5 (guía de estilo).
- **Estado:** abierto. Entra con la hoja de paneles, en el tramo 2. El caso mínimo es público y está hecho de cero.

## Caso

Un gráfico de barras con `viewBox="0 0 760 170"` y rótulos de 11 unidades dentro del SVG, en un teléfono de 360 px. El gráfico ocupa unos 278 px de ancho, después de los márgenes y del relleno del panel.

## Esperado

- Los rótulos se leen, a 12 px como mínimo.
- En el teléfono, un gráfico denso se ofrece como lista, con el gráfico a pedido.

## Observado

- Los rótulos quedan en 11 × 278 / 760 ≈ **4,0 px**. Es una cuenta hecha desde el CSS: se mide en el navegador en la prueba de la hoja.
- Con los rótulos en HTML, fuera del SVG, el texto se lee, pero un gráfico de más de siete columnas sigue sin entrar en 360 px.
- La hoja no trae ningún mecanismo para cambiar de gráfico a lista. Una regla `@container` no abre ni cierra un `details`.

## Propuesta

En la hoja de paneles, un `.grafico` con cuatro piezas que emite el servidor:
- `.grafico__dibujo`: el SVG, con los rótulos en HTML;
- `.grafico__datos`: la tabla «Ver los datos en tabla», en su `details`;
- `.grafico__lista`: la lista del teléfono, que arma el consumidor porque es del dominio;
- `.grafico__ver`: un enlace a la página del gráfico, con desplazamiento horizontal.

**Pasos de ancho:** `grafico--min-560`, `--min-760` y `--min-1024`, cada uno con su `@container` literal, porque la condición no acepta `var()`. Por encima del paso se ven el dibujo y la tabla; por debajo, la lista y el enlace.
- Lo oculto va con `display: none`, así un lector de pantalla no lo lee dos veces.
- El consumidor elige el paso: ancho mínimo = ancho del `viewBox` × 11 / tamaño de fuente en unidades. También decide qué gráfico es denso.
- Se mide en Chromium y en Firefox antes de ofrecerlo.
