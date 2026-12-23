# Dictamen · Segunda parte · Panel y eventos

Este dictamen cuenta los votos de los cinco jurados (coherencia, costo, evidencia, impacto y riesgo) sobre las siete preguntas del refutador (`refutador.md` §3). En cada pregunta gana la opción con 3 o más votos de 5. Un agregado completa la opción ganadora sin cambiarla y ningún jurado se le opone; si la cambia, se anota como disidencia. La mesa no decide las K3: van al PO en la sección 3.

## 1. Tabla

| Q | Tema | Opción ganadora | Votos | Clase | Agregados | Disidencias |
|---|---|---|---|---|---|---|
| Q1 | Bloqueo de la configuración | (b): el contenedor niega `config.set` con su motivo y expone el acceso; el contenido dibuja los candados. Mínimo: `abierta` y `cerrada` | 5 de 5 | K2 (5 de 5) | `cerrada` nunca niega el `config.set` del tema, porque el PO ya decidió que el tema no se fija (coherencia). Lo que nunca se bloquea (K3 n.º 2) lo hace cumplir el contenedor desde la primera versión, no el contenido (impacto, riesgo). «Sólo lectura» queda para después (costo) | Ninguna |
| Q2 | Volver a lo sugerido | (b): una pieza por app | 5 de 5 | K3 (5 de 5): va al PO | Se borra la capa «usuario», sin escribir sobre ella (coherencia, costo). Aviso en la app antes de aplicarlo (impacto) y registro de la acción (riesgo) | Ninguna |
| Q3 | El equipo suelto | (b): una etiqueta de un miembro atada a un alias del alta. Mínimo: la lista de excepciones; el vencimiento, después | 5 de 5 | K2 (5 de 5) | La etiqueta de un miembro va primera en el orden (coherencia). La excepción cae al revocar el equipo o al darlo de alta de nuevo, y la lista muestra desde cuándo rige (riesgo). Mientras no haya vencimiento, el panel marca «excepción sin vencimiento» (impacto). Una prueba de reinstalación antes de cerrarla; hoy está [SIN VERIFICAR] (evidencia) | Ninguna |
| Q4 | Estados del panel | (a). Mínimo: Aplicado, Pendiente, Rechazado, No rige y «sin contacto desde» | 5 de 5 | K2 (5 de 5) | Los nombres tomados de Intune quedan [SIN VERIFICAR] hasta citar la página (evidencia) | Costo: que «el contenido no la usa» espere, porque obliga a cada contenido a declarar sus claves. Lectura del relator: esto cambia la opción, porque sin esa declaración «No rige» refleja sólo la pieza apagada, y riesgo llama a ese hueco (el panel da por aplicado lo que el contenido no usa) el riesgo mayor del panel |
| Q5 | Qué viaja de una falla | (b): el evento de E2.1 más `contenidoNoListo`, con el mínimo del refutador | 5 de 5 | K1: 4 de 5 para E2.1 (costo, evidencia, impacto, riesgo); 3 de 5 para `contenidoNoListo` | La huella es un código derivado de una sola vía, nunca texto de la pila (coherencia, riesgo; K3 n.º 7). Una prueba de que ningún texto libre cruza (riesgo). Cotejar cada evento del mínimo contra la lista «Sí» de la respuesta 5 (coherencia; K3 n.º 8) | Coherencia: K2 mientras el cotejo no esté hecho. Evidencia: K2 para `contenidoNoListo`, que no tiene fuente |
| Q6 | Acuse y topes | (b): orden por `sec`, tope por reporte y tope por día | 5 de 5 | K2 (5 de 5) | El contador de descartes entra en la primera versión junto con el tope (riesgo). «Qué ve la organización» muestra los dos topes, y el tope de datos rige aunque la red la maneje el sistema operativo (coherencia). Las cifras (16 KB, 64 KB, tope por día, 2 × 64 KiB) son [SUPUESTO] y se miden antes de fijarlas (evidencia) | Ninguna |
| Q7 | Cuando la sincronización falla | (c) con su mínimo: en la primera versión, (b) más `instalacion.id` en el registro de notificaciones. La vista que cruza las dos fuentes entra cuando se compruebe qué guarda el servicio de notificaciones | (b): 5 de 5. `instalacion.id`: 4 de 5 (evidencia lo condiciona a la K3 n.º 10). Cruce condicionado: 3 de 5 (costo, evidencia, riesgo) | K2 (5 de 5) | `instalacion.id` y el cruce figuran en «qué ve la organización» (coherencia, riesgo; K3 n.º 10). En la primera versión el silencio informa y no alarma (riesgo) | Ninguna. Coherencia e impacto toman el cruce sin condición, pero no se oponen a ella |
| — | Hallazgo con dueño (sin votos) | Hoy una falla sin manejar guarda el mensaje y el detalle crudos, y esa misma falla va a la cola de reportes (`Demo/src/UICascaron.Core/Fallas/CapturaDeFallas.cs:42-44`, voz E). Eso contradice la respuesta del PO a la pregunta 5: las fallas van con tipo y código, sin el mensaje ni la pila | — | — | Dueño: la implementación del reporte del equipo. Qué lo cierra: que nada con texto libre salga del equipo sin un diagnóstico pedido que la persona ve | — |

