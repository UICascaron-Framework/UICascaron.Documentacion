# Refutador · Segunda parte · Panel y eventos

Clases: K1, técnica; K2, la decide la mesa; K3, va al PO. Versión corta: el tope obligó a escribir al 70 %.

## 1. Tabla consolidada

| # | Recomendación | Fuente | Clase | ¿Se sostiene? |
|---|---|---|---|---|
| P1a | El panel no escribe la capa «usuario»: la ve, sugiere o fija | `../Propuesta.md` §3.1 | K2 | comprobada (README §3) |
| P1b | «Volver a lo sugerido en este equipo» | propia | K3 | sin fuente externa |
| P1c | Equipo compartido: la capa «usuario» va por cuenta | Intune [P1] | K3 | no comprobada |
| P2 | «Todos» más etiquetas; el equipo suelto es una etiqueta de un miembro; excepciones con antigüedad y vencimiento | Intune [P1] | K2 | no comprobada |
| P3a | `config.acceso`: abierta, sólo lectura o cerrada | [W8] de la primera parte | K2 | refutada en la forma (§2.2) |
| P3b | Lo que siempre queda accesible: letra, tema, «qué ve la organización», versión, cerrar sesión | WCAG 1.4.4 [P3] | K3 | comprobada: «The scaling of content is primarily a user agent responsibility» (https://www.w3.org/WAI/WCAG21/Understanding/resize-text.html) |
| P3c | Destrabar desde el panel y no con una contraseña en el QR | [W13] | K3 | no comprobada |
| P4a | Vista por equipo con estados al estilo de Intune y el aviso «puede estar desactualizado» | [P1][P2] | K2 | no comprobada |
| P4b | Mostrar los valores que eligió la persona | preguntas 5 y 6 | K3 | comprobada: no está en la lista «Sí» (`../comisiones/voz-S.md` §2.6) |
| P4c | Rutas nuevas para la configuración y el reporte por equipo | `Program.cs` del receptor | K1 | no comprobada; coincide con la primera parte |
| E2.1 | Catálogo de eventos sin texto libre | `CapturaDeFallas.cs` | K2 | comprobada: hoy no se cumple (§2.7) |
| E2.2 | Los datos del sistema, una vez por reporte | `MotorWeb.cs:40-47` | K2 | no comprobada |
| E2.3 | `eventos.jsonl` de 2 × 64 KiB, repetidos contados, contador `descartados` | `ColaDeReportes.cs:105-110` | K1 | comprobada: el recorte no cuenta lo que quita |
| E2.4 | Acuse por la última `sec`, orden por prioridad, 16 KB por datos y 64 KB por wifi | [SUPUESTO] | K2 | refutada (§2.8) |
| E2.5 | Línea de tiempo y vista de flota; retención de 90 días | propia | K3 | sin fuente |
| E2.6a | Ruta del reporte aparte de la sincronización | `../Propuesta.md` §3.3 | K2 | refutada en parte (§2.5) |
| E2.6b | Reportar antes de sincronizar; con dos cierres seguidos, sólo reportar | `App.cs:29-31` | K2 | comprobada: la pasada de la cola corre al abrir |
| E2.6c | 128 bytes de estado propio para el cierre siguiente | ActivityManager | K1 | comprobada: «Maximum length is 128 bytes» y «DO NOT include sensitive information/data» (https://developer.android.com/reference/android/app/ActivityManager). Desde la API 30 |
| E2.6d | El silencio del equipo como señal; «compartir el diagnóstico» | propia; pregunta 5 | K2 | sin fuente |
| E2.6e | MetricKit en iOS | Apple [E15] | K1 | no comprobada. Que no está en `Demo/src`, sí |
| E2.7 | La pieza «Eventos del equipo» | README §3 | K2 | comprobada |

## 2. Refutaciones por caso

1. **El teléfono propio y el equipo de la organización.** P1b aplica la misma regla en las dos apps. En Trayecto, borrar lo que eligió la persona en su propio teléfono choca con la Confirmación A: ahí el administrador sugiere y no fija. Además, la voz P dice que no hay pantalla de usuario, y no es así: la maqueta de ajustes de Trayecto la dibuja el contenido, con Tema, «Sugerido (lo podés cambiar)» (enviar sólo con wifi y letra grande), Fijo y Diagnóstico. Mínimo: P1b como pieza, encendida en RelevamientoVial y apagada en Trayecto.
2. **La configuración bloqueada y la letra.** Para P3a, en modo `cerrada` el contenedor «reduce la pantalla». La pantalla es del contenido, así que el contenedor no puede reducirla: sólo puede negar `config.set` y exponer el acceso por `config.get`. Un contenido que no lea el acceso mostraría controles que no responden. Sin señal, destrabar desde el panel (P3c) no llega. Mínimo: la letra grande nunca fijable ni bloqueable, como el tema, y `config.set` responde con su motivo («fijo» o «cerrada»).
3. **200 perfiles por equipo.** P2 los mantiene el administrador o el encargado de la etiqueta. El riesgo está en la identidad: `instalacion.id` vive en la tabla `configuracion` (`IdentidadDelDispositivo.cs:14-24`). Al reinstalar la app, el id cambia. La excepción queda atada a un equipo fantasma y el nuevo cae en «todos». Mínimo: atar la etiqueta de un miembro a un alias que se da en el alta, y que el panel muestre «equipo nuevo que reemplaza a…». Si el id del sistema sobrevive a la reinstalación: [SIN VERIFICAR].
4. **Lo que el panel muestra sin que el equipo lo haya aplicado.** P4a ya tiene los estados Pendiente, Rechazado y No rige. Le falta uno: el contenedor aplicó la clave, pero el contenido viejo no la usa. El panel diría «Aplicado» y la pantalla no cambiaría. Mínimo: que el contenido declare qué claves usa, y un estado «el contenido no la usa».
5. **La falla que impide sincronizar.** La ruta aparte de E2.6a no salva tres casos: el mismo servidor caído, la sesión vencida o un TLS roto. Si el reporte usa la credencial de la sesión, cae junto con la sincronización. Hay otro riesgo: si `reportes.json` está corrupto y la pasada al abrir se cae, la app entra en un bucle de cierres al arrancar. Mínimo: el reporte va con la credencial de la instalación, que la revocación también corta (pregunta 7), y la pasada de la cola se protege igual que E2.6b.
6. **La app que se cierra al arrancar y el WebView que rompe el contenido.** El cierre anterior y los 128 bytes existen desde la API 30. El framework, en cambio, soporta Android 7 (E, punto 8): de la API 24 a la 29 sólo queda `AnotarSinManejo`, y lo que pasa antes de crear la captura se pierde. El WebView que rompe el contenido no cierra el proceso, y un contenido roto tampoco emite `fallaDelContenido`. Mínimo: un evento del contenedor, `contenidoNoListo` (el puente no recibió la señal de listo en N segundos), junto con `motorWebCambio`.
7. **Datos de la persona en los eventos.** Hoy el mensaje crudo viaja: `AnotarSinManejo` encola `excepcion.Message` y `ToString()` (`CapturaDeFallas.cs:42-44`), y el cierre inesperado encola además la descripción del sistema (líneas 70-73). La respuesta 5 del PO pide lo contrario. Otras dos fugas posibles: `Pantalla`, si la ruta lleva parámetros, y los códigos que publica el contenido, si no se valida su formato. Mínimo **K1**, porque cumple lo que el PO ya decidió: la cola lleva un evento sin texto libre y la `Falla` completa queda en el equipo.
8. **Semanas sin señal y por los datos del encuestador.** Con la rotación de 2 × 64 KiB se pierde lo más viejo, que suele ser la primera falla. Hay además un defecto de diseño en E2.4: si se ordena por prioridad y se confirma por la última `sec`, el equipo borra pendientes de `sec` menor que todavía no subieron. Y un tope por reporte no acota el mes. Mínimo: en la primera versión, orden por `sec` y acuse por la última `sec`, o acuse por rangos si se ordena por prioridad. Por datos móviles, además del tope por reporte, un tope por día.
9. **La hora del equipo mal puesta.** El evento usa la `fecha` del equipo. Mínimo **K1**: cada reporte lleva la hora del equipo y el servidor guarda el desfase. La línea de tiempo se ordena por `sec` y marca «hora del equipo desfasada N min». P4 ya usa la hora del servidor para el último contacto. Su columna «Desde» también debería usarla.
10. **El contenedor viejo.** P4a lo resuelve en el panel con «No rige». El contenido nuevo sobre un contenedor viejo lee un `config.acceso` indefinido. Mínimo: tratarlo como «abierta», y que el panel avise antes de aplicar: «N equipos con un contenedor que no aplica el bloqueo».
11. **Cruzar con el servicio de notificaciones (README §2).** A ese cruce le falta una clave común entre el registro de notificaciones y la falla. Las voces repiten lo que el servicio ya tiene (la versión, el último contacto) y no lo aprovechan. Mínimo **K2**: enviar `instalacion.id` como atributo del registro de notificaciones. Así el panel junta «la notificación llega o no llega» (señal del caso 5) con el último reporte. Que el servicio guarde la versión de la app: [SIN VERIFICAR]. El cruce agrega datos vinculables, así que se dice en «qué ve la organización» (pregunta 6).

## 3. Preguntas para el jurado

- **Q1. Bloqueo de la configuración.** Opciones: (a) P3a tal cual; (b) el contenedor niega `config.set` y expone el acceso, y el contenido dibuja los candados; (c) sólo el fijo por clave. Propuesta: (b), K2. Mínimo: `abierta` y `cerrada`, y `config.set` con su motivo.
- **Q2. Volver a lo sugerido.** Opciones: (a) para todas las apps; (b) como pieza por app; (c) no hacerlo. Propuesta: (b), K3, va al PO.
- **Q3. El equipo suelto.** Opciones: (a) un perfil por equipo; (b) una etiqueta de un miembro atada a un alias del alta. Propuesta: (b), K2. Mínimo: la lista de excepciones; el vencimiento, después.
- **Q4. Estados del panel.** Opciones: (a) los de P4a más «el contenido no la usa»; (b) sólo el valor pedido y el último acuse. Propuesta: (a), K2. Mínimo: Aplicado, Pendiente, Rechazado, No rige y «sin contacto desde».
- **Q5. Qué viaja de una falla.** Opciones: (a) como hoy; (b) el evento de E2.1 más `contenidoNoListo`. Propuesta: (b), K1. Mínimo: arranque, cierre anterior, falla sin manejar con su huella, sincronización, configuración aplicada, cambio del motor web y descartados.
- **Q6. Acuse y topes.** Opciones: (a) E2.4 tal cual; (b) orden por `sec`, tope por reporte y tope por día; (c) orden por prioridad con acuse por rangos. Propuesta: (b) en la primera versión, K2.
- **Q7. Cuando la sincronización falla.** Opciones: (a) la misma credencial; (b) la credencial de la instalación, los 128 bytes y el silencio como señal; (c) lo de (b) más el cruce con el servicio de notificaciones. Propuesta: (c), K2. Mínimo: (b) más `instalacion.id` en el registro de notificaciones.

## 4. Lo que vuelve al PO (K3)

1. **Volver a lo sugerido (P1b).** Un encuestador eligió «sólo con wifi» en la tableta de la organización y los datos no subieron durante semanas. ¿El administrador puede borrar esa elección? Propuesta: sí, como pieza encendida en RelevamientoVial y apagada en Trayecto, con aviso en la app.
2. **Lo que nunca se bloquea (P3b).** Una persona en el lugar, sin señal, no puede agrandar la letra porque la configuración está cerrada. ¿La letra grande nunca se fija ni se bloquea, como el tema? Propuesta: sí, junto con «qué ve la organización», el diagnóstico y el cierre de sesión.
3. **Cómo se destraba (P3c).** Con el equipo cerrado y sin señal, ¿se destraba sólo desde el panel? Propuesta: sí, y sin contraseña en el QR.
4. **El equipo compartido (P1c).** Dos encuestadores por turno usan la misma tableta. ¿La capa «usuario» va por equipo o por cuenta? Propuesta: por equipo en la primera versión, suponiendo un equipo por persona.
5. **Las elecciones de la persona en el panel (P4b).** No están en la lista «Sí» de la pregunta 5. ¿Se agregan? Propuesta: sí en RelevamientoVial y no en Trayecto. Amplía la pregunta 5, no la duplica.
6. **Cuánto retiene el panel (E2.5).** Propuesta: 90 días para los eventos. Toca la pregunta 6: la pantalla ya está decidida, el plazo no.

## 5. Descartes

Opciones descartadas:
- Escribir la capa «usuario» desde el servidor: borra quién eligió cada valor.
- El estado «Conflicto»: las etiquetas están ordenadas.
- Destrabar con una contraseña en el QR: va en claro [W13].
- Un perfil por equipo como tipo propio: duplica la resolución.
- Que el contenedor reduzca la pantalla de ajustes: la pantalla es del contenido.
- El mensaje y la pila en el reporte: contradicen la respuesta 5 del PO.
- Acusar por la última `sec` con orden por prioridad: pierde eventos.
- Que viaje la descripción del sistema del cierre: puede traer texto libre.

«No hay» de las voces:
- No aceptado: «la app no tiene pantalla de configuración» (P §1.5). La desmiente la maqueta de ajustes de Trayecto.
- Aceptado: el receptor no tiene rutas de equipos. Coincide con la primera parte.
- Aceptado: no hay contador de descartes. Comprobado en `ColaDeReportes.cs:105-110`.
- Aceptado: no hay MetricKit en `Demo/src`. Repetí la búsqueda y dio cero.
- Aceptados como observación, porque no deciden ninguna pregunta: Sentry y el texto de las migas, el tope de ocho de Crashlytics y la página de CommCare.
