# R-0014 · Un panel no tiene barra superior ni menú lateral, y sus ítems de navegación miden 18 px

- **Lo abrió:** un panel de gestión, consumidor que no es un ejemplo. Lo escribe el framework a partir de la revisión de su maqueta (10/12/2026).
- **Versión:** paquetes 0.1.4, más los tokens de la 0.1.5 (guía de estilo).
- **Estado:** abierto. Entra con la hoja de paneles, en el tramo 2. El caso mínimo es público y está hecho de cero.

## Caso

Un panel con un menú de cinco secciones, abierto en un teléfono de 360 px.

```html
<details open><summary>Secciones</summary>
  <ul><li><a href="/bandeja">Bandeja</a></li><li><a href="/dia">Día</a></li></ul>
</details>
```

## Esperado

- Una barra superior con el nombre del producto, la sesión y el botón del menú.
- Un menú lateral que en el teléfono se abre como cajón.
- Cada ítem de navegación con al menos 44 px de alto con puntero grueso, y 48 px en las apps (`--tap-min`).

## Observado

- La hoja del framework no trae ni barra superior ni menú lateral: el consumidor los arma con lo que tiene.
- Hecho con enlaces sueltos en una lista, cada ítem mide **18 px** de alto: lo que ocupa su línea de texto.
- Cuando el ítem es una clase con `min-height` y sin `box-sizing: border-box`, un `<a>` y un `<button>` de la misma clase miden distinto: **60 px y 44 px** (44 más 2 × 8 de relleno en el `<a>`).

## Propuesta

En la hoja de paneles:
- un armazón con `.topbar` y `.sidebar`, y el cajón para el teléfono;
- `.sidebar__link` con `min-height: var(--tap-min)`;
- `box-sizing: border-box` en la base, para que `<a>` y `<button>` midan igual.

Se mide en el navegador, a 360 px y a 1280 px.
