# Refutador · Dónde falla en el campo lo que proponen las voces A, B y E

> Informe del refutador del expediente 0003 (ver `README.md` §6). No escribí ninguno de los informes que juzgo. Las rutas de código son relativas al repositorio `UICascaron`. «Comprobada» quiere decir que abrí la fuente; «no comprobada», que la tomo como la citó la voz.

## Índice

1. [Tabla consolidada](#1-tabla-consolidada)
2. [Refutaciones: los casos de campo](#2-refutaciones-los-casos-de-campo)
3. [Preguntas para el jurado](#3-preguntas-para-el-jurado)
4. [Lo que vuelve al PO](#4-lo-que-vuelve-al-po)

Palabras propias de este informe: **dueño de una fila**, la identidad con la que se creó una fila de la bandeja (`api:{usuario}`, `oidc:{sub}` o el identificador del teléfono); **definición retirada**, una versión de un formulario cuya fecha de retiro ya pasó en el servidor.

## 1. Tabla consolidada

| # | Recomendación | Fuente que cita | Clase | ¿Se sostiene? |
|---|---|---|---|---|
| A1 | Envío automático en segundo plano con condición de red, valores como Collect | Collect `AutoSend.kt`, `FormUpdateAndInstanceSubmitScheduler.java` | K2 (mecanismo), K3 («sólo datos») | No comprobada. Falla con cuenta: ver §2.3 |
| A2 | El fallo de red reintenta días y nunca va a carta muerta | Collect `SendFormsTaskSpec.kt:29-31` | K2 | No comprobada; coincide con el código propio (B13) |
| A3 | Paquete completo deducido en el servidor, como Central | Central `submissions.js:152-165` | K2 | No comprobada |
| A4 | Una marca de incompleto del cliente no alcanza | Collect `OkHttpConnection.java` | K1 | **Comprobada**: en el commit citado, Collect agrega `createFormData("*isIncomplete*", "yes")` y corta en el primer código distinto de 201/202 sin mandar los archivos restantes. A y E coinciden: la documentación no la nombra (E25) |
| A5 | La subida reanudable no está resuelta en los instrumentos | lectura de A4 | K2 | Se sostiene con la comprobación de A4: la unidad es el archivo |
| A6 | Bajada en tres modos (manual, actualizar lo que tengo, igualar al servidor) | docs.getodk.org/collect-settings | K2, K3 (por defecto) | No comprobada. No cubre la versión retirada con filas viejas (§2.7) |
| A7 | Avisos por umbral de pendientes y de tiempo sin sincronizar | wiki de CommCare | K2, K3 (valores) | No comprobada. Con el reloj mal puesto, el tiempo medido en el teléfono miente (§2.8) |
| A8 | Lista de enviados con borrado configurable | Collect, CommCare, Survey123 | K3 | No comprobada |
| A9 | Conflictos: alta sin conflicto; lo compartido en orden de llegada | docs.getodk.org/central-entities | K2 | No comprobada; es robusta al reloj del teléfono |
| A10 | Un usuario por teléfono en la primera versión | QuickCapture, CommCare | K3 | **Falla**: el framework ya hace más (§2.1). Comprobada en código |
| A11 | Ajustes protegidos | Collect, Kobo | K2, tramo 2 | Fuera de este tramo |
| B1 | Medir primero cuál de las tres causas del DNS ocurre | §4 de B | K1 | Se sostiene |
| B2 | Recrear los clientes del receptor y del canal al cambiar de red | `FabricaHttp.cs`, [M1], [M2] | K2 | No comprobada; barata e idempotente |
| B3 | Timeouts separados por clase de pedido | [M2], `ClienteDelReceptor.cs:41` | K2 (cifras K1) | Su base, que `HttpClient.Timeout` cubre el cuerpo, sigue `[SIN VERIFICAR]`: abrí la página de la propiedad y no lo dice |
| B4 | Primer reintento corto (2–3 s) tras un cambio de red | `MonitorDeRed.cs`, `TransicionesDeRed.cs:59` | K2 | **Debilitada**: ver §2.6 |
| B5 | Envío con la app cerrada por WorkManager | [A3], [A5], [M4] | K2 | **Falla con cuenta** (§2.3). Comprobada en código |
| B6 | «Sincronizar» manual con `setExpedited` si el usuario sale | [A5] | K2 | No comprobada; hereda la falla de B5 con cuenta |
| B7 | No usar un servicio `dataSync` para la bandeja | [A2], [A4] | K2 | No comprobada |
| B8 | No pedir la exención de batería | [A1] | K2 | No comprobada; cita literal de política de Play |
| B9 | ¿Envío con app cerrada y automática encendida, con qué red? | [A1]–[A5] | K3 | Pregunta válida; le falta la condición de la cuenta (§2.3) |
| B10 | Toda la red de datos la hace el contenedor | `07-Red-Y-Autenticacion.md` §2.6 | K2 | No comprobada; coherente con el framework |
| P1 | Manifiesto con id, tipo, bytes y SHA-256 | `EnvioDeRespuesta.cs:19-26` | K2 | No comprobada |
| P2 | Estados `Incompleto`, `Completo`, `CartaMuerta` en el servidor | `AlmacenDeRespuestas.cs:7-17` | K2 | No comprobada; el paso «atómico» no está diseñado para más de una instancia (§2.5) |
| P3 | Sólo lo `Completo` cuenta | `RecepcionDeRespuestas.cs:121-129` | K2 | No comprobada; cambia el sentido de `aceptadas` para quien ya lo consume |
| P4 | El servidor contesta `{ estado, faltan }` | `EnvioConFotos.cs:92` | K2 | No comprobada |
| P5 | La fila pasa a `Enviada` con el `Completo` del servidor | E16, E21 | K2 | **Contradicción interna** (§2.5) |
| P6 | Cada adjunto se verifica contra el manifiesto | E9, E11, E15 | K2 | No comprobada; imprescindible ya para el audio de la primera versión |
| P7 | Idempotencia en dos niveles | `FotosRecibidas.cs:46-47` | K2 | No comprobada |
| P8 | Subida reanudable debajo del PUT | borrador del IETF | K2 | Protocolo `[SIN VERIFICAR]` (E33) |
| P9 | Tiempo máximo según el tamaño | E18 | K1, después K2 | Igual que B3 |
| P10 | Vista de incompletos con marca «trabado» | Central API | K2, K3 | No comprobada; el plazo absoluto da falsas alarmas (§2.2) |
| P11 | La prueba cuenta en el receptor, con huellas | E16, E18 | K1 | Se sostiene; coincide con B §4 |
| P12 | No apoyarse en `*isIncomplete*` | E25 | K1 | **Comprobada** (ver A4) |
| EQ1–EQ3 | Datos del incompleto, plazo de «trabado», cierre sin adjunto | — | K3 | Pasan a §4 |

## 2. Refutaciones: los casos de campo

### 2.1 El teléfono compartido

- **A10 propone menos de lo que ya existe.** Cada fila tiene dueño y sólo sale con la sesión válida de ese dueño (`Demo/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs:155-157`); cerrar o vencer la sesión no borra lo pendiente (`Demo/src/UICascaron.Shell/Auth/SesionDelUsuario.cs:25`, `:704`).
- **Lo que falla es otra cosa:** el usuario que cerró sesión y no vuelve deja sus filas atrapadas en el teléfono, y el servidor no sabe que existen. El comprobante y la «Última sincronización» del usuario que sigue dicen «todo enviado», aunque queden filas de otro dueño.
- **B5 no lo resuelve:** al cerrar sesión se borran los tokens (`SesionDelUsuario.cs:729`), así que ningún trabajo en segundo plano puede mandar lo de otro dueño.
- **En modo `Dispositivo`, que viene por defecto,** el dueño es el teléfono (`Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs`): todos los usuarios comparten dueño y el servidor no sabe quién encuestó.
- **Mínimo:** mostrar cuántas filas de otros dueños quedan en el teléfono, y avisar al cerrar sesión con pendientes (el código ya los cuenta: `SesionDelUsuario.cs:705`).

### 2.2 Días o semanas sin señal

- **La sesión vence sola.** Con el reloj del teléfono, `_refreshVence <= UtcNow` pierde la sesión con «Tu sesión venció: ingresá para enviar lo pendiente» (`SesionDelUsuario.cs:284-286`). Al volver la red no sale nada hasta que la persona ingresa. Con la app cerrada (B5), nadie ve ese mensaje.
- **La definición se retira mientras tanto.** El receptor clasifica con la fecha de llegada: una encuesta tomada con una versión que se retiró después va a carta muerta (`Demo/tools/UICascaron.Receptor/RecepcionDeRespuestas.cs:157-158`). Cuantas más semanas sin señal, más probable. Ninguna voz lo vio (sigue en §2.7).
- **App Standby da red «about once a day»** al teléfono quieto (B19): B5 no es una garantía de entrega, sólo una mejora.
- **EQ2 (72 h para «trabado")** falla si una subida parcial queda seguida de días sin señal: el administrador ve «trabado» algo que sólo está sin red. El plazo debería contarse desde el último contacto del teléfono, no desde que llegaron los datos.
- **El espacio:** semanas de fotos acumuladas; nadie midió cuánto ocupa una jornada `[SIN VERIFICAR]`.

### 2.3 La batería y el sistema que mata la app

- **B5 falla con cuenta, y es la falla más grande.** El token de acceso vive en memoria. El de renovación, también en memoria y, con `-p:FcDesbloqueo=Sistema`, cifrado en un cofre sellado con Keystore y BiometricPrompt (`SesionDelUsuario.cs:17-20`; `Decisiones/ADR-0002-Autenticacion-Por-Piezas.md`, «El desbloqueo con la seguridad del teléfono sólo existe con cuenta»). Si el sistema mató el proceso y WorkManager lo levanta sin pantalla, el worker no tiene token y no puede pedir la huella. Resultado: con cuenta, el envío con la app cerrada no envía. Funciona sólo sin cuenta (`Dispositivo`). Ninguna voz cruzó B con la autenticación.
- **La batería no es la única pregunta de B9:** antes está si se acepta guardar una credencial que el teléfono pueda usar sin la persona (Q1).
- **El cierre forzado** (por el usuario o por los «optimizadores» de algunos fabricantes) cancelaría los trabajos hasta que se abra la app `[SIN VERIFICAR]`; B no miró los fabricantes (B §3).
- **Se sostiene:** si la app muere entre el 201 de una foto y su marca `.ok`, el reenvío da 200 «repetida» por huella (E9).

### 2.4 La red que va y viene a mitad de una subida

- **Cada corte reinicia la foto entera** (A4, comprobada; E18). Con un tope de 20 s y subida lenta, una foto grande no termina nunca y la fila reintenta para siempre sin ir a carta muerta (B8, E18). La base sigue `[SIN VERIFICAR]`, así que P9 y B3 son lo primero que se mide.
- **WorkManager detiene el worker cuando la condición deja de cumplirse** (B22). Con un wifi que va y viene, cada vuelta reinicia la foto: sin la medición de B §4 (E6), B5 puede gastar batería sin avanzar.
- **P8 sólo piensa en el video,** que es de la segunda versión. El audio llega en la primera (README §5) y la comprobación estructural sólo cubre JPEG (E11): sin P6, un audio cortado en tránsito se acepta.

### 2.5 El registro que llega a medias

- **P5 se contradice con E21.** P5 vuelve a subir los ids de `faltan` «si el archivo todavía está en el teléfono», pero el teléfono borra cada foto apenas el receptor la acepta (`Demo/src/UICascaron.Core/Fotos/AlmacenDeFotos.cs:124-130`, según E21, no comprobada). Si el servidor perdió una foto ya aceptada, no hay con qué reponerla: el caso termina en la vista de incompletos, sin otra salida que EQ3. **Mínimo:** no borrar el archivo hasta el `Completo` del servidor (Q2).
- **P2 da por hecho un paso atómico al aceptar el último adjunto.** El receptor actual es un proceso con un candado (E12), y la prueba de B usa dos instancias que escriben en el mismo registro: dos PUT simultáneos en instancias distintas pueden no ver el último adjunto. El receptor de producción no está diseñado.
- **P3 cambia el sentido de `aceptadas` en `GET /respuestas`:** quien ya lo consume pasa a ver menos registros sin aviso. Conviene un campo nuevo o una versión del contrato.

### 2.6 El DNS que tarda después de cambiar de red

- **B4 supone que el chequeo corta a los 3 s.** La página oficial de `HttpClient.Timeout` dice: «A Domain Name System (DNS) query may take up to 15 seconds to return or time out. If your request contains a host name that requires resolution and you set Timeout to a value less than 15 seconds, it may take 15 seconds or more before a WebException is thrown» (https://learn.microsoft.com/en-us/dotnet/api/system.net.http.httpclient.timeout, abierta; la página lista net-11.0). Si vale para .NET en Android (`[SIN VERIFICAR]`: la nota habla de `WebException`, que es de .NET Framework), la cuenta de B10 (D + 3 s + un paso) se queda corta, y un reintento de 2–3 s no adelanta nada. E3 tiene que incluir D = 15 y 30 s y medir lo que tarda de verdad el chequeo.
- **B2 al recrear los clientes** puede dejar un PUT en curso sobre el cliente viejo. Hay que cancelarlo; el doble envío lo cubre la idempotencia (P7).
- **En el emulador,** wifi y datos salen por el mismo anfitrión (B, `[SIN VERIFICAR]`): E2 y E4 sólo valen en un teléfono real.

### 2.7 El contenido web cambia de versión con registros viejos en la bandeja

- **Ninguna voz lo trata.** Cada fila lleva su `EncuestaId` y su `VersionDefinicion`, y el receptor valida contra esa versión (`RecepcionDeRespuestas.cs:150-166`). Si la versión se retiró, la manda a carta muerta con la fecha del servidor (`:157-158`). Un dato válido cuando se tomó se pierde por llegar tarde.
- **Si el contenido nuevo cambia el puente o la forma de la fila,** las filas viejas tienen que seguir saliendo: el manifiesto de P1 conserva `fotos` como forma vieja, y eso está bien, pero falta la regla general: el contenedor manda la fila como se guardó, sin pasarla por el contenido nuevo.
- **Si el modo «igualar al servidor» de A6 borra la definición vieja,** la lista «por enviar» del contenido nuevo puede no saber mostrar esas filas `[SIN VERIFICAR]`.
- **Mínimo:** el retiro no manda a carta muerta; la fila entra marcada «versión retirada» y la decide el administrador (Q3).

### 2.8 El reloj del teléfono mal puesto

- **La sesión.** El vencimiento de la renovación se calcula con la hora del teléfono al recibirla (`Demo/src/UICascaron.Core/Auth/Oidc.cs:131-135`) y se compara con la hora del teléfono (`SesionDelUsuario.cs:284`). Si la hora salta hacia adelante (una corrección después de quedarse sin batería), la sesión se da por vencida. El `id_token` se valida con un minuto de tolerancia (`Oidc.cs:171-188`): con el reloj desfasado más que la vida del token, no se puede ingresar.
- **TLS:** un reloj muy desfasado haría fallar la validación de certificados `[SIN VERIFICAR]`. El monitor lo mostraría como «sin servidor», igual que una caída de red, y reintentaría para siempre.
- **El comprobante y la «Última sincronización» del panel** con la hora del teléfono mienten. Lo mismo pasa con el umbral de tiempo sin sincronizar de A7.
- **Se sostienen:** A9 (orden de llegada) y la marca «trabado» de P10, que se cuentan en el servidor.
- **Mínimo:** guardar el desfase con el encabezado `Date` de cada respuesta del servidor, mostrar el comprobante con la hora del servidor y avisar en Diagnóstico cuando el desfase pasa un umbral (Q4).

## 3. Preguntas para el jurado

| Q | Pregunta | Opciones | Propuesta | Clase | Mínimo para la primera versión |
|---|---|---|---|---|---|
| Q1 | ¿Cómo envía la bandeja con la app cerrada cuando hay cuenta? | (a) Sólo sin cuenta; con cuenta, envía con la app viva y avisa. (b) Guardar la renovación cifrada sin exigir la autenticación de la persona. (c) Una credencial propia del teléfono, que sólo sirve para subir a la bandeja | (a) en la primera versión, (c) como diseño de la segunda | K3 | WorkManager sólo en `Dispositivo`; con cuenta, una notificación local «hay N pendientes: abrí la app» |
| Q2 | ¿Cuándo se borra del teléfono un adjunto aceptado? | (a) Al aceptarlo (hoy). (b) Con el `Completo` del servidor. (c) N días después del `Completo` | (b) | K2 | No borrar el archivo hasta el `Completo`; la marca `.ok` sigue evitando la resubida |
| Q3 | ¿Qué pasa con una fila de una definición retirada? | (a) Carta muerta (hoy). (b) Entra marcada «versión retirada» y decide el administrador. (c) Un plazo de gracia después del retiro | (b) | K3 | El receptor no manda a carta muerta por retiro; marca y avisa |
| Q4 | ¿Qué hora vale en el comprobante y en el panel? | (a) La del teléfono. (b) La del servidor, con el desfase guardado y un aviso. (c) Bloquear la captura con desfase grande | (b) | K2 | Guardar el desfase con el encabezado `Date`; comprobante con la hora del servidor |
| Q5 | ¿Qué tiempo máximo tiene el PUT de un adjunto? | (a) 20 s fijos (hoy). (b) Un tope por tamaño, con piso. (c) `ConnectTimeout` corto y `ReadTimeout` por inactividad | (c), con cifras medidas | K2 (cifras K1) | Medir primero (E5, m6 de B); después separar el tope del JSON y del adjunto |
| Q6 | ¿Cómo se recupera la app después de un cambio de red? | (a) Recrear los clientes (B2) y el reintento corto (B4). (b) `SocketsHttpHandler` con `PooledConnectionLifetime`. (c) Sólo medir | (a) después de E2–E4, con D hasta 30 s | K2 | B2, que es barato; B4 sólo si E3 muestra que el chequeo corta a tiempo |
| Q7 | ¿Cómo se trata el teléfono compartido? | (a) Un usuario por teléfono (A10). (b) Varios usuarios con filas por dueño (ya existe), más el aviso de pendientes de otros dueños. (c) Que otro usuario pueda enviar lo de otro dueño | (b) | K3 | Contador de pendientes de otros dueños y aviso al cerrar sesión con pendientes |
| Q8 | ¿Qué pasa con la sesión vencida y lo pendiente después de semanas sin señal? | (a) Como hoy: el mensaje al abrir la app. (b) Una notificación local al volver la red con la sesión vencida y filas pendientes. (c) Alargar la vida de la renovación en las apps de relevamiento | (b); (c) como pregunta al PO | K2 (b), K3 (c) | La notificación local |

## 4. Lo que vuelve al PO

Las K3, sin respuesta por defecto. Las de las voces se repiten con la corrección del refutador cuando la hay.

1. **Envío con la app cerrada con cuenta (Q1).** Con cuenta, ¿alcanza con enviar mientras la app está viva y avisar con una notificación, o se acepta una credencial del teléfono que suba sin la persona? Propuesta: lo primero en la primera versión.
2. **Envío automático por defecto (B9, A1).** ¿Viene encendido, y con qué red? ¿Se agrega «sólo datos»? Propuesta: encendido con «sólo con wifi» sugerido y sin «sólo datos» en Trayecto; en RelevamientoVial, con la condición de Q1.
3. **Definición retirada (Q3).** ¿Una encuesta tomada con una versión que se retiró antes de que llegara cuenta, o no? Propuesta: entra marcada y la decide el administrador.
4. **Teléfono compartido (Q7).** ¿Varios usuarios por teléfono con sus filas separadas, o uno solo? Propuesta: varios, como ya hace el framework, con el aviso de pendientes de otros.
5. **Vida de la sesión sin señal (Q8 c).** ¿Cuántos días puede estar una persona sin señal sin tener que volver a ingresar para enviar? Propuesta: que lo fije cada app, con una notificación al vencer.
6. **Lo enviado en el teléfono (A8).** ¿Cuántos días se guarda en Trayecto y en RelevamientoVial? Propuesta: hasta el `Completo` del servidor, más los días que fije cada app.
7. **Modo de bajada por defecto (A6).** Propuesta: «igualar al servidor» para el plan de trabajo de RelevamientoVial y manual con aviso en Trayecto.
8. **Umbrales de aviso (A7).** ¿Cuántos pendientes y cuánto tiempo sin sincronizar ponen el aviso en rojo? Propuesta: que los fije el administrador, medidos con la hora del servidor (Q4).
9. **Datos del incompleto (EQ1).** Propuesta de E: el administrador los ve marcados, pero no entran en totales ni exportes.
10. **Plazo de «trabado» (EQ2), con corrección.** Propuesta: contarlo desde el último contacto del teléfono, no desde que llegaron los datos; la cifra se mide con el uso.
11. **Cierre sin adjunto (EQ3).** Propuesta de E: sí, con motivo y firma, distinguido de un `Completo`.
