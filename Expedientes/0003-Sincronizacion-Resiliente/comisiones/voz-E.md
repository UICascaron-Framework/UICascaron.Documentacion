# Voz E · Que lo que se sube llegue completo

> Informe de la voz E (integridad de envíos) para el expediente 0003. Contrasta el sincronizador y el receptor del repositorio `UICascaron` con OpenRosa, ODK Central, CommCare y KoboToolbox, y propone el contrato mínimo del paquete completo. Las rutas son relativas al repositorio `UICascaron`. Las palabras son las de la carta (README §1).

## Índice

1. [Qué encontré](#1-qué-encontré)
   - 1.1 [Lo que el framework garantiza hoy de punta a punta](#11-lo-que-el-framework-garantiza-hoy-de-punta-a-punta)
   - 1.2 [Lo que no garantiza](#12-lo-que-no-garantiza)
   - 1.3 [Cómo lo resuelven los instrumentos de relevamiento](#13-cómo-lo-resuelven-los-instrumentos-de-relevamiento)
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)

Palabras propias de este informe:

| Palabra | Qué quiere decir |
|---|---|
| **Adjunto** | Un archivo de un registro: foto, audio o video. Hoy el framework sólo tiene fotos. |
| **Manifiesto** | La lista de adjuntos que el teléfono declara en el registro: identificador, tipo, tamaño en bytes y huella de cada uno. |
| **Huella** | El SHA-256 de los bytes del adjunto, en hexadecimal. |
| **Registro incompleto** | Un registro cuyos datos ya llegaron al servidor pero le falta al menos un adjunto del manifiesto. |

## 1. Qué encontré

### 1.1 Lo que el framework garantiza hoy de punta a punta

Del lado del teléfono:

1. **Las fotos se adjuntan todo o nada, antes de guardar la fila.** `Asociar` mueve las fotos a la carpeta de la clave y, si falta una, devuelve lo movido y no deja nada a medias. Fuente: `Demo/src/UICascaron.Core/Fotos/AlmacenDeFotos.cs:64-98`; se llama desde `Demo/src/UICascaron.Shell/Bridge/DespachadorDelPuente.cs:351`.
2. **Una foto que falta en el teléfono manda la fila a carta muerta sin enviar nada.** Fuente: `Demo/src/UICascaron.Core/Outbox/EnvioConFotos.cs:74-76`; prueba `Demo/tests/UICascaron.Core.Tests/Fotos/EnvioConFotosTests.cs:129` (`FotoQueFaltaRechazaSinMandarNada`).
3. **Primero la respuesta, después cada foto; la fila pasa a `Enviada` sólo si todas fueron aceptadas.** Fuente: `EnvioConFotos.cs:78-92` y `Demo/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs:187-192`; prueba `EnvioConFotosTests.cs:146` (`EnviadaSoloConTodasLasFotos`).
4. **El reintento sube sólo lo que falta.** Cada foto aceptada deja una marca `.ok` y se borra su `.jpg`; el estado de cada foto sale de esos archivos. Fuente: `EnvioConFotos.cs:81-87`, `AlmacenDeFotos.cs:100-130`.
5. **La carpeta del envío se borra después de guardar la fila como `Enviada`, nunca antes;** si la app se corta en el medio, la limpieza del arranque la borra. Fuente: `SincronizadorDelOutbox.cs:202-210` y `:56-69`.
6. **Lo que falla por red o servidor se reintenta con espera de 5 s a 10 min, sin límite de intentos;** lo rechazado queda en carta muerta, visible. Fuente: `SincronizadorDelOutbox.cs:30-31`, `:193-199`; clasificación de códigos en `Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:87-98`.
7. **Una respuesta que el receptor manda a carta muerta (422) no sube sus fotos,** y el teléfono las conserva con la fila. Fuente: `EnvioConFotos.cs:79`, `SincronizadorDelOutbox.cs:56-57`.

Del lado del receptor (`Demo/tools/UICascaron.Receptor/`, didáctico: un proceso, un candado y un archivo JSON, `AlmacenDeRespuestas.cs:39-42`):

8. **La respuesta es idempotente por su clave.** La misma respuesta otra vez es 200 y suma un reenvío; con otro contenido y sin `If-Match`, 428; con `If-Match` viejo, 412. Fuente: `RecepcionDeRespuestas.cs:61-98`.
9. **Cada foto es idempotente por `{clave, id}` y se compara por huella.** El receptor calcula el SHA-256 de lo que recibe; la misma foto es 200 «repetida» y otra con el mismo id es 409. Fuente: `FotosRecibidas.cs:39`, `:46-47`; prueba `Demo/tests/UICascaron.Gate.Tests/Receptor/FotosDelReceptorTests.cs:57` (`IdempotentePorClaveEId`).
10. **Una foto exige que su respuesta haya llegado (404), que la nombre (422) y que sea del mismo dueño (403).** Fuente: `FotosRecibidas.cs:42-44` y `:65-73`.
11. **Un JPEG cortado se rechaza** (tiene que ser un solo JPEG entero, sin bytes después del fin de imagen). Esto detecta el corte en tránsito, pero sólo para JPEG. Fuente: `FotosRecibidas.cs:34-36`.
12. **Lo aceptado queda guardado antes de contestar:** la foto se escribe en un temporal y se mueve, y el JSON se guarda dentro del candado antes de devolver el 201. Fuente: `FotosRecibidas.cs:49-57`, `AlmacenDeRespuestas.cs:59-66` y `:74-79`. No hay `fsync`: un corte de energía del servidor puede perder lo último, aceptable en un receptor didáctico.

### 1.2 Lo que no garantiza

13. **El receptor da por aceptada la respuesta antes de que lleguen sus fotos.** El estado se decide en el POST mirando sólo la definición y los valores; las fotos no cuentan. Fuente: `RecepcionDeRespuestas.cs:96-98` y `:150-166`. Los únicos estados son `Aceptada` y `CartaMuerta`: no existe «incompleta». Fuente: `AlmacenDeRespuestas.cs:7-17`.
14. **El listado cuenta como aceptadas las respuestas a las que les faltan fotos.** `GET /respuestas` separa `aceptadas` y `cartaMuerta` sin comparar `Envio.Fotos` con `FotosRecibidas`. Fuente: `RecepcionDeRespuestas.cs:121-129`. Cualquier proceso que consuma ese listado procesa registros incompletos.
15. **No hay manifiesto con tamaño y huella.** El envío declara sólo los ids de las fotos. Fuente: `Demo/src/UICascaron.Core/Contracts/Encuestas/EnvioDeRespuesta.cs:19-26`. El receptor calcula la huella (afirmación 9) pero no tiene contra qué compararla: no puede saber si lo que llegó es lo que el teléfono capturó.
16. **«Completo» lo decide el teléfono, no el servidor.** La fila pasa a `Enviada` porque el bucle local recibió un 2xx por cada foto; ninguna respuesta del receptor dice «el registro está completo». Fuente: `EnvioConFotos.cs:92`.
17. **Sólo fotos JPEG de hasta 10 MB, en memoria de los dos lados.** Fuente: `FotosRecibidas.cs:24` y `:32`, `RecepcionDeFotos.cs:24-32`; en el teléfono, `AlmacenDeFotos.cs:110-121` (lee el archivo entero) y `ClienteDelReceptor.cs:67` (`ByteArrayContent`). Los ids se validan con la forma de una foto (`EnvioConFotos.cs:70-72`). No hay camino para audio ni video.
18. **Toda petición al receptor, también el PUT de una foto, tiene un tiempo máximo de 20 s.** Fuente: `ClienteDelReceptor.cs:41` y `Demo/src/UICascaron.Shell/FabricaHttp.cs:23-27`. Cuenta: subir 10 MiB en 20 s pide al menos 10 × 1 048 576 × 8 / 20 ≈ 4,2 Mbit/s sostenidos. Con menos subida, una foto de ese tamaño agotaría el tiempo en cada intento y, sin subida reanudable, volvería a empezar de cero para siempre (`EnvioConFotos.cs:86`, `SincronizadorDelOutbox.cs:196-199`). `[SIN VERIFICAR]`: que `HttpClient.Timeout` abarque el envío del cuerpo (no abrí la documentación de .NET) y el tamaño real de las fotos que produce la captura.
19. **Modificar una respuesta con `If-Match` conserva las fotos recibidas pero no las reconcilia con la lista nueva.** Fuente: `RecepcionDeRespuestas.cs:83-88`. Una foto quitada queda guardada y una agregada no cambia ningún estado.
20. **No hay vista de incompletos para el administrador.** Con autenticación, `GET /respuestas` muestra sólo lo del dueño del token y el operador lee el archivo JSON. Fuente: `RecepcionDeRespuestas.cs:118-129`.
21. **El teléfono borra cada foto apenas el receptor la acepta, antes de que el registro esté completo.** Fuente: `AlmacenDeFotos.cs:124-130`. Con la afirmación 12 es correcto; el riesgo es que, si el servidor perdiera lo aceptado, no queda copia en el teléfono.
22. **Nada de esto está medido en un teléfono.** El propio diseño marca como NO VERIFICADO parte del comportamiento (`07-Red-Y-Autenticacion.md` §2.6, líneas 326-331). Yo tampoco corrí las pruebas citadas: no hay `dotnet` en el equipo donde trabajé y no se instala nada en este tramo.

### 1.3 Cómo lo resuelven los instrumentos de relevamiento

23. **OpenRosa: el servidor consume el POST entero, y si el envío pasa el tamaño máximo el cliente lo parte en varios POST, cada uno con el XML del formulario y uno o más adjuntos.** Cita: «The server MUST consume an entire HTTP POST in conformance with that protocol» y «it is recommended that the client split the POST into multiple individual POST requests, each containing the form's XML submission and one or more additional parts such that each partial POST request is no greater than maxSize». Fuente: <https://docs.getodk.org/openrosa-form-submission/>.
24. **OpenRosa: el 202 quiere decir guardado pero quizás no procesado, y no se reenvía.** Cita: «We got and saved your data, but may not have fully processed it. You should not try to resubmit.» Fuente: la misma página.
25. **La marca `*isIncomplete*` no figura en la documentación oficial vigente de ODK.** Bajé la especificación de envío y las dos páginas de la API de Central que cito abajo y busqué el texto: cero apariciones en las tres. La wiki antigua de la especificación (`bitbucket.org/javarosa/javarosa/wiki/FormSubmissionAPI`) devuelve 410. Que ODK Collect la mande en los POST partidos, y qué hace un servidor con ella, queda `[SIN VERIFICAR]`. La premisa de la carta (README §4 E) no se confirma con fuentes vigentes, así que el contrato de UICascaron no debería apoyarse en esa marca.
26. **ODK Central: el XML no puede cambiar entre los POST de un mismo envío.** Cita: «we impose the additional restriction that the Submission XML (`xml_submission_file`) may not change between requests», y el error 409: «A submission already exists with this ID, but with different XML. Resubmissions to attach additional multimedia must resubmit an identical xml_submission_file.» Fuente: <https://docs.getodk.org/central-api-openrosa-endpoints/>. Es la misma regla que el 428 del receptor (afirmación 8).
27. **ODK Central anuncia un máximo de 100 MB por POST.** Cita: «ODK Central will always provide an X-OpenRosa-Accept-Content-Length of 100 megabytes. In reality, this number depends on how the server has been deployed.» Fuente: la misma página.
28. **ODK Central guarda el envío aunque le falten adjuntos y muestra cuáles tiene.** Cita: «You can retrieve the list of expected Submission attachments at this route, along with a boolean flag indicating whether the server actually has a copy of the expected file or not.» Por su API REST los adjuntos ni siquiera viajan con el envío: «Unlike the OpenRosa Form Submission API, this interface does not accept Submission attachments upon Submission creation». Fuente: <https://docs.getodk.org/central-api-submission-management/>. Es lo más parecido a una vista de incompletos que encontré: lista de esperados con «lo tiene sí o no», sin tamaño ni huella del lado del envío.
29. **Los estados de revisión de Central no incluyen «incompleto»:** son `null`, `edited`, `hasIssues`, `rejected` y `approved`. Fuente: la misma página (lo leí en el resumen de la página abierta; no busqué la frase literal).
30. **En la bajada, Central sí usa huella:** el manifiesto de los archivos de un formulario omite los que faltan porque no puede dar su huella. Cita: «Any missing expected files will be omitted, as we cannot provide a `hash` or `downloadUrl` for them.» Fuente: <https://docs.getodk.org/central-api-openrosa-endpoints/>.
31. **CommCare: un `instanceID` repetido dentro del mismo proyecto reemplaza el envío anterior, y los adjuntos van en el mismo POST multiparte.** `[SIN VERIFICAR]`: lo vi sólo en el resumen del buscador de <https://commcare-hq.readthedocs.io/api/form-submission.html>, sin abrir la página.
32. **KoboToolbox: un UUID repetido con el mismo contenido devolvería 202, y con otro contenido 409.** `[SIN VERIFICAR]`: sale de un resumen de búsqueda sobre un cambio del servidor de Kobo, sin confirmar en qué versión rige.
33. **Subida reanudable estándar: el borrador del IETF «Resumable Uploads for HTTP» define `Upload-Offset`, `Upload-Complete` y la respuesta 104;** la última revisión que vi listada es la 14, de octubre de 2026. `[SIN VERIFICAR]`: visto en los resultados del buscador (<https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-resumable-upload-14>), sin abrir la página. La extensión de verificación por suma de tus tampoco la abrí.

**Lo que tienen en común.** Ninguno de los instrumentos que miré declara tamaño y huella de cada adjunto en el envío. ODK Central infiere los adjuntos esperados del propio XML y los marca como presentes o no; la integridad del archivo queda librada al transporte. UICascaron ya tiene una pieza mejor que OpenRosa, porque la lista de ids llega primero y es inmutable (afirmación 8), y otra igual a Central, porque el servidor rechaza un adjunto distinto con el mismo id (afirmación 9). Le faltan el estado «incompleto» en el servidor y la comparación contra lo que el teléfono declaró.

## 2. Qué conviene tomar para UICascaron

Propuesta. Las K1 se comprueban con una prueba; las K2 las decide la mesa con aviso al PO; las K3 son preguntas al PO, sin respuesta por defecto.

| # | Propuesta | Clase | Por qué |
|---|---|---|---|
| P1 | **Manifiesto en el envío.** `EnvioDeRespuesta` suma `adjuntos: [{ id, tipo, bytes, sha256 }]`. El teléfono lo calcula cuando `Asociar` mueve el archivo a la carpeta del envío, antes de guardar la fila, y no lo cambia más. `fotos` queda como forma vieja: sin manifiesto, el servidor compara sólo ids. | K2 | Afirmaciones 15 y 1. La huella se calcula una vez sobre los bytes que van a viajar. |
| P2 | **Estados del registro en el servidor:** `Incompleto` (datos recibidos, falta algún adjunto del manifiesto), `Completo` (todos los adjuntos recibidos con tamaño y huella iguales al manifiesto) y `CartaMuerta` (como hoy). El paso a `Completo` es atómico y ocurre al aceptar el último adjunto. Un registro sin adjuntos nace `Completo`. | K2 | Afirmaciones 13 y 28. |
| P3 | **Sólo lo `Completo` cuenta.** Listados, exportes, totales y cualquier procesamiento posterior leen sólo registros completos; `aceptadas` pasa a querer decir completas. | K2 | Afirmación 14. Es lo que pide la carta: no contar ni procesar hasta tener el registro completo. |
| P4 | **El servidor dice qué falta.** El POST del registro contesta `{ estado, faltan: [ids] }` (201 la primera vez, 200 la repetida, como hoy) y cada PUT de un adjunto contesta lo mismo después de guardarlo. | K2 | Afirmación 16. Le da al teléfono el estado del servidor en cada paso. |
| P5 | **La fila pasa a `Enviada` cuando el servidor contesta `Completo`, no cuando el bucle local terminó.** Si el bucle terminó y el servidor sigue diciendo `Incompleto`, la fila sigue pendiente y se vuelven a subir los ids de `faltan` aunque tengan marca `.ok`, si el archivo todavía está en el teléfono. | K2 | Afirmaciones 16 y 21. Con la regla de hoy, un receptor que contesta 201 y descarta pasaría. Con esta, no. |
| P6 | **Cada adjunto se verifica contra el manifiesto.** Si el tamaño o la huella no coinciden, 422 con motivo «la huella no coincide». El teléfono reintenta una vez (pudo ser el tránsito); si vuelve a fallar, la fila va a carta muerta con el motivo, porque el archivo local ya no es el que se declaró. | K2 | Afirmaciones 9, 11 y 15. Sirve también para audio y video, que no tienen la comprobación estructural del JPEG. |
| P7 | **Idempotencia de dos niveles.** El registro, por su clave (como hoy). El adjunto, por `{clave, id}` y huella: misma huella, 200; otra huella, 409 (como hoy, `FotosRecibidas.cs:46-47`). Una modificación con `If-Match` que cambia el manifiesto recalcula el estado: puede volver de `Completo` a `Incompleto`. | K2 | Afirmaciones 8, 9 y 19; Central aplica la misma regla de XML inmutable (afirmación 26). |
| P8 | **Subida reanudable debajo del PUT, no en su lugar.** Hasta un umbral, el adjunto sale en un PUT como hoy. Por encima (el video de RelevamientoVial), el PUT abre un recurso de subida con desplazamiento; el tamaño y la huella del manifiesto definen el final, y el servidor verifica la huella al cerrar la subida antes de pasar el adjunto a recibido. El estado del registro no cambia por partes sueltas: sólo cuenta el adjunto cerrado y verificado. | K2 (protocolo: borrador del IETF o tus) | Afirmaciones 17, 18 y 33. El umbral lo fija la medición de P11. |
| P9 | **Tiempo máximo según el tamaño.** El PUT de un adjunto no usa los 20 s fijos del registro: o se calcula por tamaño, o el adjunto grande va por P8. | K1, después K2 | Afirmación 18. Primero hay que medir si hoy una foto grande agota el tiempo con subida lenta. |
| P10 | **Vista de incompletos para el administrador:** clave, dueño, cuándo llegaron los datos, última actividad, y por cada adjunto del manifiesto id, tipo, bytes y si llegó. El registro se marca «trabado» si no tiene actividad por un tiempo dado. | K2 (contenido) y K3 (plazo y datos) | Afirmaciones 20 y 28. Es la lista de Central con «lo tiene sí o no», más el tamaño y el plazo. |
| P11 | **La prueba de la fase siguiente cuenta en el receptor los registros `Completo` con huellas iguales a las del teléfono,** no el «Por enviar» ni las filas `Enviada`. Casos: cortar la red entre el registro y la segunda foto; matar la app después del 201 de una foto y antes de su marca `.ok`; corromper un byte en tránsito; subida lenta con una foto de 10 MB. | K1 | Afirmaciones 16, 18 y 22. Con cualquier otra cuenta, un modelo que vacía la lista sin enviar pasaría la prueba. |
| P12 | **No apoyarse en `*isIncomplete*`.** El estado incompleto se deriva del manifiesto, no de una marca del cliente. | K1 | Afirmación 25. |

**Preguntas para el PO (K3), sin respuesta por defecto:**

- **Q1.** ¿El administrador ve los datos de un registro incompleto o sólo que existe y qué le falta? Propuesta: ve sus datos marcados como «incompleto», pero el registro no entra en totales ni exportes.
- **Q2.** ¿Después de cuánto tiempo sin actividad un incompleto se marca «trabado» y se avisa? Propuesta: 72 horas, porque la carta habla de encuestas tomadas sin señal durante días. Es una cifra a medir con el uso, no una regla.
- **Q3.** ¿Puede el administrador cerrar un incompleto como «aceptado sin el adjunto» (por ejemplo, si se perdió el teléfono)? Propuesta: sí, con su motivo y su firma, y que quede distinguido de un `Completo`.

**Cómo se combina todo.** La clave del registro y el manifiesto llegan primero y no cambian (P1, P7). Cada adjunto sube entero (PUT) o por partes (P8), se verifica contra el manifiesto (P6) y recién entonces cuenta. El servidor publica el estado y lo que falta en cada respuesta (P4), y el teléfono cierra la fila con el `Completo` del servidor (P5). Reenviar cualquier tramo es seguro, porque los dos niveles son idempotentes (P7).

## 3. Lo que no pude mirar

- **El código de ODK Collect, Central, Kobo y CommCare.** No tuve una búsqueda de código en GitHub disponible. Qué manda Collect en un envío partido y cómo Central guarda un envío al que le faltan adjuntos están documentados (afirmaciones 26 y 28), pero no los vi en el código.
- **Las páginas de CommCare, KoboToolbox, del borrador del IETF y de tus.** Me limité a tres páginas abiertas y usé las tres en ODK, que es el caso que nombra la carta. Lo de CommCare, Kobo y la subida reanudable queda `[SIN VERIFICAR]` (afirmaciones 31 a 33).
- **La documentación de `HttpClient.Timeout`** y el tamaño real de las fotos que produce `camera.capture` (afirmación 18).
- **Las pruebas del framework.** Las cité por nombre y línea, pero no las corrí: no hay `dotnet` en el equipo y no se instala nada.
- **La bajada,** salvo la huella del manifiesto de Central (afirmación 30). Queda para quien tome el frente A.
- **Los campos de metadatos extendidos de Central** (adjuntos presentes contra esperados). Un hilo del foro de ODK los nombra, pero no aparecen en la página de la API que bajé.
