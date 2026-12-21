# Impacto en las apps · Expediente 0003 · Sincronización resiliente (tramo 1)

Este documento cuenta qué cambia y qué queda igual en las dos apps de ejemplo y en la guía de estudio que enseña la bandeja, si se adopta `Propuesta.md`. Las afirmaciones sobre la propuesta citan su línea como «Propuesta l. N». Las que tratan de una app citan su fuente por el nombre público y la línea.

## Índice

1. Palabras
2. Lo que queda igual en las tres
3. Trayecto
4. RelevamientoVial
5. La guía 7
6. Lo que esto suma a las decisiones
7. Lo que queda afuera

## 1. Palabras

| Palabra | Qué quiere decir |
|---|---|
| **Normalizado** | El documento de entrada de cada app: el problema, las reglas y las decisiones del PO, ya ordenados. |
| **Bandeja** | La cola del teléfono con lo que falta enviar (*outbox*): una fila por registro, con su clave y su dueño. |
| **Puente 2.5.0** | La versión del puente entre el contenido y el contenedor que trae la propuesta: sólo suma métodos y campos opcionales (Propuesta l. 45). |
| **`Completo`** | El estado que da el servidor cuando tiene los datos y todos los adjuntos de un registro (Propuesta l. 76-91). |
| **K3 n / K2-n** | Una pregunta al PO de Propuesta §6, por su número (l. 138-151), o una decisión técnica con aviso de Propuesta §5. |

## 2. Lo que queda igual en las tres

- **El contenido que ya existe sigue andando.** El cambio de puente es menor: todo lo nuevo es opcional (Propuesta l. 45). `outbox.sendNow` y `referencias.actualizar` «siguen como están» (l. 65) y `envio.fotos` se conserva como forma vieja (l. 79).
- **La toma no cambia.** La fila con clave y dueño, el reintento de 5 s a 10 min y la marca `.ok` por foto siguen (l. 45). La captura nunca se bloquea por el reloj (l. 63).
- **Lo que cambia sin tocar el contenido.** «Enviado» llega recién con el `Completo` (l. 79), y el archivo queda en el teléfono hasta ese momento (l. 82). Las apps lo heredan sin escribir código, pero el teléfono guarda más tiempo.

## 3. Trayecto

| Regla de la app | Qué cambia con la propuesta | Qué queda igual o qué espera |
|---|---|---|
| Sincronizar sube y baja, con «Datos sincronizados», «Sincronización incompleta» y «Última sincronización»; manual siempre y automática configurable (el normalizado de Trayecto, §4.1, D10, l. 103) | `sync.run` y el comprobante cubren los tres rótulos (Propuesta l. 62, 65). La «Última sincronización» pasa a llevar la hora del servidor (l. 63) | La clave única por encuesta ya existe (l. 45). El valor por defecto de la automática espera la K3 2 (l. 139), y el modo de bajada la K3 10, con «manual con aviso» propuesto para Trayecto (l. 147) |
| Se sigue tomando hasta sincronizar; el administrador acepta o no lo que llega fuera de período (§4.1, D5, l. 98) | Lo tomado con una versión retirada entra marcado y lo decide el administrador, no va a carta muerta (l. 70) | Coincide con D5, pero espera la K3 3 (l. 140) |
| Un nombre por situación, según la tabla de estados del PO (§4.1, D9, l. 102) | El estado nuevo «recibida, en revisión» (l. 70) no está en esa tabla | Hay que sumarlo a la tabla de la app cuando el PO conteste la K3 3 |
| El formulario vale para su período y una corrección rige desde la encuesta siguiente (§4.1, D1, l. 94) | La fila sale tal como se guardó (K2-2, l. 71) | Sin cambio para la app |
| Decide la hora de toma, «el teléfono fiscaliza», con una marca de fecha dudosa (§4.1, D6, l. 99) | El desfase con el servidor (l. 63) puede alimentar esa marca | La hora de toma sigue siendo la del teléfono. Se propone como K2-a (§6) |
| Configuración en dos capas: fija con candado o sugerida; sin señal rige la última recibida (§4.1, D12, l. 105) | Nada en este tramo: `sync.setAutomatic` contesta con un error cuando el administrador la fijó, pero eso llega en el tramo 2 (l. 65-67) | Queda para los frentes C y D (Propuesta l. 155) |

## 4. RelevamientoVial

