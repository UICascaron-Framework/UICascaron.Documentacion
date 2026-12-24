# Propuesta · expediente 0004, segunda parte · El panel gobierna la configuración del equipo y ve sus eventos

Esta segunda parte se apoya en la primera (`../Propuesta.md`, que el PO contestó entera el 2026-12-23) y no la reabre.

## Índice

0. Palabras · 1. Dictamen · 2. Capacidades · 3. Decisiones técnicas con aviso · 4. Para el PO · 5. Lo que queda afuera

## 0. Palabras

Las de esta parte (`README.md` §1) y de la primera parte (`../Propuesta.md` §1), más:

| Palabra | Qué significa acá |
|---|---|
| Acceso a la configuración | La clave fijable `config.acceso`: `abierta` o `cerrada`. |
| Excepción de un equipo | Una etiqueta de un solo miembro, atada a un alias del alta. |
| `sec` | Número de secuencia que el equipo pone a cada evento; los huecos dicen qué se perdió. |
| Huella | Código derivado de una sola vía de los nombres de método de la pila; no deja reconstruir la pila. |
| Los 128 bytes | El resumen de estado que Android guarda del proceso y entrega en el arranque siguiente (API 30 o más; voz E, punto 12). |
| Diagnóstico pedido | El texto del registro local que la persona ve y acepta antes de que salga del equipo. |

## 1. Dictamen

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

Promedio de los jurados: 3,6 de 5 (`comisiones/dictamen.md` §2).

## 2. Capacidades

Cada capacidad es una pieza (`README.md` §3). Lo que la voz no comprobó sigue `[SIN VERIFICAR]` o `[SUPUESTO]`.

### 2.1 El acceso a la configuración (Q1)

- **Problema y qué hace.** El fijo bloquea clave por clave; el administrador no puede cerrar la pantalla entera. Con `cerrada`, el contenedor niega todo `config.set` con su motivo; el contenido lee el acceso y dibuja los candados. El tema nunca se niega (README §3). Lo que nunca se bloquea lo hace cumplir el contenedor, no el contenido (pregunta 9).
- **Activación.** El administrador fija `config.acceso` en un perfil; valor por defecto `abierta`. Sube con `config.managed`.
- **Puente.** `config.get` trae `config.acceso` como un ajuste más; `config.set` → error `AjusteFijo` con `motivo: "configuracion_cerrada"`. Clase SoloLocal (la de la primera parte).
- **Teléfono / servidor.** Una fila más en `ajustes`. El servidor: nada nuevo fuera del esquema.
- **Mínimo.** `abierta` y `cerrada`. `solo_lectura`, después.
- **Costo:** chico (la negación ya existe para el fijo). **Si se descarta:** el bloqueo sigue siendo clave por clave.

### 2.2 Volver a lo sugerido (Q2)

- **Problema y qué hace.** La elección «sólo con wifi» dejó datos sin subir durante semanas (dictamen §3, n.º 1). La acción borra la capa «usuario» de una clave en un equipo; no escribe sobre ella, así queda quién eligió (voz P, P1). Avisa en la app antes de aplicar y queda registrada.
- **Activación.** Pieza por app; encendida o apagada según la confirmación E.
- **Puente.** Ninguna llamada nueva: el contenido recibe `config.changed` y ve `modo: "sugerido"`.
- **Teléfono / servidor.** El teléfono borra la fila `usuario` y guarda el aviso; el servidor registra quién, cuándo y qué clave.
- **Mínimo.** Una clave por vez, con aviso y registro.
- **Costo:** chico. **Si se descarta:** sólo queda fijar, que es más duro para la persona.

### 2.3 Las excepciones de un equipo (Q3)

