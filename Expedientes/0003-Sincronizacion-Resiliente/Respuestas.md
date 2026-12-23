# Respuestas · Expediente 0003 · las preguntas de la sincronización resiliente

Este documento asienta cómo quedaron las 14 preguntas (K3) de la [Propuesta](Propuesta.md) §6 y las 12 decisiones técnicas (K2) de su §5. Las contestó el PO el lunes 2026-12-21, en la conversación que transcribe el [Mandato](Mandato-2026-12-21.md), y las ordenó la [devolución 0005](../../Mis-Devoluciones/0005-Informe-Pendientes-UICascaron/Devolucion-Pendientes-UICascaron.md) (§4, §5 y §6).

## Índice

1. [Palabras](#1-palabras)
2. [El criterio que ordena las respuestas](#2-el-criterio-que-ordena-las-respuestas)
3. [Las 14 preguntas](#3-las-14-preguntas)
4. [Las decisiones técnicas](#4-las-decisiones-técnicas)

## 1. Palabras

- **K3:** una pregunta que decide el PO. No tiene respuesta por defecto: lo que depende de ella no se implementa hasta que se contesta.
- **K2:** una decisión técnica que toma la mesa y se avisa al PO; rige si no la objeta en el plazo del aviso.
- **Queda:** la respuesta asentada de cada pregunta, tal como la escribe la devolución 0005 §5.
- **Delegada:** una pregunta que el PO no contestó él. La dejó en lo que propone la devolución con el mensaje 5 del Mandato.
- **Ortografía corregida:** una cita del PO a la que sólo se le corrigieron el tipeo y las tildes, sin cambiar palabras. El literal crudo está en el Mandato §1.
- **Administrador:** quien configura cada app desde el panel. «Configurable por el administrador» quiere decir que la característica se enciende, se apaga o se ajusta por app, sin tocar el código.
- **Trayecto** y **RelevamientoVial:** las dos apps de ejemplo del framework. Trayecto es la encuesta de movilidad; RelevamientoVial, el relevamiento del agente que viaja en el auto.
- **Modo `Dispositivo`:** el modo sin cuenta, en el que el servidor sabe qué teléfono envía pero no qué persona.
- **D18:** la decisión de Trayecto que da de alta al encuestador con un código o con la cuenta del teléfono.

## 2. El criterio que ordena las respuestas

El PO pidió un criterio de diseño de las PoC (Mandato, mensaje 1) y dejó su orden en lo propuesto (mensaje 5). Queda así (devolución 0005 §4): cada característica es una pieza que se enciende o se apaga, la configura el administrador y se documenta con qué problema resuelve, cómo se activa, qué cuesta (batería, datos, espacio, seguridad) y qué pasa si se descarta. Por eso varias respuestas suman «configurable por el administrador» a lo que proponía la mesa.

## 3. Las 14 preguntas

La delegación de las preguntas 2 a 14 es el mensaje 5 del Mandato (10:31:18, `3ebfaf9f`): «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo» (ortografía corregida).

| # | Tema | Respuesta (Queda) | Quién decidió | Qué cambia en la Propuesta |
|---|---|---|---|---|
| 1 | Envío con la app cerrada, con cuenta | Configurable por el administrador, por app. Con cuenta va en la primera versión, con una credencial propia del teléfono que sólo sirve para subir a la bandeja y que el administrador puede revocar. Por defecto: encendido en RelevamientoVial y apagado en Trayecto. | El PO: mensajes 1 a 4. «lo de UICascaron - va en la primera versión» (mensaje 3) y «ahora sí, me confundí yo, trayecto apagada, y relevamientovial encendido, es así» (mensaje 4), ortografía corregida. | La credencial del teléfono pasa de diseño de la segunda versión a la primera; el aviso «abrí la app» deja de ser el único camino con cuenta. Se suman la revocación por el administrador y los valores por defecto de cada app. |
| 2 | Envío automático por defecto | Encendido, con «sólo con wifi» como sugerencia que la persona puede cambiar y sin «sólo datos» en Trayecto. En RelevamientoVial, encendido con cualquier red, como su envío con la app cerrada. Configurable por el administrador. | Delegada: mensaje 5. Lo de RelevamientoVial sigue la respuesta del PO a la pregunta 1. | Se completa RelevamientoVial (cualquier red) y se suma que es configurable por el administrador. |
| 3 | Encuesta tomada con una versión retirada antes de llegar | Entra marcada «versión retirada», no cuenta hasta que decide el administrador, y la persona ve «recibida, en revisión». | Delegada: mensaje 5. | Nada: rige la propuesta de la mesa. |
| 4 | Teléfono compartido | Varios usuarios por teléfono, cada uno con sus registros; el comprobante avisa los pendientes de otros y al cerrar sesión ofrece «enviar ahora». | Delegada: mensaje 5. | Nada: rige la propuesta de la mesa. |
| 5 | Días sin señal sin volver a ingresar | Lo fija cada app (configurable por el administrador), con aviso antes de vencer y al vencer. Valor inicial de la demo: 180 días sin uso, como dice el requisito de Trayecto. | Delegada: mensaje 5. | Se suma el valor inicial de 180 días. |
| 6 | Quién tomó el dato, en el modo sin cuenta | Va como dato del registro, sin dar permisos. En Trayecto es el encuestador dado de alta (D18); en RelevamientoVial, el agente. | Delegada: mensaje 5. | Se cierra la diferencia entre los jurados: el dato va en las dos apps. |
| 7 | Teléfono sin espacio con pendientes | Aviso en un umbral; nunca se borra lo pendiente; primero se frenan las capturas periódicas. Antes, medir cuánto ocupa una jornada. | Delegada: mensaje 5. | Nada: rige la propuesta de la mesa. |
| 8 | Duración máxima de un audio en la primera versión | Un tope de duración que permita subir el audio entero, con la cifra que mida la prueba medida del expediente ([Prueba-F2.md](Prueba-F2.md)); la subida reanudable, para el video de la segunda versión. | Delegada: mensaje 5. | Se fija de dónde sale la cifra: la prueba medida ([Prueba-F2.md](Prueba-F2.md)). |
| 9 | Cuántos días se guarda en el teléfono lo ya enviado | Hasta el «completo» del servidor, más los días que fije cada app (configurable por el administrador). | Delegada: mensaje 5. | Se suma que es configurable por el administrador. |
| 10 | Cómo bajan los cambios del servidor por defecto | RelevamientoVial se iguala solo al plan del servidor; Trayecto, a mano con aviso. Configurable por app. | Delegada: mensaje 5. | Se suma que es configurable por app. |
| 11 | Cuándo se pone en rojo el aviso de atraso | Los fija el administrador, medidos con la hora del servidor; cada app trae un valor inicial. | Delegada: mensaje 5. | Se suma el valor inicial por app. |
| 12 | Un registro incompleto, en el panel | Marcado para el administrador, fuera de totales y exportes. | Delegada: mensaje 5. | Nada: rige la propuesta de la mesa. |
| 13 | Desde cuándo un teléfono está «trabado» | Desde el último contacto del teléfono; la cifra se fija con el uso y es configurable. | Delegada: mensaje 5. | Se suma que la cifra es configurable. |
| 14 | Cerrar un registro al que le falta un adjunto que no va a llegar | Sí, con motivo y firma, distinto de un completo. | Delegada: mensaje 5. | Nada: rige la propuesta de la mesa. |

## 4. Las decisiones técnicas

Las 12 decisiones técnicas (K2) de la [Propuesta](Propuesta.md) §5 **rigen desde el 2026-12-21**. Su aviso vencía el miércoles 2026-12-23 a las 10:00; el PO las dejó en lo que proponía la devolución 0005 §6 con el mismo mensaje 5 del Mandato, y la devolución las asienta como aprobadas desde ese momento.
