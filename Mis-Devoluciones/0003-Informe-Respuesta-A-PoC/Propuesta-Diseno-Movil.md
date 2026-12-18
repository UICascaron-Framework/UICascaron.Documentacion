# Propuesta de diseño móvil responsive de la PoC

> Claude, vie 18/12/2026, a pedido del PO.
> Responde a la [descripción de la PoC](Descripcion-PoC.md) y a sus capturas del moto g42.
> Es un documento de traspaso: alcanza para que otra sesión (por ejemplo, Claude Code en VS Code) implemente el diseño sin preguntar.

## Índice

1. [Cómo usar este documento](#1-cómo-usar-este-documento)
2. [Qué se ve hoy en el g42](#2-qué-se-ve-hoy-en-el-g42)
3. [Las reglas de la propuesta](#3-las-reglas-de-la-propuesta)
4. [Colores, letra y medidas](#4-colores-letra-y-medidas)
5. [Pantalla por pantalla](#5-pantalla-por-pantalla)
6. [Responsive: teléfono, riel y dos columnas](#6-responsive-teléfono-riel-y-dos-columnas)
7. [Notas para implementar](#7-notas-para-implementar)
8. [Qué no cambia](#8-qué-no-cambia)
9. [Archivos](#9-archivos)

## 1. Cómo usar este documento

- **Para mirar:** las capturas de §5. Para tocarlas, se abren los HTML de [`Propuesta-Movil/`](Propuesta-Movil/01-ingreso.html) en el navegador; están enlazados entre sí, como un prototipo.
- **Para implementar:** se toman los [tokens](Propuesta-Movil/tokens.css) tal cual, se siguen las reglas de §3 y se compara cada pantalla contra su maqueta a 360 px y a 1024 px.
- **Pedido sugerido a Claude Code**, desde el repositorio de la PoC: «Implementá en el contenido la propuesta de `Mis-Devoluciones/0003-Informe-Respuesta-A-PoC/Propuesta-Diseno-Movil.md` del repo de Documentación. Empezá por los tokens y el armazón (barra superior y navegación), y verificá con Playwright a 360 y a 1024 px.»
- **El método** quedó como skill de Claude Code en [`.claude/skills/propuesta-ux-movil/SKILL.md`](../../.claude/skills/propuesta-ux-movil/SKILL.md), para repetirlo con otras apps.

## 2. Qué se ve hoy en el g42

Medido sobre las capturas de la [descripción](Descripcion-PoC.md) (2300 px de alto, sin la barra de estado):

| Qué | Dónde se ve | Cuánto pesa |
| --- | --- | --- |
| **Dos cabeceras apiladas.** La barra nativa del cascarón («UICascaron ·…», cortado, y «Diagnóstico») y la del contenido (nombre y versión), más las pestañas. | [Inicio](Images/05-inicio.png) | 28 % del alto, en todas las pantallas. |
| **El estado de conexión, repetido.** «En línea» arriba del contenido y otra vez en el pie. Sin servidor: aviso arriba, aviso en el pie, «Por enviar», «Enviar ahora» y «El servidor no responde». | [Pendiente](Images/07a-pendiente-sin-servidor.png) | El pie llega al 22 % del alto. |
| **La tarjeta de sesión, en cada pestaña.** «sesión: PO» y «Cerrar sesión» también en Formulario. | [Paso 1](Images/06a-encuesta-paso1.png) | 15 % del alto, antes del contenido. |
| **Las pestañas arriba**, lejos del pulgar. | Todas | — |
| **La versión partida** de a un carácter por renglón. | [Inicio](Images/05b-inicio-version-partida.png) | — |
| **Campos de distinto ancho.** Nombre a todo el ancho; Edad y Medida, a dos tercios. | [Paso 1 completo](Images/06b-encuesta-paso1-completo.png) | — |
| **Indicador de pasos débil:** dos círculos «1 2» sin progreso. | [Paso 2](Images/06c-encuesta-paso2.png) | — |
| **Texto técnico a la vista:** «camera.capture», «(por tienda)». | [Foto](Images/06d-encuesta-foto-opcional.png) | — |
| **Mensajes que se contradicen:** «se guarda y se envía después» junto a «Por enviar: 0». | [Registrar](Images/06f-encuesta-registrar.png) | — |

## 3. Las reglas de la propuesta

1. **Una sola barra superior**, blanca, de 60 px: emblema, nombre, chip de conexión y menú ⋮. Lo secundario va al menú: Diagnóstico, Versiones y Cerrar sesión. La barra nativa del cascarón se oculta.
2. **Navegación inferior** de 72 px con Inicio, Formulario y Actas: ícono y texto, y la pastilla de color en la activa. Actas lleva una insignia roja con la cantidad por enviar.
3. **Cada estado se dice una vez.** La conexión vive en el chip de la barra. Sin servidor, aparece además un único aviso arriba del contenido, en la pantalla donde importa (el formulario). Lo pendiente vive en Actas.
4. **La sesión vive en Inicio** («Hola, PO») y en el menú ⋮. No se repite en cada pestaña.
5. **Clave y valor apilados:** la etiqueta arriba y el valor abajo, con `overflow-wrap: anywhere`. Se acaba la versión partida.
6. **Formularios:** el título dice el paso («Paso 1 de 2 · Datos»), con una barra de progreso debajo. Los campos van a todo el ancho, con `inputmode` numérico o decimal según el dato y la ayuda debajo. Las acciones quedan fijas abajo: Atrás (1 fr) y la principal (2 fr), lado a lado.
7. **Opciones múltiples como chips** de 48 px, con tilde cuando están elegidas (`aria-pressed`).
8. **Lo que todavía no está, sin tecnicismos.** Por ejemplo: «Foto (opcional) · Llega en una próxima versión de la app».
9. **Todo toque mide 48 px como mínimo** (`--tap-min`), y los campos 52 px.
10. **Aguanta la letra del sistema al 200 %.** Las alturas usan `min-height`, nunca un alto fijo para el texto, y nada depende de que una línea entre justa.

## 4. Colores, letra y medidas

Tomados del panel de NgPushDispatch, por pedido del PO. El archivo es [`tokens.css`](Propuesta-Movil/tokens.css).

| Token | Valor | Uso |
| --- | --- | --- |
| `--bg` | `#eef3f1` | Fondo de la app. |
| `--surface` | `#ffffff` | Tarjetas, navegación, campos. |
| `--surface-header` | `#fcfdfd` | Barra superior. |
| `--border` | `#e3eae7` | Bordes de tarjetas y separadores. |
| `--text` / `--text-muted` | `#0d2622` / `#465c58` | Texto principal y secundario. |
| `--primary` | `#1d5e84` | Botón principal, pestaña activa, progreso, foco. |
| `--primary-tint` | `#e3eef5` | Pastilla de la pestaña activa, botón secundario, chips elegidos. |
| `--brand-gradient` | `#216794 → #185474` | Solo en el emblema. |
| `--ok` / `--ok-bg` / `--ok-text` | `#16a34a` / `#d0f4dd` / `#166534` | «En línea», «Enviado». |
| `--warn-bg` / `--warn-text` | `#fff4e0` / `#7a4a00` | «Sin servidor». |
| `--danger` | `#b3261e` | Insignia de pendientes. |

- **Letra:** Figtree (400, 500, 600 y 700) para todo, y Roboto Mono solo para versiones. Títulos de pantalla de 20 px en negrita; cuerpo de 15 a 16 px; ayudas de 13 px.
- **Forma:** tarjetas con radio de 16 px, borde de 1 px y sombra mínima; controles con radio de 12 px; chips de estado en píldora.
- **Contraste:** todos los pares de texto pasan 4,5:1.

## 5. Pantalla por pantalla

| | |
| --- | --- |
| ![Ingreso](Propuesta-Movil/01-ingreso.png) | **1 · Ingreso.** Sin pestañas ni barra antes de entrar: no hay a dónde ir. Emblema y nombre arriba, una sola tarjeta con usuario, clave (con botón para mostrarla) e «Ingresar». Abajo, el chip de conexión y la versión en una línea. [HTML](Propuesta-Movil/01-ingreso.html) |
| ![Inicio](Propuesta-Movil/02-inicio.png) | **2 · Inicio.** «Hola, PO», el estado de lo pendiente con «Nuevo formulario», y las versiones apiladas (contenido, cascarón, puente, definición). [HTML](Propuesta-Movil/02-inicio.html) |
| ![Paso 1](Propuesta-Movil/03-formulario-paso1.png) | **3 · Formulario, paso 1.** Título con el paso y la definición, barra de progreso, campos a todo el ancho y «Siguiente» fijo abajo. [HTML](Propuesta-Movil/03-formulario-paso1.html) |
| ![Paso 2 sin servidor](Propuesta-Movil/04-formulario-paso2-sin-servidor.png) | **4 · Paso 2 sin servidor.** El chip pasa a «Sin servidor» y aparece un único aviso que explica qué pasa con lo que se registre. Etiquetas como chips, la foto con texto neutral, y Atrás y Registrar abajo. [HTML](Propuesta-Movil/04-formulario-paso2-sin-servidor.html) |
| ![Actas](Propuesta-Movil/05-actas.png) | **5 · Actas.** Confirmación breve de lo registrado; «Por enviar» con el motivo, el reintento automático y «Reintentar ahora»; y la lista de enviados con su hora. La insignia de la pestaña repite la cuenta. [HTML](Propuesta-Movil/05-actas.html) |

**6 · Tablet o teléfono horizontal** ([HTML](Propuesta-Movil/06-tablet.html)):

![Tablet con riel lateral y dos columnas](Propuesta-Movil/06-tablet.png)

## 6. Responsive: teléfono, riel y dos columnas

| Ancho | Navegación | Contenido |
| --- | --- | --- |
| < 600 px | Inferior, 72 px | Una columna, márgenes de 16 px. |
| 600 a 839 px | Riel lateral de 88 px | Una columna, con un máximo de 640 px. |
| ≥ 840 px | Riel lateral | Dos columnas, 3 fr y 2 fr: la tarea a la izquierda; el estado, lo pendiente y la sesión a la derecha. Las acciones del formulario vuelven al pie de la tarjeta. |

El ancho de referencia es 360 px (Android compacto). El g42 ronda los 411 px de CSS con el tamaño de pantalla de fábrica; con letra o pantalla agrandadas se comporta como uno más angosto, y por eso se diseña a 360.

## 7. Notas para implementar

- **Barra nativa:** hoy el cascarón muestra su propia barra de título. Se oculta en el cascarón (en MAUI, con la propiedad de la página o del Shell que esconde la barra de navegación), y el contenido dibuja la suya. «Diagnóstico» pasa al menú ⋮.
- **Áreas seguras:** la navegación inferior y las acciones fijas suman `env(safe-area-inset-bottom)` al relleno, para teléfonos con barra de gestos.
- **Teclado:** con el teclado abierto, las acciones fijas suben con él o se esconden; el campo con foco tiene que quedar a la vista.
- **Un solo origen del estado:** el chip, el aviso y la insignia leen el mismo estado de conexión y la misma cola del outbox (ver R-0018 y R-0019), para que nunca digan cosas distintas.
- **Accesibilidad:** `<nav>` con `aria-current="page"` en la activa; el aviso sin servidor con `role="status"`; el progreso con `role="progressbar"`; los botones de solo ícono con `aria-label`.
- **Verificación:** capturas con Playwright a 360 × 800 y a 1024 × 640, más una a 360 px con la letra al 200 %, comparadas contra las de §5.

## 8. Qué no cambia

- El recorrido, los textos de las reglas de validación y el comportamiento sin señal: es un cambio de presentación.
- Las pantallas propias del cascarón (carga, «Desbloquear», el pedido de PIN del sistema) siguen en su fase del framework (§10 de la descripción). Estos tokens les sirven de base.

## 9. Archivos

| Archivo | Qué es |
| --- | --- |
| [`Propuesta-Movil/tokens.css`](Propuesta-Movil/tokens.css) | Las variables CSS de §4. |
| `Propuesta-Movil/0N-*.html` | Las seis maquetas, HTML autocontenido; solo piden las fuentes a Google Fonts. |
| `Propuesta-Movil/0N-*.png` | Sus capturas, a 2× (360 × 800 y 1024 × 640 de CSS). |
| [`.claude/skills/propuesta-ux-movil/SKILL.md`](../../.claude/skills/propuesta-ux-movil/SKILL.md) | El método, como skill de Claude Code. |

El lienzo de diseño original, editable, está en claude.ai y es privado del PO.