## 2. Puntajes

- **Coherencia, 4 de 5.** Respeta las dos capas, los perfiles ordenados, la forma del puente y el criterio de piezas. Resta un punto porque no dice que `cerrada` deja libre el tema y porque no coteja el mínimo de Q5 con la lista «Sí».
- **Costo, 4 de 5.** Cada pregunta trae su mínimo y reusa lo que existe: las etiquetas, el puente, la cola y las piezas. Resta un punto porque no estima el esfuerzo y porque suma dos contratos que pesan sobre todo contenido futuro: la declaración de claves (Q4) y el cruce de Q7 (c).
- **Evidencia, 3 de 5.** Hay refutaciones con archivo y línea, y dos citas oficiales literales. Pero 9 de las 21 filas están sin comprobar o sin fuente, nunca se abre la página de Intune y ninguna cifra viene de una medida.
- **Impacto, 4 de 5.** Resuelve casos del campo: el wifi que traba la subida, la letra bloqueada sin señal y los estados legibles. No dice cómo se entera la persona de un fijo o de un bloqueo, y la K3 n.º 4 supone un equipo por persona.
- **Riesgo, 3 de 5.** Cubre el bloqueo de la persona, el estado falso del panel y la privacidad de la falla. Quedan abiertos las excepciones sin vencimiento, el tope sin contador, el silencio sin fuente y el cruce de identidades.

Promedio: 3,6 de 5.

## 3. Para el PO