- **Problema y qué hace.** Un equipo necesita un ajuste distinto. Va como etiqueta de un miembro, primera en el orden; la resolución no cambia (voz P, P2). Cae al revocar el equipo o al darlo de alta de nuevo.
- **Activación.** Desde el panel, sobre un alias del alta.
- **Puente / teléfono.** Nada nuevo. **Servidor.** La lista «excepciones de un solo equipo», con desde cuándo rige y la marca «excepción sin vencimiento».
- **Mínimo.** La lista. El vencimiento, después. Antes de cerrarla, una prueba de reinstalación: hoy está `[SIN VERIFICAR]`.
- **Costo:** chico, en el panel. **Si se descarta:** perfiles por equipo, que cuestan uno por equipo con cada cambio de esquema.

### 2.4 Qué se configuró en este equipo (Q4)

- **Problema y qué hace.** El panel no ve qué rige en cada teléfono (`../Propuesta.md` §3.3). Una fila por clave: valor que rige, origen, de qué etiqueta viene y a cuál le ganó, valor pedido, estado, desde y motivo (voz P, P4). Estados mínimos: Aplicado, Pendiente, Rechazado, No rige y «sin contacto desde». Sin «Conflicto». Modelados sobre Intune [P1] `[SIN VERIFICAR: sin cita literal]`.
- **Activación.** Parte del panel, con el reporte de la primera parte.
- **Puente / teléfono.** Nada nuevo: usa el acuse y `device.report`. **Servidor.** `GET` de la vista por equipo y el filtro por estado.
- **Mínimo.** Los cinco estados. «El contenido no la usa», después: obliga a cada contenido a declarar sus claves (disidencia de costo; sin eso, «No rige» refleja sólo la pieza apagada).
- **Costo:** mediano, casi todo pantalla. **Si se descarta:** el panel da por aplicado lo que no rige.

### 2.5 Los eventos del equipo (Q5 y Q6)

- **Problema y qué hace.** Hoy una falla sin manejar guarda el mensaje y el detalle crudos y va a la cola (`Demo/src/UICascaron.Core/Fallas/CapturaDeFallas.cs:42-44`, voz E), contra la respuesta 5. El reporte suma «eventos desde la última confirmación» con campos `id`, `sec`, `fecha`, `tipo` y nada de texto libre (voz E, 2.1). Mínimo: `arranque`, `cierreAnterior`, `fallaSinManejo` con su huella, `sincronizacion`, `configuracionAplicada`, `motorWebCambio`, `descartados` y `contenidoNoListo` (este último sin fuente).
- **Activación.** Pieza «Eventos del equipo», por app. Apagada, la app anota en el equipo y el reporte sale sin la sección (voz E, 2.7).
- **Puente.** Ninguna llamada nueva para el contenido; `device.report` muestra la sección.
- **Teléfono.** `eventos.jsonl` con dos archivos rotados y el contador de descartes, que hoy falta (`ColaDeReportes.cs:105-110`). **Servidor.** Responde la última `sec` guardada y el equipo borra hasta ahí; marca los huecos.
- **Mínimo.** El catálogo, orden por `sec`, tope por reporte y por día, contador de descartes, una prueba de que ningún texto libre cruza y el cotejo de cada evento con la lista «Sí» (confirmación H). Cifras `[SUPUESTO]`, se miden antes de fijarlas: 16 KB por datos y 64 KB por wifi por reporte, 2 × 64 KiB en disco (voz E, 2.3 y 2.4).
- **Costo:** chico a mediano: registro, cola, cierre anterior y versión del WebView ya existen (voz E, 2.7). **Si se descarta:** el panel ve la última sincronización, no por qué un equipo se cae.

### 2.6 El reporte cuando la sincronización falla (Q7)

- **Problema y qué hace.** Si la sincronización falla, el reporte que dice por qué tiene que salir igual. Va por su camino (`POST equipos/reporte`), con la credencial de la instalación y antes de sincronizar; los 128 bytes dicen en qué estaba el proceso al morir; el silencio informa y no alarma (voz E, 2.6).
- **Activación.** Con la pieza 2.5.
- **Puente.** Nada nuevo. **Teléfono.** Escribe los 128 bytes antes de sincronizar o aplicar. **Servidor.** «Sin contacto desde» y el último resultado de `sincronizacion`.
- **Mínimo.** Lo anterior más `instalacion.id` en el registro de notificaciones (pregunta 11). La vista que cruza las dos fuentes, cuando se compruebe qué guarda el servicio de notificaciones `[SIN VERIFICAR]`.
- **Costo:** chico. **Si se descarta:** el reporte cae junto con la sincronización.

