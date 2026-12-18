---
name: propuesta-ux-movil
description: Proponer un rediseño móvil responsive de una app a partir de capturas de pantalla: diagnóstico, tokens de color y maquetas HTML a 360 px y tablet.
---

# Propuesta de diseño móvil responsive

Se usa cuando hay capturas de una app (MAUI, Blazor, web) y se pide un mejor diseño móvil.
Ejemplo terminado: `Mis-Devoluciones/0003-Informe-Respuesta-A-PoC/Propuesta-Diseno-Movil.md` y su carpeta `Propuesta-Movil/`.

## 1. Leer
- Leer el informe o la descripción de la app y TODAS las capturas, una por una.
- Anotar el ancho real del dispositivo (por ejemplo, el moto g42 con 1080 px físicos) y el ancho de referencia para diseñar: 360 px.

## 2. Diagnosticar (medir, no opinar)
Por cada captura, anotar con porcentajes de pantalla:
- Cuánto alto se llevan la cabecera y el pie fijos (meta: menos del 20 % entre los dos).
- Información repetida (estado de conexión, sesión, título) en más de un lugar.
- Navegación fuera del alcance del pulgar (pestañas arriba).
- Texto que se parte mal (valores largos en tablas de dos columnas).
- Objetivos táctiles de menos de 48 px (--tap-min).
- Campos que no van a todo el ancho, o sin el inputmode que corresponde.
- Mensajes técnicos expuestos al usuario (nombres de capacidades, códigos).

## 3. Reglas del rediseño
- Una sola barra superior de 56 a 60 px: emblema, nombre, chip de estado y menú ⋮ para lo secundario (Diagnóstico, Versiones, Cerrar sesión). Ocultar la barra nativa del contenedor si duplica.
- Navegación inferior de 3 a 5 destinos, 72 px, con insignia de pendientes.
- Cada estado se muestra UNA vez: un chip en la barra y, si hace falta actuar, un aviso único arriba del contenido.
- Listas de clave/valor apiladas (etiqueta arriba, valor abajo) con overflow-wrap:anywhere.
- Formularios: barra de progreso, campos a todo el ancho, ayuda debajo, acciones fijas abajo (secundaria 1fr | primaria 2fr).
- Unidades en rem; tiene que aguantar la letra del sistema al 200 %.
- Responsive: menos de 600 px, navegación inferior; de 600 a 839 px, riel lateral de 88 px; desde 840 px, riel más dos columnas.
- Contraste de 4,5:1 como mínimo; nada de emoji como iconos (SVG de trazo).

## 4. Tokens (estética del panel NgPushDispatch, preferida por el PO)
Archivo completo: `Mis-Devoluciones/0003-Informe-Respuesta-A-PoC/Propuesta-Movil/tokens.css`.
```css
:root{
  --bg:#eef3f1; --surface:#fff; --border:#e3eae7;
  --text:#0d2622; --text-muted:#465c58;
  --primary:#1d5e84; --primary-strong:#154a6a; --primary-tint:#e3eef5;
  --brand-gradient:linear-gradient(180deg,#216794,#185474);
  --ok:#16a34a; --ok-bg:#d0f4dd; --ok-text:#166534;
  --warn-bg:#fff4e0; --warn-text:#7a4a00; --danger:#b3261e;
  --radius-card:16px; --radius-control:12px; --tap-min:48px;
  --font:'Figtree',system-ui,sans-serif;
}
```
Barra superior blanca con borde inferior; tarjetas blancas con borde de 1 px y sombra mínima; el color de marca solo en el emblema, los botones primarios y el elemento activo.

## 5. Entregables
1. Maquetas: un archivo HTML autocontenido por pantalla (360×800) más una de tablet (1024×640), enlazadas entre sí para recorrer el flujo.
2. Capturas PNG de cada maqueta con Playwright, a deviceScaleFactor 2, y una revisión de que nada desborde (scrollHeight contra clientHeight).
3. Un documento de traspaso: el diagnóstico con porcentajes, las reglas aplicadas, los tokens y qué cambia en cada pantalla, para que otra sesión lo implemente.
4. Si el código de la app es accesible: implementar los tokens como variables CSS en la hoja global, y verificar con Playwright a 360 y a 1024 px, con capturas antes y después.