1. **Volver a lo sugerido (Q2, P1b).** En la tableta de la organización, la elección «sólo con wifi» dejó los datos sin subir durante semanas. ¿El administrador puede borrar esa elección? Propuesta: sí, como pieza encendida en RelevamientoVial y apagada en Trayecto. Borra la capa «usuario», avisa en la app y queda registrada.
2. **Lo que nunca se bloquea (P3b).** ¿La letra grande, «qué ve la organización», el diagnóstico y el cierre de sesión nunca se fijan ni se bloquean, como el tema? Propuesta: sí, y el contenedor lo hace cumplir.
3. **Cómo se destraba (P3c).** Con el equipo cerrado y sin señal, ¿se destraba sólo desde el panel? Propuesta: sí, sin contraseña en el QR.
4. **El equipo compartido (P1c).** ¿La capa «usuario» va por equipo o por cuenta? Propuesta: por equipo en la primera versión, suponiendo un equipo por persona. Si la tableta se comparte, las elecciones se atribuyen mal (impacto).
5. **Las elecciones de la persona en el panel (P4b).** Amplía la pregunta 5. Propuesta: sí en RelevamientoVial y no en Trayecto.
6. **Cuánto retiene el panel (E2.5).** Toca la pregunta 6. Propuesta: 90 días para los eventos. La cifra no viene de una medida.
7. **La huella de la falla (riesgo).** Toca la pregunta 5. ¿Un resumen de una sola vía calculado a partir de la pila, del que no se puede reconstruir la pila, queda fuera de «la pila» que excluye la respuesta 5? Propuesta: sí.
8. **Eventos del mínimo de Q5 fuera de la lista «Sí» (coherencia, condicional).** Si el cotejo deja alguno afuera, por ejemplo el cambio del motor web o el cierre anterior, ¿se agrega a la lista? Amplía la pregunta 5. Propuesta: sí, como lo pide la opción ganadora de Q5.
9. **Qué puede el encargado sobre su etiqueta (coherencia e impacto).** Toca la pregunta 4. ¿Puede crear la etiqueta de un solo equipo, cerrar la configuración o volver a lo sugerido? Propuesta: sólo el administrador, en la primera versión. El encargado lo pide y el pedido queda auditado.
10. **`instalacion.id` y el cruce con las notificaciones (Q7; evidencia y riesgo).** Es un dato vinculable nuevo que no está en la lista «Sí». Toca las preguntas 5 y 6. Propuesta: se agrega y se dice en «qué ve la organización», si el servicio es propio. Si el dato pasa a un proveedor externo, no se agrega, y sin él (c) no entra.
11. **Los eventos y el tope de datos (impacto).** Amplía la pregunta 2. ¿Los eventos entran en el mismo tope de KB? Propuesta: sí. Lo que no entra espera el wifi, y «qué ve la organización» lo dice.
12. **Android 7 a 9 (costo).** El cierre anterior y los 128 bytes existen desde la API 30. ¿La primera versión acepta perder ese dato debajo de la API 30, lo documenta y no construye un segundo camino de captura? Propuesta: sí.

## 4. Descartes

Opciones que el dictamen deja afuera:
- Q1 (a) y (c): un contenido mal hecho se saltea el candado, y la forma de P3a quedó refutada (refutador §2.2).
- Q2 (a): pisa la elección de la persona en todas las apps, contra la confirmación A en Trayecto. Q2 (c): deja los datos sin subir durante semanas.
- Q3 (a), un perfil por equipo como tipo propio: duplica la resolución.
- Q4 (b): no distingue «rechazado» de «apagado» y da por aplicado lo que el contenido no usa.
- Q5 (a), como hoy: el mensaje y la pila viajan crudos, contra la respuesta 5.
- Q6 (a): el orden por prioridad con acuse por la última `sec` pierde eventos. Q6 (c): la prioridad no le cambia nada a nadie en la primera versión; el acuse por rangos queda para cuando haga falta.
- Q7 (a): con la credencial de la sesión, el reporte cae junto con la sincronización (refutador §2.5).
- Además, del refutador §5: escribir la capa «usuario» desde el servidor (borra quién eligió cada valor); el estado «Conflicto» (las etiquetas están ordenadas); una contraseña en el QR (va en claro, [W13]); que el contenedor reduzca la pantalla de ajustes (la pantalla es del contenido); que viaje la descripción del sistema del cierre (puede traer texto libre).

«No hay» citados:
- Del refutador. No aceptado: «la app no tiene pantalla de configuración», porque la desmiente la maqueta de ajustes de Trayecto. Aceptados: el receptor no tiene rutas de equipos (coincide con la primera parte); no hay contador de descartes (`ColaDeReportes.cs:105-110`); no hay MetricKit en `Demo/src` (la búsqueda repetida dio cero). Como observación, porque no deciden ninguna pregunta: Sentry, el tope de Crashlytics y la página de CommCare.
- De los jurados, todos «sin fuente»: Q1 (b), que se deduce del diseño y se comprueba en el código del puente; P1b, sostenida sólo por la confirmación A; `contenidoNoListo` y el silencio como señal; las cifras de topes, rotación y 90 días; los estados de Intune, sin cita literal; el par en iOS de los 128 bytes; qué guarda el servicio de notificaciones. Ninguno decide en contra de una opción ganadora. Quedan como [SUPUESTO] o [SIN VERIFICAR], y la tabla dice qué cierra la mayoría de ellos.