### 2.7 El diagnóstico pedido (respuesta 5)

- **Problema y qué hace.** El reporte no lleva mensaje ni pila; para entender una falla rara hace falta el texto. La respuesta 5 lo admite «salvo un diagnóstico pedido que la persona ve».
- **Quién lo pide.** El administrador o el encargado, desde el panel, para un equipo; o la persona, desde la pantalla de diagnóstico.
- **Cómo lo ve y lo acepta la persona.** El contenedor, no el contenido, abre una pantalla con el texto completo que saldría (mensaje y detalle del registro local) y dos botones: «Enviar» y «No enviar». Sin aceptación no sale nada.
- **Por dónde sube.** Una vez, por `POST equipos/diagnostico`, aparte del reporte; o a mano: «compartir el diagnóstico» por el medio que la persona tenga (voz E, 2.6).
- **Puente.** `diag.request {}` → `{enviado: bool}`; abre la pantalla del contenedor. Clase `[SIN VERIFICAR]` contra el capítulo 02.
- **Cuánto se retiene.** Hasta que se cierra el caso, con un máximo `[SUPUESTO]`; va con la pregunta 12.
- **Mínimo.** El envío a mano. El pedido desde el panel, después.
- **Costo:** chico. **Si se descarta:** las fallas raras se entienden sólo con el teléfono en la mano.

## 3. Decisiones técnicas con aviso

Siguen la numeración de la primera parte (`../ADR-0005-borrador.md` §3).

- **K2-15 (Q1).** Acceso `abierta`/`cerrada`; niega el contenedor; el tema y lo que nunca se bloquea quedan libres.
- **K2-16 (Q3).** Excepción de un equipo como etiqueta de un miembro, primera en el orden, con lista, «sin vencimiento» y caída al revocar o al dar de alta.
- **K2-17 (Q4).** Los cinco estados mínimos, sin «Conflicto»; «el contenido no la usa», después.
- **K2-18 (Q6).** Orden y acuse por `sec`, tope por reporte y por día, contador de descartes desde la primera versión; «qué ve la organización» muestra los dos topes, que rigen aunque la red la maneje el sistema operativo.
- **K2-19 (Q7).** Reporte por camino aparte con la credencial de la instalación y los 128 bytes; el silencio informa y no alarma.
- **K2-20 (ex K3 n.º 12).** Debajo de la API 30 no hay cierre anterior ni 128 bytes: se documenta y no se construye otro camino de captura. Reversible.
- **K1 (Q5).** El catálogo de 2.5. Coherencia lo pide K2 hasta hacer el cotejo con la lista «Sí»; evidencia, K2 para `contenidoNoListo`.

## 4. Para el PO

Las 12 K3 del dictamen §3, por el filtro de `../Propuesta.md` §6.

**Todas contestadas el 2026-12-23** (`../Mandato-2026-12-23.md`, mensaje 3).

| K3 | Tema | Salida |
|---|---|---|
| 1 | Volver a lo sugerido | Confirmación E |
| 2 | Lo que nunca se bloquea | Ya decidido el tema; Pregunta 9 |
| 3 | Cómo se destraba | Pregunta 10 |
| 4 | El equipo compartido | Pregunta 8 |
| 5 | Las elecciones de la persona en el panel | Confirmación F |
| 6 | Cuánto retiene el panel | Pregunta 12 |
| 7 | La huella de la falla | Confirmación G |
| 8 | Eventos fuera de la lista «Sí» | Confirmación H |
| 9 | Qué puede el encargado | Ya decidido «todos»; Confirmación I |
| 10 | `instalacion.id` y el cruce | Pregunta 11 |
| 11 | Los eventos y el tope de datos | Ya decidido |
| 12 | Android 7 a 9 | K2 con aviso (K2-20) |

