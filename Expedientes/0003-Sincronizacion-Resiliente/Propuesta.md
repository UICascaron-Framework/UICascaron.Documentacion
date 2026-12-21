# Propuesta · Expediente 0003 · Sincronización resiliente (tramo 1)

> Lo que la mesa propone sumar al framework UICascaron para que una app de relevamiento sincronice sin perder datos: cuatro capacidades con su contrato, el dictamen del jurado, las decisiones técnicas que se avisan al PO y las preguntas que decide el PO. Se apoya en `Informe.md` (lo encontrado, con sus fuentes), `comisiones/refutador.md` (las fallas de campo y las preguntas Q1 a Q8) y los cinco `comisiones/jurado-*.md`. Las palabras de `README.md` §1 e `Informe.md` §1 valen acá. Las rutas de código son del repositorio `UICascaron`.

## Índice

1. [Palabras](#1-palabras)
2. [Dictamen](#2-dictamen)
3. [Capacidades](#3-capacidades)
4. [Orden y costo](#4-orden-y-costo)
5. [Decisiones técnicas con aviso](#5-decisiones-técnicas-con-aviso)
6. [Para el PO](#6-para-el-po)
7. [Lo que queda afuera](#7-lo-que-queda-afuera)

## 1. Palabras

| Palabra | Qué quiere decir |
|---|---|
| **Dueño de una fila** | La identidad con la que se creó una fila de la bandeja: el usuario de la cuenta o, en el modo `Dispositivo`, el teléfono (`SincronizadorDelOutbox.cs:155-157`). |
| **Modo `Dispositivo`** | La sesión sin cuenta, que viene por defecto (ADR-0002, pieza B `Ninguno`). |
| **Trabajo de fondo** | Un trabajo de WorkManager con la condición «hay red», que Android corre aunque la app esté cerrada (`Informe.md` §3). |
| **Versión retirada** | Una versión de una definición de encuesta cuya fecha de retiro ya pasó en el servidor. |
| **Desfase** | La diferencia entre la hora del teléfono y la del servidor, tomada del encabezado `Date` de cada respuesta. |
| **Vigía de «sin avance»** | Un control que corta la subida de un adjunto si pasa un tiempo sin que se escriba ningún byte del cuerpo. |
| **Primera versión** | Lo mínimo para que Trayecto y RelevamientoVial salgan al campo; la segunda suma el video. |
| **Costo en grande** | **Chico:** una pieza del contenedor. **Mediano:** contenedor, puente y receptor. **Grande:** un protocolo nuevo de punta a punta. Sin días: nadie lo midió. |

## 2. Dictamen

Regla: en cada Q gana la opción con 3 o más votos de 5; sin mayoría, la del refutador con la disidencia escrita; una K3 queda como pregunta al PO con la propuesta de la mesa. Los cinco jurados (evidencia, impacto, costo, coherencia y riesgo) votaron la opción del refutador en las ocho preguntas y le dieron 4 de 5. Los agregados de la última columna los propuso uno o dos jurados, ninguno se opuso, y entran porque completan la opción ganadora sin cambiarla.

| Q | Pregunta | Gana | Votos | Clase | Agregados del jurado |
|---|---|---|---|---|---|
| Q1 | Envío con la app cerrada cuando hay cuenta | (a) en la primera versión; (c), credencial propia del teléfono, como diseño de la segunda | 5 de 5 | K3 | Comprobar el permiso de notificaciones (riesgo). Un solo trabajo de fondo hace este aviso y el de Q8 (coherencia, costo, impacto). Costo pide no diseñar (c) hasta medir cuántas filas quedan con cuenta y app cerrada |
| Q2 | Cuándo se borra un adjunto aceptado | (b) con el `Completo` del servidor | 5 de 5 | K2 | Aviso de espacio libre (riesgo) |
| Q3 | Fila de una versión retirada | (b) entra marcada y decide el administrador | 5 de 5 | K3 | El comprobante dice «recibida, en revisión» (impacto). Va a la vista de incompletos con otra marca (costo). Regla K2 propia: el contenedor manda la fila como se guardó (coherencia) |
| Q4 | Qué hora vale | (b) la del servidor, con el desfase y un aviso | 5 de 5 | K2 (umbral K1) | El mismo desfase al vencimiento de la sesión (riesgo, coherencia). El aviso también a la persona (impacto) |
| Q5 | Tiempo máximo del PUT de un adjunto | (c) conexión corta y corte por inactividad, con cifras medidas | 5 de 5 | K2 (cifras K1) | Vigía de «sin avance» en el cuerpo (evidencia). Contador de intentos por adjunto en Diagnóstico (riesgo) |
| Q6 | Recuperarse de un cambio de red | (a) B2 ya, cancelando el PUT en curso; B4 sólo después de E3 | 5 de 5 | K2 | Medirlo en un teléfono real (riesgo). La persona ve «reconectando» (impacto) |
| Q7 | Teléfono compartido | (b) filas por dueño, más el aviso de pendientes de otros dueños | 5 de 5 | K3 | El aviso al cerrar sesión ofrece «enviar ahora» (impacto). Hace falta una consulta nueva: el conteo de hoy sólo ve al dueño actual (coherencia) |
| Q8 | Sesión vencida con pendientes tras semanas sin señal | (b) notificación local al volver la red; (c), alargar la renovación, al PO | 5 de 5 | K2 (b), K3 (c) | El mismo trabajo de fondo de Q1. Aviso previo «tu sesión vence en N días» (impacto) |

## 3. Capacidades

Las cuatro se apoyan en lo que ya existe (`Informe.md` §5): la fila con clave de idempotencia y dueño, el reintento de 5 s a 10 min sin límite, la marca `.ok` por foto, el receptor idempotente y la red a cargo del contenedor. El puente sigue la convención del capítulo 02: métodos `<area>.<verbo>` en inglés, campos en castellano, y todo lo nuevo son métodos o campos opcionales, así que el puente pasa de 2.4.0 a **2.5.0, cambio menor** (capítulo 02, §2.6). El tipo `EstadoDeEnvio` del capítulo 02 §2.8 todavía es propuesta, no está en `TablaDeMetodos.cs`: el valor nuevo `enRevision` entra antes de implementarlo y no rompe a nadie.

### 3.1 La bandeja que sigue enviando con la app cerrada

- **Qué hace.** Un solo trabajo de fondo, único por app, espera la red y revisa la bandeja. En modo `Dispositivo` envía, porque no necesita token. Con cuenta no puede enviar: el token de renovación vive en memoria o sellado con la huella, y un trabajo sin pantalla no lo abre (`SesionDelUsuario.cs:17-20`, ADR-0002). Ahí cuenta los pendientes y publica él la notificación «hay N pendientes: abrí la app»; es el mismo aviso de la sesión vencida (Q8). No es una garantía de entrega: en Doze no corre y en App Standby tiene red «about once a day» (`Informe.md` §3).
- **Avisos que no dependen de la notificación.** Desde Android 13 la notificación pide permiso y «your app's notifications are off by default» (https://developer.android.com/develop/ui/views/notifications/notification-permission, abierta por el jurado de riesgo). Se pide en el uso, con el motivo antes (capítulo 02, P12), se comprueba con `areNotificationsEnabled()` y, si falta, la app y Diagnóstico muestran «sin avisos» y un aviso fijo dentro de la app.
- **Puente.**
  - `outbox.status` y `outbox.changed` suman los campos opcionales `otrosDuenos: int` (filas pendientes de otros dueños, sin datos de ellas) y `segundoPlano: "envia" | "avisa" | "apagado"`.
  - Capacidad nueva del catálogo `notifications.local` 1.0.0, que declara `android.permission.POST_NOTIFICATIONS`.
  - `notifications.status` → `{permitidas: bool}`; `notifications.request` → `{permitidas: bool}`, con el mismo trato de negado y negado para siempre que `camera.capture` (capítulo 02, §2.9).
- **Teléfono.** Lo de hoy (la fila, el dueño, los adjuntos en `envios/{clave}/`) más el registro del trabajo de fondo y la hora de su última corrida.
- **Receptor.** Nada nuevo: la idempotencia que ya tiene absorbe el doble envío si el trabajo de fondo y la app se cruzan (`FotosRecibidas.cs:46-47`; `RecepcionDeRespuestas.cs:61-98`).
- **Mínimo para la primera versión.** El trabajo de fondo con condición de red; envía sólo en `Dispositivo` y con cuenta avisa (sujeto a la K3 1); el permiso con la marca «sin avisos»; el contador de otros dueños con su consulta nueva (el conteo de `SesionDelUsuario.cs:705` sólo ve al dueño actual); el aviso al cerrar sesión con pendientes y el botón «enviar ahora». Sin servicio en primer plano `dataSync` y sin pedir la exención de batería (K2-10).
- **Costo:** mediano. Lo incierto es cómo obtiene un trabajo de WorkManager los servicios de MAUI sin pantalla (`[SIN VERIFICAR]`, vB 26). El paquete `Xamarin.AndroidX.Work.Runtime` existe para `net10.0-android36.0` (M4); sumarlo es una dependencia nueva que se consulta antes de instalarla. iOS no se miró.

### 3.2 La sincronización de subida y bajada con comprobante

- **Qué hace.** «Sincronizar» sube lo pendiente y baja lo que cambió: definiciones de encuesta, referencias (como el plan de trabajo de RelevamientoVial) y, desde el tramo 2, la configuración. Manual siempre; automática configurable en apagada, sólo con wifi, o con wifi y datos. Al terminar deja un comprobante con lo que subió, lo que bajó, lo que quedó pendiente y la hora **del servidor** (Q4). «Datos sincronizados» si no quedó nada; «Sincronización incompleta» con el motivo si no.
- **Hora del servidor.** El contenedor lee el encabezado `Date` de cada respuesta, guarda el desfase y lo usa en el comprobante, en la «Última sincronización» que ve el panel y en el vencimiento de la sesión, que hoy se calcula y se compara con la hora del teléfono (`Oidc.cs:131-135`, `SesionDelUsuario.cs:284`). Con un desfase sobre el umbral, la persona ve «revisá la hora del teléfono» y Diagnóstico lo anota. La captura nunca se bloquea por el reloj.
- **Puente.**
  - `sync.run {subir?: bool, bajar?: bool}` (los dos por defecto) → `{comprobante: Comprobante}`. Clase `SoloEnLinea`. Usa por dentro `outbox.sendNow` y `referencias.actualizar`, que siguen como están.
  - `sync.status` → `{ultimo?: Comprobante, automatica: "apagada" | "wifi" | "wifiYDatos", desfaseSeg?: int}`.
  - `sync.setAutomatic {red}` → `{automatica}`. En el tramo 2, si el administrador fijó el ajuste, contesta con un error y el motivo.
  - Evento `sync.changed` con el comprobante, al empezar y al terminar.
  - `Comprobante`: `resultado: "completa" | "incompleta"`, `motivo?`, `fin: long` (ms Unix, hora del servidor), `subidas: int`, `bajadas: {conjunto, version}[]`, `pendientes: int`, `otrosDuenos: int`, `enRevision: int`.
  - `EstadoDeEnvio.estado` suma `"enRevision"`: la fila llegó, el servidor la tiene, y decide el administrador (Q3). La pantalla dice «recibida, en revisión», no «enviada» ni «error».
- **Teléfono.** El último comprobante por dueño; el desfase y la hora de la última respuesta del servidor; la versión de cada conjunto bajado; las definiciones que tienen filas pendientes, aunque se hayan retirado (capítulo 02, §2.7, regla 3). Cada fila se manda tal como se guardó, sin pasarla por el contenido nuevo (K2-2).
- **Receptor.** El encabezado `Date` en toda respuesta; la bajada por versión que ya tiene el índice firmado; una fila de una versión retirada no va a carta muerta: se valida contra la versión con que se tomó, entra marcada «versión retirada», no se cuenta y la decide el administrador (K3 3; hoy va a carta muerta, `RecepcionDeRespuestas.cs:157-158`).
- **Mínimo para la primera versión.** `sync.run`, `sync.status`, `sync.changed`, la automática con sus tres valores, el comprobante con la hora del servidor, el desfase aplicado a la sesión, el aviso de hora y el estado `enRevision`. El valor por defecto de la automática y el modo de bajada son del PO (K3 2 y 10).
- **Costo:** mediano. La bajada nativa existe (`ClienteDelReceptor.cs:106-123`); lo nuevo es orquestar subida y bajada, el comprobante y el desfase.

### 3.3 La regla del paquete completo

- **Qué hace.** Un registro cuenta sólo cuando el servidor tiene sus datos y todos sus adjuntos, cada uno con los bytes y la huella que declaró el teléfono. Lo completo lo deduce el servidor, como ODK Central, y no una marca del cliente (A3, A4, P12: la marca `*isIncomplete*` de Collect no está en la documentación, `Informe.md` §6). Hoy el receptor acepta la respuesta antes que sus fotos y la lista como aceptada (`RecepcionDeRespuestas.cs:96-98`, `:121-129`).
- **Puente.** Nada nuevo para el contenido: el manifiesto lo arma el contenedor al guardar la fila, a partir de `envio.fotos`, que se conserva como forma vieja. El contenido ve el resultado en `EstadoDeEnvio` (`enviado` sólo con el `Completo`).
- **Teléfono.**
  - El manifiesto de la fila: por adjunto, `id`, `tipo`, `bytes` y `sha256`, calculados al guardar.
  - El archivo hasta el `Completo` del servidor, no hasta que se acepta (Q2); hoy se borra al aceptarlo (`AlmacenDeFotos.cs:124-130`). La marca `.ok` sigue evitando la resubida.
  - La fila pasa a `Enviada` con el `Completo`; con `faltan`, vuelve a subir sólo esos adjuntos.
  - Un aviso cuando el espacio libre baja de un umbral (K2-1; qué hace la app con el teléfono lleno es la K3 7).
- **Receptor.**
  - Estados `Incompleto`, `Completo`, `VersionRetirada` y `CartaMuerta`; contesta `{estado, faltan}` a la respuesta y a cada adjunto.
  - Verifica cada adjunto contra el manifiesto (bytes y huella), para todo tipo: hoy la comprobación estructural sólo cubre JPEG y un audio cortado se aceptaría (`FotosRecibidas.cs:34-36`).
  - Idempotencia en dos niveles: por clave y por `{clave, id}` con huella, como hoy.
  - «Sólo lo `Completo` cuenta» como campo nuevo o versión nueva de `GET /respuestas`, sin cambiar el sentido de `aceptadas`, porque quien ya lo consume vería menos registros sin aviso (P3).
  - Una vista de incompletos con lo que les falta y la marca «trabado» contada desde el último contacto del teléfono, no desde que llegaron los datos (EQ2).
- **Mínimo para la primera versión.** Todo lo anterior, porque el audio ya está en la primera versión de RelevamientoVial (`README.md` §5).
- **Costo:** mediano a grande. Lo caro es el servidor: el paso a `Completo` al aceptar el último adjunto no está diseñado para más de una instancia del receptor (refutador §2.5) y todavía no tiene dueño (§7).

### 3.4 La subida reanudable

- **Qué hace.** Un adjunto grande sube por partes y, si la red se corta, sigue desde la última parte confirmada. Va debajo del PUT de cada adjunto: el contenido no la ve. Los instrumentos estudiados no la resuelven (A5: en Collect la unidad es el archivo entero) y el protocolo del IETF que propone la voz E está `[SIN VERIFICAR]` (E33).
- **Lo que va antes, en la primera versión (Q5).** Hoy hay un tope de 20 s igual para JSON y fotos (`ClienteDelReceptor.cs:41`), y en red lenta una foto grande puede no salir nunca y reintentar para siempre (`Informe.md` §3; si el tope cubre el cuerpo está `[SIN VERIFICAR]`). Se separa el tope del JSON y el del adjunto; conexión con tope corto; un vigía de «sin avance» en la escritura del cuerpo, porque `AndroidMessageHandler.ReadTimeout` «applies to native input-stream reads, not to the total request duration» y no cubre la subida (https://learn.microsoft.com/en-us/dotnet/api/xamarin.android.net.androidmessagehandler.readtimeout, abierta por el jurado de evidencia); y un contador de intentos por adjunto. Las cifras salen de E5 y E6 de la prueba (medida m6, `Informe.md` §7).
- **Puente.** `EstadoDeEnvio` suma `adjuntos?: {id, bytes, confirmados, intentos}[]`, opcional, para mostrar el avance y el adjunto que no termina.
- **Teléfono.** Por adjunto: los bytes confirmados, la dirección de la subida y los intentos. El archivo queda hasta el `Completo` (§3.3).
- **Receptor.** Para la reanudable, aceptar partes con su posición y decir hasta dónde tiene; el protocolo se elige después de verificarlo.
- **Mínimo para la primera versión.** Los topes separados, el vigía, el contador y la medición. La reanudable entera, para el video de la segunda versión, salvo que el audio de la primera no entre en una subida (K3 8).
- **Costo:** grande para la reanudable; chico para los topes, el vigía y el contador.

## 4. Orden y costo

| Orden | Qué | Costo | Por qué en este orden |
|---|---|---|---|
| 1 | Paquete completo: manifiesto, estados del servidor, archivo hasta el `Completo` | Mediano a grande | Es la única pérdida sin arreglo (Q2) y el audio llega en la primera versión |
| 2 | Topes del adjunto, vigía y contador, con las cifras de E5 y E6 | Chico | Sin esto una foto grande en red lenta no termina |
| 3 | Sincronización con comprobante y hora del servidor; versión retirada en revisión | Mediano | El comprobante es lo que la persona ve; la versión retirada pierde datos válidos |
| 4 | Trabajo de fondo con aviso y permiso de notificaciones; pendientes de otros dueños | Mediano | Depende de la K3 1; mejora la entrega, no la garantiza |
| 5 | Recrear los clientes al cambiar de red (B2); B4 después de E3 | Chico | Barato, pero B4 sin medir puede no adelantar nada |
| 6 | Subida reanudable | Grande | Para el video de la segunda versión, o antes según la K3 8 |

## 5. Decisiones técnicas con aviso

Son K2: las decide la mesa y se avisan al PO con un plazo para objetar. Plazo propuesto: 48 horas desde que el PO recibe el aviso; lo fija quien lo envía. Ninguna se implementa antes de que venza.

| # | Decisión | Sale de |
|---|---|---|
| K2-1 | Un adjunto aceptado se borra del teléfono recién con el `Completo` del servidor; la marca `.ok` sigue. La app avisa cuando el espacio libre baja de un umbral | Q2 |
| K2-2 | El contenedor manda cada fila tal como se guardó, sin pasarla por el contenido nuevo, y conserva toda definición con filas pendientes | Q3, refutador §2.7 |
| K2-3 | Comprobante, panel y vencimiento de la sesión usan la hora del servidor, con el desfase tomado del encabezado `Date`. Sobre un umbral medido, aviso a la persona y en Diagnóstico; nunca se bloquea la captura | Q4 |
| K2-4 | Tope del JSON y del adjunto separados; conexión con tope corto; vigía de «sin avance» en el cuerpo; contador de intentos por adjunto en Diagnóstico; cifras medidas en E5 y E6 | Q5 |
| K2-5 | Al cambiar de red se recrean los clientes del receptor y del canal, cancelando el PUT en curso (la idempotencia cubre el doble envío). El reintento corto (B4) sólo si E3, con D hasta 30 s, muestra que el chequeo corta a tiempo; medido en un teléfono real. La persona ve «reconectando» | Q6 |
| K2-6 | Un solo trabajo de fondo con condición de red: con la sesión vencida y filas pendientes publica la notificación, y avisa antes «tu sesión vence en N días». Comprueba el permiso de notificaciones y, sin él, muestra «sin avisos» y un aviso fijo en la app. Lo que hace con cuenta y sesión válida depende de la K3 1 | Q8 (b), Q1 |
| K2-7 | Una falla de red reintenta sin límite y nunca manda la fila a carta muerta; sólo un rechazo del receptor lo hace (como hoy, `ClienteDelReceptor.cs:87-98`) | A2 |
| K2-8 | Paquete completo deducido en el servidor: manifiesto con id, tipo, bytes y SHA-256; estados `Incompleto`, `Completo`, `VersionRetirada`, `CartaMuerta`; respuesta `{estado, faltan}`; `Enviada` con el `Completo`; huella verificada para todo tipo de adjunto; idempotencia en dos niveles | A3, P1, P2, P4–P7 |
| K2-9 | «Sólo lo `Completo` cuenta» entra como campo nuevo o versión nueva de `GET /respuestas`; `aceptadas` no cambia de sentido | P3 |
| K2-10 | La bandeja no usa un servicio en primer plano `dataSync` ni pide la exención de batería, que Play limita a funciones que no incluyen un instrumento de relevamiento | B7, B8 |
| K2-11 | Toda la red de datos la hace el contenedor; el contenido encola y lee estados por el puente | B10 |
| K2-12 | La subida reanudable va debajo del PUT de cada adjunto, invisible para el contenido; el protocolo se elige después de verificarlo | P8 |

## 6. Para el PO

Cada pregunta trae la propuesta de la mesa. **Ninguna tiene respuesta por defecto**: mientras el PO no conteste, lo que depende de ella no se implementa.

1. **Envío con la app cerrada con cuenta (Q1).** Con cuenta, ¿alcanza con que la app envíe mientras está viva y, cerrada, avise «hay N pendientes: abrí la app», o se acepta una credencial propia del teléfono que sólo sirva para subir a la bandeja, sin la persona? Propuesta: el aviso en la primera versión; la credencial como diseño de la segunda, como una pieza más de la autenticación por piezas. Una credencial que se usa sin la persona deja subir con esa cuenta a quien robe el teléfono.
2. **Envío automático por defecto.** ¿Viene encendido? ¿Con qué red? ¿Se suma «sólo datos»? Propuesta: encendido, «sólo con wifi» sugerido, sin «sólo datos» en Trayecto; en RelevamientoVial, con la respuesta de la pregunta 1.
3. **Versión retirada (Q3).** Una encuesta tomada con una versión que se retiró antes de que llegara, ¿cuenta? Propuesta: entra marcada «versión retirada», validada contra su versión, no se cuenta hasta que decide el administrador, y la persona ve «recibida, en revisión».
4. **Teléfono compartido (Q7).** ¿Varios usuarios por teléfono con sus filas separadas, o uno solo? Propuesta: varios, como ya hace el framework, con el número de pendientes de otros dueños en el comprobante y un aviso al cerrar sesión con pendientes que ofrezca «enviar ahora».
5. **Vida de la sesión sin señal (Q8 c).** ¿Cuántos días puede estar una persona sin señal sin volver a ingresar para enviar? Propuesta: que lo fije cada app, con aviso antes de vencer y notificación al vencer. Alargarla deja más tiempo expuesto un teléfono robado.
6. **Quién tomó el dato en el modo `Dispositivo`.** En ese modo, que viene por defecto y es el único que envía con la app cerrada en la primera versión, el servidor no sabe qué persona tomó cada registro. ¿Cada fila tiene que llevarlo? Propuesta: sí, como dato declarado de la fila, sin que sea dueño ni dé permisos. Los jurados difieren en la aplicación: uno propone RelevamientoVial con cuenta y Trayecto en `Dispositivo` con el encuestador como campo; otro, que en Trayecto lo decida el PO.
7. **Teléfono sin espacio con pendientes.** Con los archivos retenidos hasta el `Completo` y las capturas periódicas del asfalto, ¿qué hace la app cuando el espacio baja? Propuesta: avisar al llegar a un umbral, no borrar nunca lo pendiente y frenar sólo las capturas periódicas; las manuales, sólo cuando ya no entre un registro completo. Antes, medir cuánto ocupa una jornada.
8. **Duración máxima de un audio en la primera versión.** De eso depende si la subida reanudable hace falta antes del video. Propuesta: un tope de duración que permita subir el audio entero con los topes de K2-4, y la reanudable para el video de la segunda versión.
9. **Lo enviado en el teléfono.** ¿Cuántos días se guarda después de enviado, en Trayecto y en RelevamientoVial? Propuesta: hasta el `Completo` del servidor, más los días que fije cada app.
10. **Modo de bajada por defecto.** Propuesta: «igualar al servidor» para el plan de trabajo de RelevamientoVial, y manual con aviso en Trayecto.
11. **Umbrales de aviso.** ¿Cuántos pendientes y cuánto tiempo sin sincronizar ponen el aviso en rojo? Propuesta: que los fije el administrador, medidos con la hora del servidor.
12. **Datos de un registro incompleto.** Propuesta: el administrador los ve marcados, pero no entran en totales ni exportes.
13. **Plazo de «trabado».** Propuesta: contarlo desde el último contacto del teléfono, no desde que llegaron los datos; la cifra se fija con el uso.
14. **Cierre sin un adjunto.** ¿El administrador puede cerrar un registro al que le falta un adjunto que no va a llegar? Propuesta: sí, con motivo y firma, distinguido de un `Completo`.

## 7. Lo que queda afuera

- La configuración remota con bloqueo y la gestión de equipos (frentes C y D, tramo 2), y los ajustes protegidos (A11).
- **Sin dueño:** el paso a `Completo` con más de una instancia del receptor (refutador §2.5, jurado de riesgo). Se propone diseñarlo con el receptor de producción, antes de implementar K2-8 en más de una instancia.
- iOS: ninguna voz miró el envío con la app cerrada ni las notificaciones en iOS.
- Los cierres forzados y los «optimizadores» de algunos fabricantes, que cancelarían el trabajo de fondo (`[SIN VERIFICAR]`, refutador §2.3).
- La prueba de `Informe.md` §7 se corre en la fase siguiente; las cifras de K2-3, K2-4 y K2-5 salen de ahí.
