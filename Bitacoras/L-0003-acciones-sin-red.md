# L-0003 · Acciones sin red: la política de la app, datos vigentes y «sólo consulta»

- **Qué:** los cinco faltantes de §6.6 del plan de creación (T1-6, paso 3c): consulta sí, alta que necesita el servidor no.
- **Fecha:** 2026-12-08, de 19:45 a 20:30 (hora de Argentina).
- **Código:** repo UICascaron, PR #8 (rama `t1-6/acciones-sin-red`).
- **Resultado:**
  - **La PoC recorre los cinco faltantes** en el emulador, con el cascarón real, y en un navegador, con el puente simulado.
  - **Autoprueba de datos: 7 de 10.** Los tres métodos del outbox dieron 0 filas porque al final del recorrido ya no quedaba nada pendiente: es una condición previa de la prueba, no una falla. Los tres se ejercitaron con filas durante el recorrido (ver «Autoprueba»).

## Entorno

| | L-0003 |
|---|---|
| Emulador | `fc-android-emu-hpdev`, Android 13 API 33 x86_64. Densidad 240 durante el recorrido y vuelta a 420 al terminar |
| APK | Debug android-x64 `com.uicascaron.demo`, compilado en i9dev con la imagen `fc-demo-build:f327f6144f9b`; contenido `1.0.0+5e34106` en la semilla |
| Receptor | En i9dev, puerto 8099, HTTPS con la CA de demostración. El emulador entra con el nombre completo del tailnet (Android no aplica dominios de búsqueda). Sirve el plan desde `Demo/referencias/plan.json` |
| Navegador | Chrome sin ventana, por MCP, sobre el contenido publicado con el puente simulado (`Testing/puente-simulado.js`) |
| Modo de ingreso | A3, sin OIDC, como L-0001 y L-0002 |

## Qué se hizo

Las acciones de la PoC están en la pantalla **Actas**. Las declara la app (`Shell/Hosting/AccionesDeLaApp.cs`):

| Acción | Clase | Requisito |
|---|---|---|
| `actas.alta` | SoloEnLinea | — |
| `actas.altaConPlan` | EncolableConDatosVigentes | plan bajado hace menos de 5 minutos (corto a propósito, para verlo vencer) |
| `jornada.terminar` | SoloEnLinea | outbox vacío |

Consultar las actas es leer documentos: no es una acción y nunca se bloquea.

## Recorrido en el emulador

| Paso | Qué se hizo | Qué se vio | Evidencia |
|---|---|---|---|
| 1 | Arranque limpio | Puente 1.4.0, contenido 1.0.0+5e34106, «Listo» | — |
| 2 | Con el servidor arriba: «Bajar el plan» y «Dar de alta» (AB123CD) | «Plan versión 1 bajado.», «Acta dada de alta.»; el receptor recibe `actas.alta` sin versiones de referencia (no las declara) | [captura](L-0003-acciones-sin-red/captura-1-alta-en-linea.png) |
| 3 | Se baja el plan otra vez y se apaga el receptor; «Dar de alta según el plan» (AC456EF) | Estado «El servidor no responde»; el acta queda guardada y encolada «con el plan versión 1»; «Terminé la jornada» bloqueado con «Queda 1 envío pendiente» | [captura](L-0003-acciones-sin-red/captura-2-sin-servidor-con-plan.png) |
| 4 | Se espera a que venza el plan, sin tocar nada | A los 5 minutos la guardia reevalúa sola: aparece **«Sin conexión: sólo consulta»** con los tres motivos (servidor, plan vencido, envío pendiente) | [captura](L-0003-acciones-sin-red/captura-3-plan-vencido-solo-consulta.png) |
| 5 | Se levanta el receptor | El sincronizador envía la fila encolada: el receptor la recibe con `versionesDeReferencia: {plan: 1}`; «Por enviar: 0» y «Terminé la jornada» habilitado | — |
| 6 | «Terminé la jornada» | «Jornada terminada.»; el receptor recibe `jornada.terminar` | [captura](L-0003-acciones-sin-red/captura-4-jornada-terminada.png) |

Registro de la app y de lo recibido: [logcat-recorrido.txt](L-0003-acciones-sin-red/logcat-recorrido.txt).

## Revisión independiente y verificación de los arreglos

Dos revisores leyeron el diff, uno de corrección y concurrencia y otro de contrato, seguridad y repo público. Lo que encontraron se arregló en el mismo PR (commit `ac1a8ca`):
- la clase nueva viaja como `encolable` en las evaluaciones (compatibilidad con contenidos anteriores al puente 1.4);
- antes de ejecutar el «terminé» se vuelve a contar el outbox en la base;
- la clave de idempotencia es de cada ejecución, no del documento, y se puede reusar para reintentar una SoloEnLinea sin duplicar;
- los avisos a la pantalla salen en orden;
- un reloj atrasado vence el plan;
- el receptor separa por dueño.

Después se repitió lo esencial en el emulador, con contenido `1.0.0+ac1a8ca`:
- con el servidor caído, el alta según el plan quedó encolada con el plan v1 y «Terminé» bloqueado por el pendiente ([captura](L-0003-acciones-sin-red/captura-5-arreglos-sin-servidor.png));
- al volver el servidor salió el pendiente: el receptor lo recibió con `{plan: 1}` y con una clave distinta del id del documento;
- «Terminé la jornada» quedó aceptado.

## Recorrido en el navegador (puente simulado)

Mismo caso, con las opciones del puente simulado (`?red=`, `?plan=vencido|no`):
- Sin red y sin plan: cartel «sólo consulta» con «Sin conexión · Faltan los datos de «plan»».
- Con el plan vigente, sin red: el alta según el plan se encola con su versión y «Terminé» queda bloqueado por el pendiente.
- Con el plan vencido: el cartel muestra los dos motivos.
- Consola del navegador sin errores.

## Autoprueba

`--ez fc_autoprueba true` al final del recorrido: **7 de 10** métodos de lectura con filas ([registro](L-0003-acciones-sin-red/logcat-autoprueba.txt)).
- Los tres del outbox (`ListarOutboxSinEnviarAsync`, `ContarOutboxAsync` y `ContarOutboxDeAsync`) dieron 0 filas, porque el recorrido terminó con todo enviado.
- No es una falla: la autoprueba necesita una fila pendiente, como en L-0002.
- La T1-6 no cambió la base: los conjuntos de referencia van en la colección reservada `_referencias` de la tabla de documentos.
- Durante el recorrido los tres métodos trabajaron con filas: el sincronizador sacó la fila encolada y la pantalla mostró «Por enviar: 1».

## Pruebas automáticas

- Compuerta de los pasos 0 a 4 en verde: Core.Tests 220, Update.Tests 102, Gate.Tests 71. Suma pruebas de la política por app, del endurecimiento (también como texto), de la vigencia (también con el reloj atrasado), del outbox vacío (también sin conteo) y de la clase que viaja por el puente.
- Contrato del puente 1.4.0 (MENOR): `acciones.ejecutar`, `referencias.actualizar` y `referencias.get`.
- El cascarón MAUI compila para android-x64.

## Sin verificar

- **El servidor no usó la observación por datos viejos.** El receptor anota cuando una acción llega con una versión de referencia más vieja que la vigente, pero en este recorrido el plan no cambió de versión.
- **El endurecimiento por manifiesto no se probó en el teléfono.** La PoC no lo usa; está cubierto por pruebas unitarias.
- **Con OIDC no se recorrió.** Las acciones de la app con sesión se recorren junto con el ingreso, como en L-0001 y L-0002.