| Regla de la app (el normalizado de RelevamientoVial, versión 1.2) | Qué cambia con la propuesta | Qué queda igual o qué espera |
|---|---|---|
| El plan de trabajo baja solo con internet; la app avisa si un proyecto quedó «listo para trabajar sin señal» y el panel ve si llegó y a qué hora (§4, l. 90). El cómo se difirió a esta investigación (§11, K3-2a, l. 238) | La bajada de referencias entra en `sync.run` y en el comprobante, que lleva la versión de cada conjunto (l. 62, 69). Se propone «igualar al servidor» para el plan (K3 10, l. 147) | La salida del equipo sin terminal de retiro queda para el tramo 2 (l. 155). Las teselas del mapa siguen siendo el pedido RP-1 (l. 175, 193) |
| La nota de voz va en la primera versión (RP-7, l. 200) y el video en la segunda; el video depende de la subida reanudable, que es imprescindible y va segunda en el orden (RP-8, l. 201; §5, l. 120) | En la primera versión llegan los topes separados, el vigía y el contador; la reanudable entera llega con el video (l. 101) | Si el audio entra en una sola subida lo decide la K3 8 (l. 145). El orden del normalizado (l. 173) no choca con Propuesta §4 |
| Capturas periódicas del asfalto, que pesan (§4, l. 92; R-8, l. 229) | Los archivos quedan en el teléfono hasta el `Completo` (l. 82), y hay un aviso de espacio libre (l. 84) | Qué hace la app con el teléfono lleno es la K3 7 (l. 144) |
| Cada agente marca «terminé» cuando subió todo lo suyo (§4, l. 83). Ninguna evidencia se pierde, y eso se cuenta desde la captura (CE-1, l. 212) | «Subió todo» pasa a querer decir `Completo`, con el manifiesto por adjunto (l. 76-91) | El criterio CE-1 queda igual; la propuesta le da la medida |
| Cerrar o vencer la sesión nunca borra lo pendiente (§6, l. 127). Ya era parcial la sesión de 7 días (l. 182) | Aviso antes de que venza la sesión y notificación al volver la red (l. 142) | La vida de la sesión la decide la K3 5 |
| Una capacidad nueva entra con su declaración y su uso en el mismo binario (§6, l. 127) | `notifications.local` declara un permiso (l. 53) | Entra en el binario que la usa, no antes |
| La batería es «rol de android» y al agente no se le avisa (§4, l. 96) | Sin exención de batería ni servicio en primer plano (K2-10, l. 57) | Coincide; enviar con la app cerrada espera la K3 1 (l. 138) |

Se propone sumar al normalizado de RelevamientoVial, en su tabla de pedidos al framework (l. 193-204), dos filas que salen de esta propuesta: la sincronización con comprobante y el paquete completo.

## 5. La guía 7

La guía 7 de la serie de guías de estudio lee el framework fijado en un commit (archivo `Aplicaciones-Moviles-UICascaron.md`, l. 101), así que nada de lo que enseña se rompe. Lo que queda viejo cuando salga el puente 2.5.0:
- **T-N13.6.2, la bandeja** (l. 4025, 4116): los tiempos y la fila siguen. Falta el comprobante y la hora del servidor.
- **T-N13.6.3, idempotencia y carta muerta** (l. 4245): una fila de una versión retirada deja de ir a carta muerta y pasa a «en revisión», si el PO lo aprueba en la K3 3.
- **T-N13.6.5, sesión** (l. 4873): la regla del dueño sigue. Se suma el aviso de pendientes de otros dueños (Propuesta l. 141).
- **T-N13.8.4, evidencias pesadas** (l. 6092): «hay reintento, no reanudación» sigue siendo cierto en la primera versión. El `Completo` y los topes separados son material nuevo.

## 6. Lo que esto suma a las decisiones

- **K3 nuevas: ninguna.** Trayecto espera las K3 2, 3, 4, 5, 6, 9, 10 y 11; RelevamientoVial, las K3 1, 2, 5, 7, 8, 9 y 10 (Propuesta l. 138-148).
- **K2 propuestas: dos.** K2-a: el desfase sólo enciende la marca de fecha dudosa de Trayecto (D6) y nunca cambia la hora de toma. K2-b: la guía 7 sigue fijada en su commit y, cuando se publique el puente 2.5.0, suma una nota «lo que cambia», con las cuatro secciones de §5.

## 7. Lo que queda afuera

El código de las apps no se leyó: el impacto sale de sus normalizados. Tampoco se miró iOS (Propuesta l. 157), ni la configuración remota del tramo 2.
