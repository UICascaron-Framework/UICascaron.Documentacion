# Voz A · Cómo sincronizan los instrumentos de relevamiento

> Informe del frente A del expediente 0003 (ver `README.md` §4 A). Escrito sin ver los informes de las otras voces. Cada afirmación lleva su fuente: un enlace que se abrió en la consulta o un archivo con su línea. Lo que no se pudo abrir va como `[SIN VERIFICAR]`. Los dos repositorios de ODK se leyeron en estos commits: ODK Collect `dce0f30d` (18/12/2026) y ODK Central backend `05bd6690` (11/12/2026).

## Índice

1. [Qué encontré](#1-qué-encontré)
   - [1.1 ODK Collect y el protocolo OpenRosa](#11-odk-collect-y-el-protocolo-openrosa)
   - [1.2 ODK Central](#12-odk-central)
   - [1.3 KoboToolbox (KoboCollect)](#13-kobotoolbox-kobocollect)
   - [1.4 ArcGIS Survey123 y QuickCapture](#14-arcgis-survey123-y-quickcapture)
   - [1.5 CommCare](#15-commcare)
   - [1.6 CSPro (CSEntry)](#16-cspro-csentry)
   - [1.7 Lo que ya hace UICascaron, para comparar](#17-lo-que-ya-hace-uicascaron-para-comparar)
   - [1.8 Tabla comparativa](#18-tabla-comparativa)
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)

Enlaces a código: `COL` = `https://github.com/getodk/collect/blob/dce0f30d3a327fd599d92fa624cfc2b56748839b/`, `CEN` = `https://github.com/getodk/central-backend/blob/05bd66908394cf6b949741c77a594340fda1a4f4/`.

## 1. Qué encontré

### 1.1 ODK Collect y el protocolo OpenRosa

1. **Envío automático con cuatro valores.** El ajuste tiene `OFF`, `WIFI_ONLY`, `CELLULAR_ONLY` y `WIFI_AND_CELLULAR`. Fuente: `COL/settings/src/main/java/org/odk/collect/settings/enums/AutoSend.kt:7-10`. La documentación lo describe así: «When enabled, forms are sent immediately when they are finalized, if the device can connect to the Internet» y se puede elegir «whether to send over WiFi, cellular data, or both» (https://docs.getodk.org/collect-settings/, «Form submission»).
2. **El envío automático es trabajo diferido en segundo plano con condición de red.** `scheduleAutoSend` traduce el ajuste a una condición (`WIFI_ONLY` → `NetworkType.WIFI`, `CELLULAR_ONLY` → `NetworkType.CELLULAR`, ambos → sin condición, apagado → no programa nada) y llama a `scheduler.networkDeferred(...)`. Fuente: `COL/collect_app/src/main/java/org/odk/collect/android/backgroundwork/FormUpdateAndInstanceSubmitScheduler.java:70-86`. Que ese `Scheduler` esté implementado con WorkManager es `[SIN VERIFICAR]`: no abrí la implementación.
3. **Reintentos exponenciales con tope.** La tarea de envío declara `maxRetries = 13` con el comentario «Stop trying when backoff is > 5 days», política `EXPONENTIAL` y espera inicial de 60 000 ms. Fuente: `COL/collect_app/src/main/java/org/odk/collect/android/backgroundwork/SendFormsTaskSpec.kt:29-31`.
4. **Lo que no sale vuelve a la cola; no hay «carta muerta».** Un envío fallido deja el formulario en `STATUS_SUBMISSION_FAILED` y uno logrado en `STATUS_SUBMITTED` (`COL/.../instancemanagement/send/OpenRosaServerInstanceUploader.kt:279` y `:287`). El envío automático toma tanto los finalizados como los fallidos: `Instance.STATUS_COMPLETE, Instance.STATUS_SUBMISSION_FAILED` (`COL/.../instancemanagement/send/autosend/InstanceAutoSendFetcher.kt:16-17`).
5. **Las listas que ve el usuario.** Borradores (con una marca roja «Errors» si faltan respuestas), «Ready to send» y «Sent». «Finalized forms are available from the Ready to send screen where they can be viewed or sent but not edited»; «Uploading a filled form from within the Collect app changes that filled form's status from finalized to sent»; «Sent forms remain viewable from the Sent list until they are deleted». Desde la versión 2025.2 se pueden editar los finalizados o enviados que siguen en el teléfono, apagado por defecto y habilitado desde el formulario. Fuente: https://docs.getodk.org/collect-forms/.
6. **Borrar al enviar.** «When enabled, filled forms are deleted as soon as they are sent» (https://docs.getodk.org/collect-settings/).
7. **Antes de subir, un HEAD que negocia el tamaño.** Collect hace un HEAD, lee `X-OpenRosa-Accept-Content-Length` y, si no viene, usa 10 000 000 bytes. Sólo da por subido un 201 o un 202. Fuente: `COL/.../send/OpenRosaServerInstanceUploader.kt:61`, `:90-96` y `:192`.
8. **Envío por partes con `*isIncomplete*`.** Collect arma varios POST: **cada parte lleva el XML del formulario** y suma archivos hasta que se pasaría del tamaño negociado o de 100 archivos. Entonces agrega la parte `*isIncomplete*` = `yes` y manda. Si una parte no recibe 201 o 202, corta. Fuente: `COL/open-rosa/src/main/java/org/odk/collect/openrosa/http/okhttp/OkHttpConnection.java:153-195` (XML en `:165`, corte en `:180-184`, respuesta en `:194-195`).
9. **La unidad de reanudación es el archivo, no el byte.** Deducción de 4 y 8: si falla una parte, el formulario queda fallido y el próximo intento vuelve a llamar a `uploadSubmissionAndFiles` con todos los archivos. No hay subida reanudable de un archivo grande. Es una lectura del código, no una prueba.
10. **Lo que dice el protocolo.** «A form should not be assumed to be submitted until a `201` or `202` response code is received»; para el 202, «You should not try to resubmit»; se recomienda que el cliente «split the POST into multiple individual POST requests», con 10 MB como «a reasonable lower limit» para partir; antes del primer POST, un HEAD para negociar la autenticación. La página del protocolo **no menciona** `*isIncomplete*`: la marca está en el código de Collect (afirmación 8). Fuente: https://docs.getodk.org/openrosa-form-submission/.
11. **Bajada de formularios en tres modos.** «Manual» («The default mode in Collect»), «Previously downloaded forms only» («Enumerators will receive a notification when one or more forms on the device have an update available») y «Exactly match server» («Collect will automatically download and update forms based on what's on the server»), con una frecuencia de revisión configurable (https://docs.getodk.org/collect-settings/, «Form update»). El modo «igualar al servidor» se programa como tarea repetida con condición de red: `COL/.../backgroundwork/FormUpdateAndInstanceSubmitScheduler.java:60`.
12. **Ajustes protegidos con clave de administrador.** «If a password is set, when settings are opened, the Protected section will only contain Unlock protected settings» (https://docs.getodk.org/collect-settings/).

### 1.2 ODK Central

13. **El completo se deduce de lo esperado, no de una marca del teléfono.** En los archivos de recepción leídos no aparece `isIncomplete` (búsqueda en `CEN/lib/resources/submissions.js` y `CEN/lib/model/query/submission-attachments.js`). Los adjuntos se definen como «files that are expected to exist given the submission xml data and the form XForms xml definition» (`CEN/lib/model/query/submission-attachments.js:10-11`).
14. **Reenviar es agregar lo que faltaba.** Si llega un envío con un `instanceID` que ya existe y el XML es idéntico byte a byte, Central agrega los adjuntos recibidos (`SubmissionAttachments.upsert`). Si el XML difiere, responde `xmlConflict`. Si no existe, crea el registro. Una violación de unicidad se traduce a `duplicateSubmission`. Fuente: `CEN/lib/resources/submissions.js:152-165`. El upsert sólo acepta los archivos que figuran como esperados: `CEN/lib/model/query/submission-attachments.js:103-109`.
15. **Lo que ve el administrador.** «If a submission is missing expected media uploads, you will see a warning here». Estados de revisión: Received (el de entrada), Edited, Has Issues, Approved y Rejected; «rejected submissions will still be included in your data exports unless you filter them out yourself». Fuente: https://docs.getodk.org/central-submissions/.
16. **Conflictos en datos compartidos (Entities).** Central «always applies any changes it receives at the time and in the order it receives them». Marca «Parallel update» si las propiedades no se pisan y «Conflict» si sí, y el administrador cierra con «Mark as Resolved». Collect «attempts to send Submissions in the order they were created»; si llega una actualización fuera de orden, Central «will hold the newer Submission for up to 5 days», y después la procesa igual y marca conflicto. Fuente: https://docs.getodk.org/central-entities/.

### 1.3 KoboToolbox (KoboCollect)

17. **Mismos ajustes que Collect.** Para el envío automático, «You can specify whether to send over WiFi, cellular data, or both», y sin señal «your finalized forms will be queued to send as soon as connectivity is established». La bajada es manual por defecto («The default mode, in which enumerators manually manage updating forms»), hay frecuencia de revisión y borrado al enviar. La clave de administrador «can help prevent data collectors from modifying settings in the field». Fuente: https://support.kobotoolbox.org/kobocollect_settings.html.
18. Que KoboCollect sea una variante de ODK Collect es `[SIN VERIFICAR]`: la página no lo dice, aunque los ajustes y sus textos coinciden con los de Collect.

### 1.4 ArcGIS Survey123 y QuickCapture

19. **Survey123: cuatro carpetas y envío manual.** Inbox (lo bajado de la capa, si el autor la habilita), Drafts, Outbox («completed surveys that have not yet been submitted») y Sent (sólo si el autor la habilita). El botón Send del Outbox envía todos los registros. La página no describe envío automático. «Update» sobre una encuesta bajada «replaces the locally saved survey with the latest update», con un botón «Download updates». Fuente: https://doc.esri.com/en/arcgis-survey123/latest/capture/field-app/quickreferencegetanswers.html.
20. **Survey123: errores con código y reparación local.** Si el envío falla, el error trae un número con su diagnóstico (por ejemplo 498, «Invalid token») y se vuelve al Outbox. Para recuperar datos están «Settings > Advanced» y el botón «Fix Database». Fuente: https://doc.esri.com/en/arcgis-survey123/latest/capture/field-app/troubleshootgetanswers.html.
21. Que el autor pueda apagar la carpeta Sent y habilitar la edición de lo enviado desde Survey123 Connect es `[SIN VERIFICAR]`: salió en el resumen de una búsqueda y no abrí la página.
22. **QuickCapture: automático siempre que hay red.** «While your device is online, your captured records are automatically sent»; «If your device is offline, your captured records are automatically sent the next time you're online»; al cerrar el proyecto con red, «all data is sent»; y «If you sign out while offline, you cannot sign in again until you are next online». Fuente: https://doc.esri.com/en/arcgis-quickcapture/latest/capture/guidedtour-capture.html.
23. Que el envío automático de QuickCapture corra cada 30 s por defecto y que se pueda apagar en «Settings > Autosend» es `[SIN VERIFICAR]`: la página de preguntas frecuentes llegó vacía.

### 1.5 CommCare

24. **Ajustes de la app.** «Auto-Sync Frequency: How often the application should automatically sync with the server»; «Unsent Form Limit: The number of unsent forms you can have on the phone before highlighting the number of unsent forms in red warning text»; «Unsynced Time Limit: How long the application can go without syncing with the server before highlighting the sync message in red warning text»; «Auto Update Frequency» para la app; «Days for Review: For how long completed forms remain in the Saved menu before they are erased from the phone»; «Login Duration» con cierre de sesión automático; e «Incomplete Forms» para los formularios empezados y no terminados. Fuente: https://dimagi.atlassian.net/wiki/display/commcarepublic/Advanced+Application+Settings.
25. Que CommCare mande los formularios de a uno y en orden, porque su procesamiento depende del orden, y que los no enviados no se puedan abrir uno por uno (sólo se ve su cantidad bajo «Sync with Server») es `[SIN VERIFICAR]`: viene del foro de Dimagi en el resumen de una búsqueda.

### 1.6 CSPro (CSEntry)

26. **Sincronización por caso, a demanda.** CSPro «only sends cases that are new or have been modified since the last synchronization». Se puede sólo enviar, sólo recibir o las dos cosas. Hay un modo Bluetooth entre dos equipos sin internet, con el servidor pasivo. La app se actualiza volviendo a desplegarla y con «Update Installed Applications» o con `syncapp` desde la lógica. La página no describe sincronización automática en segundo plano: se sincroniza «When an interviewer is able to connect to the Internet», o desde la lógica con `syncconnect`/`syncdata`/`syncdisconnect`. No da una regla de conflictos: sólo dice que dos equipos que no editan el mismo caso a la vez «may both synchronize to the same server without overwriting each other's data». Fuente: https://csprousers.org/help/CSPro/synchronization.html.
27. Que con CSWeb los datos vayan a MySQL y con Dropbox o FTP a archivos en `CSPro/DataSync` es `[SIN VERIFICAR]`: es una respuesta del foro, vista en el resumen de una búsqueda.

### 1.7 Lo que ya hace UICascaron, para comparar

28. El sincronizador es idempotente por clave, ordena por entidad, deja lo rechazado en «carta muerta» visible en Diagnóstico y cuenta una respuesta con fotos como enviada sólo cuando llegaron todas (`Demo/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs:15-24`). Pasa cada 30 s y espera entre 5 s y 10 min para reintentar (`:29-31`).

### 1.8 Tabla comparativa

Los números entre corchetes remiten a las afirmaciones. «s/d» quiere decir que no lo encontré en lo que abrí.

| Instrumento | Bandeja y estados | Automático y red | Manual | Reintentos y lo que no sale | Reanudable | Comprobante | Qué baja y cuándo | Conflictos | Teléfono compartido | Qué ve el administrador |
|---|---|---|---|---|---|---|---|---|---|---|
| ODK Collect | Borrador, Listo para enviar, Enviado; el fallido queda marcado [4][5] | Apagado, sólo wifi, sólo datos o ambos; en segundo plano con condición de red [1][2] | Botón Send en el final y en la lista [5] | Exponencial desde 60 s, 13 intentos (más de 5 días); vuelve a la cola, sin carta muerta [3][4] | Por partes; la unidad es el archivo, no el byte [8][9] | Lista Enviados, borrado al enviar opcional [5][6] | Formularios: manual, sólo lo ya bajado con aviso, o igual al servidor con frecuencia [11] | Entities: se aplica en orden de llegada y se marca para revisar [16] | s/d | (ver Central) |
| ODK Central | — | — | — | Acepta el reenvío: XML idéntico agrega adjuntos; distinto da conflicto [14] | Recibe por partes [14] | — | Sirve formularios y Entities [11][16] | Parallel update / Conflict, resuelve el administrador [16] | — | Aviso de adjuntos faltantes; estados de revisión [15] |
| KoboCollect | Como Collect [17] | Wifi, datos o ambos; encola sin señal [17] | s/d | s/d | s/d | Borrado al enviar [17] | Manual por defecto, con frecuencia [17] | s/d | s/d | s/d |
| Survey123 | Inbox, Drafts, Outbox, Sent [19] | No descrito [19] | Send envía todo el Outbox [19] | Error con código, vuelve al Outbox [20] | s/d | Carpeta Sent si el autor la habilita [19] | «Download updates» manual [19] | s/d | s/d | s/d |
| QuickCapture | s/d | Siempre que hay red [22] | s/d `[SIN VERIFICAR]` [23] | Reintenta al volver la red [22] | s/d | s/d | s/d | s/d | Sin red no se vuelve a entrar tras salir [22] | s/d |
| CommCare | Guardados por N días; incompletos opcionales [24] | Frecuencia de sincronización automática [24] | «Sync with Server» [25] | s/d | s/d | Advertencia roja por pendientes y por tiempo sin sincronizar [24] | Actualización de la app con frecuencia [24] | s/d | Cierre de sesión por tiempo [24] | s/d |
| CSPro | Casos nuevos o modificados [26] | No descrito [26] | Desde la lógica o al conectarse [26] | s/d | s/d | s/d | `syncapp` o actualizar la app instalada [26] | Sin regla; no editar el mismo caso a la vez [26] | s/d | s/d |

## 2. Qué conviene tomar para UICascaron

Clases según `README.md` §1. Son propuestas: el refutador y el jurado las juzgan.

1. **Envío automático con los mismos valores que Collect y Kobo, como trabajo en segundo plano con condición de red** [1][2][17]. Hoy el sincronizador corre sólo con la app viva (README §3). El PO aceptó tres valores (apagado, sólo wifi, wifi y datos). Collect agrega «sólo datos». — **K3**: ¿se agrega «sólo datos»? Propuesta: no para Trayecto. **K2**: que el envío automático lo programe el sistema con condición de red y no un bucle de la app. Cómo hacerlo es del frente B.
2. **Reintento exponencial con tope, separado de la carta muerta** [3][4][28]. Collect distingue el fallo de red, que reintenta durante días y vuelve a la cola, del rechazo. UICascaron ya distingue el rechazo (carta muerta). Conviene que el fallo de red no termine nunca en carta muerta y que su tope se mida en días, no en minutos. — **K2**. Las cifras de Collect (60 s, 13 intentos) no se trasladan: hay que medirlas con nuestro uso.
3. **Paquete completo deducido del registro en el servidor, como Central** [13][14][15]. Central no confía en una marca del teléfono: sabe qué adjuntos espera por el formulario y los datos, y avisa si falta alguno. Tomar tres reglas: (a) cada parte repite los datos del registro, para que el servidor procese cualquier parte sola [8]; (b) el reenvío con la misma clave y los mismos datos sólo agrega los adjuntos que faltaban; (c) la misma clave con datos distintos es un conflicto que no se cuenta como duplicado [14]. Con un manifiesto explícito (frente E), lo esperado sale del manifiesto. — **K2**.
4. **Una marca de incompleto del cliente no alcanza sola** [8][10]. Un cliente con errores que nunca manda la última parte deja el registro «incompleto» para siempre, y uno que omite la marca lo da por completo. El servidor tiene que contrastar contra lo esperado. — **K1**: se comprueba con una prueba del receptor (una parte que falta → el registro queda incompleto y visible).
5. **La subida reanudable no está resuelta en los instrumentos que miré** [9]. Collect reanuda por archivo, no por byte. Para el video de RelevamientoVial hace falta otra cosa. — **K2**: se elige el protocolo de subida reanudable en la fase de diseño, fuera de este frente.
6. **Bajada con tres modos, como Collect** [11][17][19][26]: manual, «sólo actualizar lo que ya tengo, con aviso» e «igualar al servidor con frecuencia». El plan de trabajo de RelevamientoVial, que «baja solo cuando hay internet» (README §5), es el tercer modo. — **K2** para el mecanismo; **K3** para el modo por defecto de cada app.
7. **Avisos por umbral en el teléfono, como CommCare** [24]: la cantidad de pendientes y el tiempo sin sincronizar se ponen en rojo al pasar un límite que fija el administrador. Completa la «Última sincronización» que el PO ya aceptó (README §2). — **K2** el mecanismo; **K3** los valores por defecto.
8. **Lista de enviados en el teléfono, con borrado al enviar configurable** [5][6][19][24]. Collect conserva lo enviado hasta que se borra, CommCare lo borra a los N días y Survey123 deja que el autor apague la carpeta. Es la base del comprobante «Datos sincronizados». — **K3**: ¿cuántos días se guarda lo enviado en Trayecto y en RelevamientoVial?
9. **Conflictos: alta sin conflicto; lo compartido, en orden de llegada y marcado** [16][26]. Una encuesta es un alta con clave propia, que no choca con nada. Los datos que se editan en dos lados (asignaciones, estado del período) siguen la regla de Central: aplicar en orden de llegada, marcar la superposición y que la resuelva el administrador. — **K2**.
10. **Teléfono compartido** [22][24]. Lo verificado es poco: QuickCapture no deja volver a entrar sin red después de salir, y CommCare cierra la sesión por tiempo. — **K3**: ¿un usuario por teléfono, o varios con bandejas separadas? Propuesta: un usuario por teléfono en la primera versión, y no dejar cerrar la sesión con pendientes sin una advertencia.
11. **Ajustes protegidos** [12][17]: la clave de administrador de Collect y Kobo responde a la misma necesidad que los ajustes «fijos» del tramo 2. — **K2**, para el tramo 2.

## 3. Lo que no pude mirar

- **Código de KoboToolbox** (KPI y el receptor OpenRosa de Kobo): no vi cómo trata `*isIncomplete*`, los duplicados ni los adjuntos que faltan.
- **Código de CommCare** (CommCare Core y CommCare HQ): no vi el orden de envío, la cuarentena de formularios ni el teléfono compartido. Las afirmaciones 25 y 27 quedaron `[SIN VERIFICAR]`.
- **Survey123**: la subida de adjuntos grandes, el envío automático (si existe), qué pasa con lo que no sale tras varios intentos, y los ajustes de Connect (afirmación 21).
- **QuickCapture**: el intervalo y el apagado del envío automático (afirmación 23); la página de preguntas frecuentes llegó vacía.
- **ODK Collect**: el teléfono compartido (proyectos y usuarios), la implementación del `Scheduler` (afirmación 2) y el comprobante que se ve al terminar un envío manual.
- **ODK Central**: la vista del administrador de lo pendiente por equipo o usuario (fecha del último envío). Sólo leí el aviso de adjuntos faltantes.
- **Otros instrumentos** (SurveyCTO, Fulcrum, Magpi): no los miré.
