# Informe · Expediente 0003 · Sincronización resiliente (tramo 1)

> Lo que encontró la mesa en los frentes A (cómo sincronizan los instrumentos de relevamiento), B (resiliencia de la red en el teléfono) y E (que lo que se sube llegue completo). Consolida `comisiones/voz-A.md`, `voz-B.md` y `voz-E.md`, escritas por separado. No propone nada: las propuestas de las voces van en `Propuesta.md`. Se lee junto con la carta (`README.md`), cuyas palabras (§1) valen acá.

## Índice

1. [Palabras y cómo se leen las fuentes](#1-palabras-y-cómo-se-leen-las-fuentes)
2. [Frente A: los instrumentos de relevamiento](#2-frente-a-los-instrumentos-de-relevamiento)
3. [Frente B: la red en el teléfono](#3-frente-b-la-red-en-el-teléfono)
4. [Frente E: que llegue completo](#4-frente-e-que-llegue-completo)
5. [Lo que ya hace el framework](#5-lo-que-ya-hace-el-framework)
6. [Dónde las voces no coinciden y qué corrige la carta](#6-dónde-las-voces-no-coinciden-y-qué-corrige-la-carta)
7. [Diseño de la prueba de la fase siguiente](#7-diseño-de-la-prueba-de-la-fase-siguiente)
8. [Lo que no se miró](#8-lo-que-no-se-miró)

## 1. Palabras y cómo se leen las fuentes

| Palabra | Qué quiere decir |
|---|---|
| **vA 8, vB 6, vE 13** | La afirmación 8 de `voz-A.md`, la 6 de `voz-B.md`, la 13 de `voz-E.md`. Ahí está la cita literal completa. |
| **Carta muerta** | Estado de una fila que el servidor rechazó y no se reintenta; queda visible para que alguien decida. |
| **Backoff** | Espera creciente entre reintentos. |
| **Manifiesto** | Lista de adjuntos que el teléfono declararía en el registro: id, tipo, bytes y huella. Hoy no existe (vE 15). |
| **Huella** | SHA-256 de los bytes de un adjunto. |
| **Registro incompleto** | Registro cuyos datos llegaron al servidor y al que le falta algún adjunto. |
| **Doze / App Standby** | Modos de ahorro de Android que cortan la red y difieren el trabajo en segundo plano. |
| **WorkManager** | Biblioteca de Android para trabajo diferido con condiciones (por ejemplo, «hay red»). |
| **Cuenta** | Cálculo propio de una voz con datos citados; no es una medición. |
| **s/d** | Sin dato en lo que la voz abrió. |
| **Hoy** | En la versión del repositorio `UICascaron` que leyeron las voces. |
| **`[SIN VERIFICAR]`** | La voz no pudo abrir la fuente. Se conserva tal cual. |

Fuentes abiertas, abreviadas. Código de ODK: `COL` = `https://github.com/getodk/collect/blob/dce0f30d3a327fd599d92fa624cfc2b56748839b/` y `CEN` = `https://github.com/getodk/central-backend/blob/05bd66908394cf6b949741c77a594340fda1a4f4/` (vA). Las rutas sin prefijo son del repositorio `UICascaron`.

| Clave | URL |
|---|---|
| ODK-CS | https://docs.getodk.org/collect-settings/ |
| ODK-CF | https://docs.getodk.org/collect-forms/ |
| ORS | https://docs.getodk.org/openrosa-form-submission/ |
| CEN-SUB | https://docs.getodk.org/central-submissions/ |
| CEN-ENT | https://docs.getodk.org/central-entities/ |
| CEN-OR | https://docs.getodk.org/central-api-openrosa-endpoints/ |
| CEN-SM | https://docs.getodk.org/central-api-submission-management/ |
| KOBO | https://support.kobotoolbox.org/kobocollect_settings.html |
| S123-Q / S123-T | https://doc.esri.com/en/arcgis-survey123/latest/capture/field-app/quickreferencegetanswers.html y .../troubleshootgetanswers.html |
| QC | https://doc.esri.com/en/arcgis-quickcapture/latest/capture/guidedtour-capture.html |
| CC | https://dimagi.atlassian.net/wiki/display/commcarepublic/Advanced+Application+Settings |
| CSP | https://csprousers.org/help/CSPro/synchronization.html |
| M1 / M2 / M3 / M4 | .NET: `httpclient-guidelines`, clase `AndroidMessageHandler`, propiedades de compilación de Android, NuGet `Xamarin.AndroidX.Work.Runtime` (URL completas en `voz-B.md`) |
| A1 … A8 | Android: Doze, tipos de servicio en primer plano, transferencia en segundo plano, cambios de Android 15, WorkManager, módulo DNS, `resolv.h` de netd, consola del emulador (URL completas en `voz-B.md`) |

## 2. Frente A: los instrumentos de relevamiento

**ODK Collect.** Envío automático con cuatro valores: apagado, sólo wifi, sólo datos, ambos (`COL/settings/.../AutoSend.kt:7-10`; ODK-CS) (vA 1). Se programa como trabajo diferido con condición de red (`COL/.../FormUpdateAndInstanceSubmitScheduler.java:70-86`); que ese planificador sea WorkManager está `[SIN VERIFICAR]` (vA 2). Reintento exponencial desde 60 000 ms, 13 intentos, «Stop trying when backoff is > 5 days» (`COL/.../SendFormsTaskSpec.kt:29-31`) (vA 3). Lo que falla queda `STATUS_SUBMISSION_FAILED` y vuelve a la cola; no hay carta muerta (`OpenRosaServerInstanceUploader.kt:279`, `:287`; `InstanceAutoSendFetcher.kt:16-17`) (vA 4). Listas Borradores, «Ready to send» y «Sent», y borrado al enviar opcional (ODK-CF, ODK-CS) (vA 5, 6). Antes de subir, un HEAD lee `X-OpenRosa-Accept-Content-Length` (10 000 000 si falta); sólo 201 o 202 cuentan (`OpenRosaServerInstanceUploader.kt:61`, `:90-96`, `:192`) (vA 7). Parte el envío en varios POST, cada uno con el XML, y marca `*isIncomplete*` = `yes` (`COL/open-rosa/.../OkHttpConnection.java:153-195`) (vA 8; ver §6). La unidad de reanudación es el archivo, no el byte: lectura del código, no prueba (vA 9). Bajada de formularios en tres modos: manual (por defecto), sólo lo ya bajado con aviso, igual al servidor con frecuencia (ODK-CS; `FormUpdateAndInstanceSubmitScheduler.java:60`) (vA 11). Ajustes protegidos con clave (ODK-CS) (vA 12).

**OpenRosa.** No se da por enviado sin 201 o 202; el 202 es «We got and saved your data, but may not have fully processed it. You should not try to resubmit»; se recomienda partir el POST, cada parte con el XML, con 10 MB como límite inferior razonable (ORS) (vA 10; vE 23, 24).

**ODK Central.** Lo completo se deduce de lo esperado por el XML y el formulario (`CEN/lib/model/query/submission-attachments.js:10-11`) (vA 13). Mismo `instanceID` y XML idéntico agrega adjuntos; XML distinto es `xmlConflict` (`CEN/lib/resources/submissions.js:152-165`; `submission-attachments.js:103-109`) (vA 14); la API lo documenta como 409 (CEN-OR) (vE 26). Anuncia 100 MB por POST, «In reality, this number depends on how the server has been deployed» (CEN-OR) (vE 27). Guarda el envío aunque falten adjuntos y lista los esperados con «lo tiene sí o no» (CEN-SM) (vE 28); el administrador ve «If a submission is missing expected media uploads, you will see a warning here» (CEN-SUB) (vA 15). En la bajada usa huella y omite los archivos que faltan (CEN-OR) (vE 30). En datos compartidos (Entities) aplica en orden de llegada, marca «Parallel update» o «Conflict», y retiene hasta 5 días una actualización fuera de orden (CEN-ENT) (vA 16).

**KoboCollect.** Mismos ajustes que Collect: wifi, datos o ambos; encola sin señal; bajada manual por defecto; clave de administrador (KOBO) (vA 17). Que sea una variante de Collect: `[SIN VERIFICAR]` (vA 18). Que un UUID repetido dé 202 o 409: `[SIN VERIFICAR]` (vE 32).

**Survey123 y QuickCapture.** Survey123: Inbox, Drafts, Outbox y Sent; «Send» envía todo el Outbox; sin envío automático descrito; «Download updates» manual (S123-Q) (vA 19); error con código y vuelta al Outbox, «Fix Database» (S123-T) (vA 20). Ajustes de Connect: `[SIN VERIFICAR]` (vA 21). QuickCapture envía solo siempre que hay red, y quien sale sin red no vuelve a entrar hasta tenerla (QC) (vA 22); intervalo de 30 s y apagado: `[SIN VERIFICAR]` (vA 23).

**CommCare.** Frecuencia de sincronización y de actualización automática, aviso rojo por cantidad de pendientes y por tiempo sin sincronizar, días que se guardan los enviados, cierre de sesión por tiempo (CC) (vA 24). Envío de a uno y en orden: `[SIN VERIFICAR]` (vA 25). Que un `instanceID` repetido reemplace al anterior: `[SIN VERIFICAR]` (vE 31).

**CSPro.** Envía sólo casos nuevos o modificados; enviar, recibir o ambos; Bluetooth sin internet; sin sincronización automática descrita; sin regla de conflictos más allá de no editar el mismo caso a la vez (CSP) (vA 26). Destino de los datos con CSWeb, Dropbox o FTP: `[SIN VERIFICAR]` (vA 27).

**En común (vE, cierre de §1.3):** ninguno de los instrumentos mirados declara tamaño y huella de cada adjunto en el envío; Central infiere los esperados del XML. **Subida reanudable:** no resuelta en los instrumentos mirados (vA 9); el borrador del IETF «Resumable Uploads for HTTP» (`Upload-Offset`, `Upload-Complete`, 104): `[SIN VERIFICAR]` (vE 33).

### Tabla comparativa

Tomada de vA §1.8, con la fila de UICascaron y los datos de vE agregados. Los números son afirmaciones de cada voz.

| Instrumento | Bandeja y estados | Automático y red | Manual | Reintentos y lo que no sale | Reanudable | Comprobante | Qué baja | Conflictos | Teléfono compartido | Qué ve el administrador |
|---|---|---|---|---|---|---|---|---|---|---|
| ODK Collect | Borrador, Listo, Enviado; fallido marcado (vA 4, 5) | Apagado, wifi, datos o ambos, con condición de red (vA 1, 2) | Send (vA 5) | Exponencial desde 60 s, 13 intentos; vuelve a la cola (vA 3, 4) | Por partes; unidad: el archivo (vA 8, 9) | Lista Enviados; borrado opcional (vA 5, 6) | Formularios en 3 modos (vA 11) | Entities (vA 16) | s/d | ver Central |
| ODK Central | — | — | — | XML idéntico agrega adjuntos; distinto, 409 (vA 14; vE 26) | Recibe por partes; 100 MB por POST (vA 14; vE 27) | — | Formularios con huella; Entities (vE 30; vA 16) | Parallel update / Conflict (vA 16) | — | Aviso y lista de adjuntos faltantes; estados de revisión (vA 15; vE 28, 29) |
| KoboCollect | Como Collect (vA 17) | Wifi, datos o ambos (vA 17) | s/d | s/d; servidor `[SIN VERIFICAR]` (vE 32) | s/d | Borrado al enviar (vA 17) | Manual por defecto (vA 17) | s/d | s/d | s/d |
| Survey123 | Inbox, Drafts, Outbox, Sent (vA 19) | No descrito (vA 19) | Send del Outbox (vA 19) | Error con código, vuelve al Outbox (vA 20) | s/d | Sent si el autor la habilita (vA 19) | «Download updates» (vA 19) | s/d | s/d | s/d |
| QuickCapture | s/d | Siempre que hay red (vA 22) | `[SIN VERIFICAR]` (vA 23) | Al volver la red (vA 22) | s/d | s/d | s/d | s/d | Sin red no se vuelve a entrar (vA 22) | s/d |
| CommCare | Guardados N días (vA 24) | Frecuencia configurable (vA 24) | «Sync with Server» `[SIN VERIFICAR]` (vA 25) | s/d | s/d | Aviso rojo por pendientes y tiempo (vA 24) | App con frecuencia (vA 24) | s/d | Cierre por tiempo (vA 24) | s/d |
| CSPro | Casos nuevos o modificados (vA 26) | No descrito (vA 26) | Al conectarse o desde la lógica (vA 26) | s/d | s/d | s/d | `syncapp` (vA 26) | Sin regla (vA 26) | s/d | s/d |
| UICascaron hoy | Fila por registro con clave; Enviada, carta muerta (§5) | Bucle cada 30 s con la app viva; sin condición de red (§5 filas 3, 6) | «Enviar ahora» (vB 14) | 5 s a 10 min sin límite; rechazo a carta muerta (vB 13; vE 6) | No; sube sólo las fotos que faltan (vE 4, 17) | s/d | `BajarReferenciaAsync` (vB 17) | s/d | s/d | Sin vista de incompletos (vE 20) |

## 3. Frente B: la red en el teléfono

**Tres capas en el cambio de red.**
- **Android:** el módulo DNS resuelve y guarda en caché **por red** (A6, A7) (vB 1). Si vacía la caché al dejar de ser la red por defecto y cuánto tarda el DNS del operador: `[SIN VERIFICAR]` (vB 2). Para «cambia de red, pero el DNS tarda» hay tres causas posibles: (a) conexiones viejas en el pool, (b) resolución lenta en la red nueva, (c) IP guardada más allá del TTL. La (c) está documentada para .NET; (a) y (b) son hipótesis `[SIN VERIFICAR]` (vB 3).
- **.NET:** «HttpClient only resolves DNS entries when a connection is created. It doesn't track any time to live (TTL)»; se corrige con `PooledConnectionLifetime` de `SocketsHttpHandler` (M1) (vB 4, 5). `AndroidMessageHandler` no tiene vida de conexión; `ConnectTimeout` y `ReadTimeout` valen 24 h por defecto y el llamador debe fijarlos (M2) (vB 5, 7). Qué manejador usa .NET para Android por defecto: `[SIN VERIFICAR]` (M3) (vB 6). Si el comentario del código es correcto, `PooledConnectionLifetime` no se aplica hoy (vB 6).
- **Webview:** cómo resuelve y reutiliza conexiones al cambiar de red: `[SIN VERIFICAR]` (vB 12).

**Cuentas sobre el código (vB 8, 10; vE 18).** Con el tope de 20 s por pedido y la subida de los perfiles «edge» (118,4 kbit/s) y «umts» (128 kbit/s) del emulador (A8), entran entre 296 y 320 KB (vB 8). Subir 10 MiB en 20 s pide al menos 4,2 Mbit/s (vE 18). Si el tope cubre el cuerpo del pedido —`[SIN VERIFICAR]` en las dos voces—, una foto grande en red lenta no sale nunca y reintenta para siempre. Si el DNS de la red nueva tarda más de 3 s, el primer chequeo de salud falla y la app queda «sin servidor» con la red funcionando; lo pendiente puede tardar hasta 63 s más en salir (vB 10).

**Enviar con la app cerrada.** En Doze no hay red ni corre `JobScheduler`, «so `WorkManager` tasks don't run» (A1) (vB 18); en App Standby, red «about once a day» (A1) (vB 19). Play prohíbe pedir la exención de batería salvo que la función central se vea afectada, y su tabla no incluye nada parecido a un instrumento de relevamiento (A1) (vB 20). WorkManager es lo recomendado para menos de 10 minutos con la app no visible, «Downloading or uploading media» (A3); condición `NetworkType`, se detiene si la condición deja de cumplirse, periódico de 15 min como mínimo, reintento por defecto exponencial de 30 s, trabajo acelerado con cuota (A5) (vB 21, 22). `shortService`: unos 3 minutos, sin permiso propio (A2, A3) (vB 24). `dataSync`: permiso `FOREGROUND_SERVICE_DATA_SYNC`, declaración en Play, 6 h cada 24 h con destino Android 15 y no se lanza desde `BOOT_COMPLETED` (A2, A4) (vB 25). Permiso y versión del trabajo iniciado por el usuario: `[SIN VERIFICAR]` (vB 23). Desde .NET MAUI existe `Xamarin.AndroidX.Work.Runtime` 2.12.0, de Microsoft, para `net10.0-android36.0` (M4); cómo obtiene un worker los servicios de MAUI sin pantalla: `[SIN VERIFICAR]` (vB 26). Gasto de batería: sin cifra oficial, `[SIN VERIFICAR]` (vB 27).

**Webview y nativo.** El contenido corre local y guarda encolando por el puente; el problema de la otra app del PO (un webview que consume el servicio en vivo) ya está evitado en el diseño (vB 28; fuentes en §5, fila 22).

## 4. Frente E: que llegue completo

Lo que el framework garantiza y lo que no está en §5. Lo central:
- El teléfono adjunta todo o nada, sube primero la respuesta y después cada foto, y cierra la fila sólo con todas aceptadas (vE 1–3).
- El receptor es idempotente por clave y por `{clave, id}` con huella (vE 8, 9).
- El receptor **acepta la respuesta antes de que lleguen sus fotos**, no tiene estado «incompleto» y su listado cuenta como aceptadas las que tienen fotos faltantes (vE 13, 14). Esto responde la pregunta abierta de la carta (§3): qué hace el servidor con un registro cuyas fotos no llegaron.
- No hay manifiesto: el receptor calcula la huella pero no tiene contra qué compararla (vE 15).
- «Completo» lo decide el teléfono (vE 16).
- Sólo hay JPEG de hasta 10 MB, en memoria, sin camino para audio ni video (vE 17).
- Nada está medido en un teléfono y las pruebas citadas no se corrieron (vE 22).

Instrumentos: §2 (OpenRosa, Central, Kobo, CommCare, borrador del IETF).

## 5. Lo que ya hace el framework

Repositorio `UICascaron`. Cinco citas se cotejaron contra la copia del repositorio que usó la mesa y coinciden: filas 3 y 10, y las de `RecepcionDeRespuestas.cs:121-129` y `AlmacenDeRespuestas.cs:7-17`, más abajo.

| # | Qué hace | Archivo y línea | Voz |
|---|---|---|---|
| 1 | Cada envío lleva su clave en `Idempotency-Key` | `Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:53` | vB 13 |
| 2 | 408, 429, 5xx y fallas de transporte se reintentan; el resto es rechazo | `ClienteDelReceptor.cs:87-98` | vB 13, vE 6 |
| 3 | Pasada cada 30 s; backoff de 5 s a 10 min, sin límite de intentos | `Demo/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs:29-31`, `:197` | vA 28, vB 13, vE 6 |
| 4 | Envía sólo con el servidor confirmado; al volver, sale sin esperar el backoff | `SincronizadorDelOutbox.cs:132`, `:78-89`, `:134` | vB 14 |
| 5 | «Enviar ahora» y el bucle no mandan la misma fila en paralelo | `SincronizadorDelOutbox.cs:34-35`, `:128` | vB 14 |
| 6 | Corre sólo con el proceso vivo (`Task.Run`); no hay WorkManager, servicio en primer plano ni permisos de segundo plano en `Demo/` | `SincronizadorDelOutbox.cs:92`, `:105-119` | vB 15 |
| 7 | Sincronizador, cliente y monitor son singletons | `Demo/src/UICascaron.Shell/MauiProgram.cs:64`, `:84-85` | vB 16 |
| 8 | Bajada nativa: `GET referencias/{conjunto}` | `ClienteDelReceptor.cs:106-123` | vB 17 |
| 9 | Monitor de red: escucha el cambio, invalida el chequeo, `GET /salud` con 3 s, reintenta a 5, 10, 20, 40 y 60 s | `Demo/src/UICascaron.Shell/Red/MonitorDeRed.cs:60`, `:88`, `:93`, `:23`, `:12`; `Demo/src/UICascaron.Core/Red/TransicionesDeRed.cs:59` | vB 9 |
| 10 | Clientes sobre `HttpClientHandler` (según el comentario, `AndroidMessageHandler`); sin `ReadTimeout` ni `ConnectTimeout`; tope de 20 s igual para JSON y fotos | `Demo/src/UICascaron.Shell/FabricaHttp.cs:15-16`, `:23-35`; `ClienteDelReceptor.cs:41`, `:63-73` | vB 6, 7; vE 18 |
| 11 | Fotos todo o nada antes de guardar la fila | `Demo/src/UICascaron.Core/Fotos/AlmacenDeFotos.cs:64-98`; `Demo/src/UICascaron.Shell/Bridge/DespachadorDelPuente.cs:351` | vE 1 |
| 12 | Foto que falta: carta muerta sin enviar nada | `Demo/src/UICascaron.Core/Outbox/EnvioConFotos.cs:74-76`; prueba `EnvioConFotosTests.cs:129` | vE 2 |
| 13 | Primero la respuesta; `Enviada` sólo con todas las fotos | `EnvioConFotos.cs:78-92`; `SincronizadorDelOutbox.cs:187-192`, `:15-24`; prueba `EnvioConFotosTests.cs:146` | vE 3, vA 28 |
| 14 | El reintento sube sólo lo que falta (marca `.ok`) | `EnvioConFotos.cs:81-87`; `AlmacenDeFotos.cs:100-130` | vE 4 |
| 15 | La carpeta se borra después de `Enviada`; limpieza al arrancar | `SincronizadorDelOutbox.cs:202-210`, `:56-69` | vE 5 |
| 16 | Un 422 no sube las fotos y el teléfono las conserva | `EnvioConFotos.cs:79`; `SincronizadorDelOutbox.cs:56-57` | vE 7 |
| 17 | Receptor: misma respuesta 200; otro contenido sin `If-Match` 428; `If-Match` viejo 412 | `Demo/tools/UICascaron.Receptor/RecepcionDeRespuestas.cs:61-98` | vE 8 |
| 18 | Foto idempotente por `{clave, id}` con SHA-256: repetida 200, otra 409 | `FotosRecibidas.cs:39`, `:46-47`; prueba `FotosDelReceptorTests.cs:57` | vE 9 |
| 19 | Foto sin respuesta 404, no nombrada 422, otro dueño 403 | `FotosRecibidas.cs:42-44`, `:65-73` | vE 10 |
| 20 | JPEG cortado rechazado (sólo JPEG) | `FotosRecibidas.cs:34-36` | vE 11 |
| 21 | Guarda antes de contestar, sin `fsync` | `FotosRecibidas.cs:49-57`; `AlmacenDeRespuestas.cs:59-66`, `:74-79` | vE 12 |
| 22 | Contenido local; guarda encolando; `Encolable` sale con red y sesión | `01-Actualizacion-Sin-Tienda.md:64`, `:78`; `07-Red-Y-Autenticacion.md` §2.6 | vB 28 |

**Lo que no hace:**
- La respuesta se acepta sin sus fotos y sólo hay `Aceptada` y `CartaMuerta`: `RecepcionDeRespuestas.cs:96-98`, `:150-166`; `AlmacenDeRespuestas.cs:7-17` (vE 13).
- El listado no compara fotos esperadas con recibidas: `RecepcionDeRespuestas.cs:121-129` (vE 14).
- Sin manifiesto: `Demo/src/UICascaron.Core/Contracts/Encuestas/EnvioDeRespuesta.cs:19-26` (vE 15).
- Lo completo lo decide el teléfono: `EnvioConFotos.cs:92` (vE 16).
- Sólo JPEG de hasta 10 MB en memoria: `FotosRecibidas.cs:24`, `:32`; `RecepcionDeFotos.cs:24-32`; `AlmacenDeFotos.cs:110-121`; `ClienteDelReceptor.cs:67` (vE 17).
- `If-Match` no reconcilia las fotos: `RecepcionDeRespuestas.cs:83-88` (vE 19).
- Sin vista de incompletos: `:118-129` (vE 20).
- El teléfono borra cada foto al ser aceptada: `AlmacenDeFotos.cs:124-130` (vE 21).
- No descarta las conexiones del pool al cambiar de red, aunque invalida el chequeo y reintenta fallas de transporte: `MonitorDeRed.cs:82-93`; `ClienteDelReceptor.cs:95-98` (vB 11).

## 6. Dónde las voces no coinciden y qué corrige la carta

1. **¿Collect manda `*isIncomplete*`?** vA lo afirma leyendo el código (`COL/open-rosa/.../OkHttpConnection.java:153-195`, vA 8). vE lo deja `[SIN VERIFICAR]`, porque no tuvo búsqueda de código (vE 25, §3). Coinciden en que la documentación vigente no la menciona (vA 10; vE 25: cero apariciones en tres páginas; la wiki antigua responde 410).
2. **¿Qué hace el servidor con esa marca?** vA: no aparece en los dos archivos de recepción de Central que leyó (vA 13). vE: `[SIN VERIFICAR]` (vE 25). La lectura de vA es parcial: dos archivos.
3. **Estados de revisión de Central.** vA: Received, Edited, Has Issues, Approved, Rejected (CEN-SUB, vA 15). vE: `null`, `edited`, `hasIssues`, `rejected`, `approved` (CEN-SM), leídos del resumen de la página, sin la frase literal (vE 29). Es el mismo conjunto con otro nombre, pero con distinta verificación.
4. **Líneas del backoff.** vA 28 y vB 13 citan `:29-31`; vE 6, `:30-31`. Cotejado: la 29 es la pasada de 30 s y la 30–31 el backoff. Las dos son correctas para lo que citan.

**Lo que corrige la carta (README):**
- La premisa de §4 E («el envío por partes de OpenRosa […] marca un envío como incompleto») no se confirma en el protocolo. La marca es del cliente Collect (vA 8, 10), o no está verificada (vE 25). Central deduce lo completo de lo esperado (vA 13; vE 28).
- §3 «saber qué hace el servidor con un registro cuyas fotos todavía no llegaron»: lo acepta y lo lista como aceptado (vE 13, 14).
- `07-Red-Y-Autenticacion.md` §2.6 cita `SincronizadorDelOutbox.cs` L71–L85 y L23, que hoy son 74–89 y 29 (vB 29).

## 7. Diseño de la prueba de la fase siguiente

Diseño de vB §4, con los casos que suman vA y vE. En este tramo sólo se diseña: no se usan teléfonos ni emuladores (README §8).

**Qué se prueba.** Que lo encolado llegue al receptor completo y una sola vez cuando la red cambia, el DNS tarda o la red es lenta. Además, separar las causas a, b y c (vB 3). Se cuenta en el receptor, no en la app.

**Preparación.**
- Un guion crea N = 20 filas con claves conocidas: 15 sin fotos y 5 con fotos de 300 KB, 1 MB y 3 MB. Es la verdad esperada.
- Cada corrida usa un subdominio nuevo, para que ninguna caché tenga la respuesta.
- Un resolvedor DNS propio con demora D, respuesta conmutable entre las IP A y B, y TTL de 30 s; dos instancias del receptor escriben en el mismo registro.
- Una bitácora de cambios con relojes sincronizados.

| Id | Escenario | Variable |
|---|---|---|
| E1 | Referencia: red estable, DNS sano | — |
| E2 | Wifi a datos con un envío en curso | momento del corte |
| E3 | DNS lento en la red nueva | D = 0, 2, 5, 15, 30 s |
| E4 | El DNS cambia de respuesta (muere A, pasa a B) | separa a/c de b |
| E5 | Red lenta | `edge`, `umts`; `delay gprs` |
| E6 | Corte y vuelta en medio del PUT de una foto | 3 cortes por corrida |
| E7 | App cerrada y teléfono bloqueado (cuando exista el envío con la app cerrada) | Doze forzado o no |

**Herramientas.**
- Emulador: `gsm data off|on`, `network delay` y `network speed` (A8), y Doze con `dumpsys deviceidle force-idle` y `am set-inactive` (A1).
- Sin verificar: el wifi con `svc wifi`, el DNS con `-dns-server` o con `tc netem`, y si wifi y celular comparten la IP de origen en el emulador; todo `[SIN VERIFICAR]` (vB §4).
- Teléfono real: un router de prueba con el resolvedor propio. El cambio se provoca apagando el router, para que Android pase a datos solo; los datos móviles quedan con el DNS del operador.

| Medida | Definición | Éxito (propuesta de vB, se fija con E1) |
|---|---|---|
| m1 | claves aceptadas / esperadas | 100 % |
| m2 | claves contadas más de una vez | 0 |
| m3 | filas con todas sus fotos / filas con fotos | 100 % |
| m4 | primera llegada − servidor alcanzable | E1–E2 ≤ 10 s (07 §2.6); E3: D + 3 s + un paso de backoff |
| m5 | última llegada − primera | ≤ 60 s para 20 filas en E1 |
| m6 | PUT cortados por el tope de 20 s | se informa (confirma o descarta vB 8 y vE 18) |
| m7 | llegada con la app cerrada | todas, en la primera ventana de mantenimiento o al salir de Doze |

- Cada escenario corre 5 veces como mínimo; se informan la mediana y el máximo. Las cifras no se trasladan de un escenario a otro sin medirlas.
- **Qué modelo malo pasaría:** una app que vacía «Por enviar» sin mandar nada (por eso se mide en el receptor); un receptor que cuenta los repetidos como distintos (por eso se cuenta por clave); un DNS demorado con la respuesta en caché (por eso hay un nombre nuevo por corrida).
- **Cómo se leen E2–E4:** si E4 tarda más que el TTL en llegar a B, o E2 deja pedidos colgados, la causa es la conexión vieja o la IP guardada. Si sólo E3 empeora con D, es el DNS lento. Qué se hace en cada caso va en la Propuesta (vB B2, B4).

**Casos que suman las otras voces.**
- vE (P11): cortar la red entre el registro y la segunda foto; matar la app después del 201 de una foto y antes de su `.ok`; corromper un byte en tránsito; subida lenta con una foto de 10 MB.
- vA (§2, punto 4): que falte una parte deja el registro incompleto y visible en el receptor.

**Diferencia abierta.** vB define m3 con el receptor de hoy: fotos esperadas contra recibidas. vE pide contar los registros `Completo` cuyas huellas coincidan con las del teléfono, y eso supone un estado y un manifiesto que hoy no existen (vE 13, 15).

## 8. Lo que no se miró

- **Instrumentos.**
  - El código de KoboToolbox y de CommCare: duplicados, adjuntos que faltan, orden de envío, cuarentena (vA §3; vE §3).
  - En Survey123: los adjuntos grandes, el envío automático, lo que no sale y los ajustes de Connect.
  - El intervalo de envío de QuickCapture.
  - En Collect: el teléfono compartido, la implementación del planificador y el comprobante del envío manual.
  - En Central: la vista de lo pendiente por equipo y los metadatos de adjuntos presentes contra esperados.
  - SurveyCTO, Fulcrum y Magpi (vA §3).
  - Las páginas de CommCare, Kobo, el borrador del IETF y tus (vE 31–33).
- **Red.**
  - El manejador HTTP por defecto según la documentación, el webview al cambiar de red, la caché DNS de Android y el DNS privado (vB §3).
  - El permiso del trabajo iniciado por el usuario y el worker dentro del contenedor de MAUI (vB §3).
  - Las restricciones de cada fabricante (vB §3).
  - La documentación de `HttpClient.Timeout` (vB 8; vE 18).
- **Medidas.**
  - El tamaño real de las fotos de la captura y el gasto de batería (vB 27; vE 18).
  - Ninguna prueba del framework se corrió: no había `dotnet` y no se instala nada (vE 22).
  - Nada se probó en un teléfono ni en un emulador.
- **Temas que ninguna voz cubrió:**
  - iOS: las tres voces quedaron en Android.
  - La bajada de configuración y del estado del período en el framework, más allá de `BajarReferenciaAsync`.
  - Los conflictos del lado del framework.
  - El teléfono compartido: casi todo s/d en la tabla.
  - Las apps Trayecto y RelevamientoVial y la guía 7, que corresponden a `Impacto.md`.
- **Fuera de este informe:** el refutador y el jurado. Este informe consolida sólo las voces A, B y E.