**Ya decidido.** El tema nunca se fija (README §3), así que `cerrada` no lo niega. Los eventos viajan dentro del reporte (voz E, 2.4), y la respuesta 2 ya le da al reporte un tope de KB por datos: lo que no entra espera, y «qué ve la organización» lo dice. «Todos» lo toca sólo el administrador (respuesta 4).

### Confirmaciones

- **E (K3 n.º 1).** Creo que ya lo contestaste con la confirmación A: en RelevamientoVial el administrador fija la red y en Trayecto sólo la sugiere. ¿Vale para esto: «volver a lo sugerido» encendido en RelevamientoVial y apagado en Trayecto? Difiere en que borra una elección de la persona en lugar de fijar.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `../Mandato-2026-12-23.md`, mensaje 3.
- **F (K3 n.º 5).** Creo que ya lo contestaste con la respuesta 5: el modelo, encendido en RelevamientoVial y apagado en Trayecto. ¿Vale para mostrar en el panel lo que eligió la persona? Difiere en que una elección, como la letra grande, dice algo de la persona y no del equipo.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `../Mandato-2026-12-23.md`, mensaje 3.
- **G (K3 n.º 7).** Creo que ya lo contestaste con «tipo y código, sin el mensaje ni la pila». ¿La huella cuenta como código? Difiere en que se calcula a partir de la pila, aunque no deja reconstruirla.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `../Mandato-2026-12-23.md`, mensaje 3.
- **H (K3 n.º 8).** Creo que ya lo contestaste con «las fallas van con tipo y código»: el cierre anterior lleva clase y código de Android. ¿Vale también para el cambio de motor web (paquete y versión del WebView)? Difiere en que no es una falla, y el cotejo con la lista «Sí» está pendiente.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `../Mandato-2026-12-23.md`, mensaje 3.
- **I (K3 n.º 9).** Creo que ya lo contestaste con la respuesta 4: el encargado actúa sólo sobre su etiqueta y queda auditado. ¿Vale para esto: cierra la configuración y vuelve a lo sugerido dentro de su etiqueta, y crear la excepción de un equipo es del administrador? Difiere de la mesa, que proponía las tres cosas sólo para el administrador en la primera versión.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `../Mandato-2026-12-23.md`, mensaje 3.

### Preguntas

Numeradas después de las de la primera parte. Las tres primeras traban la configuración en dos capas; las dos últimas, el reporte. Ninguna tenía respuesta por defecto.

8. **¿La capa «usuario» va por equipo o por cuenta? (K3 n.º 4)**
   - *Historia:* si dos personas usan la misma tableta por turnos, la letra grande que eligió una le queda a la otra, y el panel la atribuye al equipo.
   - *Propuesta de la mesa:* por equipo en la primera versión; por cuenta si los equipos se comparten (voz P, P1; Intune reporta por usuario [P1] `[SIN VERIFICAR]`).
   - *Da por sentado* un equipo por persona; *falta entender* si hay equipos compartidos.
   - **Respuesta del PO (2026-12-23):** **por cuenta**, no por equipo como proponía la mesa: «porque el equipo se lo asignen a otra persona, y esa persona no tenga el perfil que se necesite». Lo que elige la persona sigue a su cuenta y no queda en el equipo para quien venga después. El modo sin cuenta lo resuelve la implementación como K2 con aviso (`../ADR-0005-borrador.md` §3). Ver `../Mandato-2026-12-23.md`, mensaje 3.
9. **¿Qué nunca se bloquea, además del tema? (K3 n.º 2)** Toca las preguntas 5 y 6.
   - *Historia:* con la configuración cerrada y sin señal, la persona que necesita letra grande no puede agrandarla.
   - *Propuesta de la mesa:* el tamaño de letra (la app no impide el escalado del sistema [P3]), «qué ve la organización», la versión de la app, el diagnóstico y el cierre de sesión; lo hace cumplir el contenedor.
   - *Da por sentado* que la pantalla «qué ve la organización» y el diagnóstico siempre están a mano; *falta entender* si el idioma entra y si alguna organización necesita cerrar el cierre de sesión.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa, y suma el idioma: nunca se bloquean el tamaño de letra, «qué ve la organización», la versión de la app, el diagnóstico, el cierre de sesión ni el idioma; lo hace cumplir el contenedor. Ver `../Mandato-2026-12-23.md`, mensaje 3.
10. **¿Un equipo cerrado se destraba sólo desde el panel? (K3 n.º 3)**
    - *Historia:* sin señal, la persona no puede cambiar nada hasta el próximo contacto; «bajar esto ahora por datos» (respuesta 1) no sirve sin señal.
    - *Propuesta de la mesa:* sí, con un cambio del fijo que baja en la próxima consulta; sin contraseña en el QR, que va en claro (`../Informe.md` §3 [W13]).
    - *Da por sentado* que se puede esperar al contacto; *falta entender* si hay trabajo de campo que no puede esperar.
    - **Respuesta del PO (2026-12-23):** sí, como propone la mesa: se destraba sólo desde el panel, sin contraseña en el QR. Ver `../Mandato-2026-12-23.md`, mensaje 3.
11. **¿Se agrega `instalacion.id` al registro de notificaciones? (K3 n.º 10)** Toca las preguntas 5 y 6.
    - *Historia:* un equipo deja de sincronizar y el panel sólo ve silencio; cruzarlo con las notificaciones diría si el teléfono sigue vivo.
    - *Propuesta de la mesa:* sí, y se dice en «qué ve la organización», si el servicio es propio; si el dato pasa a un proveedor externo, no, y sin él el cruce no entra.
    - *Da por sentado* que es un dato vinculable nuevo; *falta entender* si el servicio de notificaciones es propio.
    - **Respuesta del PO (2026-12-23):** sí, como propone la mesa: con el servicio de notificaciones propio, y dicho en «qué ve la organización». Ver `../Mandato-2026-12-23.md`, mensaje 3.
12. **¿Cuánto retiene el panel? (K3 n.º 6)** Toca la pregunta 6.
    - *Historia:* la línea de tiempo de un teléfono que es del encuestador queda en el servidor.
    - *Propuesta de la mesa:* 90 días para los eventos y el último reporte mientras el equipo esté activo; el diagnóstico pedido, hasta cerrar el caso (voz E, 2.5; la cifra no viene de una medida).
    - *Da por sentado* que hace falta un plazo; *falta entender* cuál y si el abogado de la pregunta 6 lo revisa.
    - **Respuesta del PO (2026-12-23):** sí, como propone la mesa: 90 días para los eventos, a revisar con el uso real. Ver `../Mandato-2026-12-23.md`, mensaje 3.

## 5. Lo que queda afuera

- **Descartes del dictamen (§4):** Q1 (a) y (c); Q2 (a) y (c); Q3 (a); Q4 (b); Q5 (a); Q6 (a) y (c); Q7 (a).
- **Descartes del refutador (§5) que se sostienen:** escribir la capa «usuario» desde el servidor; el estado «Conflicto»; la contraseña en el QR; que el contenedor reduzca la pantalla de ajustes; acusar por la última `sec` con orden por prioridad; que viaje la descripción del sistema del cierre; un perfil por equipo como tipo propio. «El mensaje y la pila en el reporte» queda descartado sólo para el reporte automático: el diagnóstico pedido va en 2.7.
- **Para después:** `solo_lectura`; el vencimiento de las excepciones; «el contenido no la usa»; el cruce con las notificaciones hasta comprobar qué guarda el servicio; el acuse por rangos; el pedido de diagnóstico desde el panel; la pieza de iOS con MetricKit, que hoy no está en `Demo/src`.
- **Sin fuente, como `[SUPUESTO]` o `[SIN VERIFICAR]`:** los estados de Intune, las cifras de topes, rotación y retención, `contenidoNoListo`, el par en iOS de los 128 bytes y qué guarda el servicio de notificaciones.
