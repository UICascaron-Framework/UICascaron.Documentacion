# Refutador · expediente 0004

> Informe del refutador de la mesa del expediente 0004. No escribí ninguna de las voces. Busco dónde fallan en el campo sus recomendaciones y propongo el mínimo para la primera versión. Las palabras son las del README §1. Para citar las voces uso su numeración: C-n o «C af. n» para la voz C, Dn para la voz D y «S n» o «S 2.x» para la voz S. Lo que ya decidió el PO (README §3) no se reabre.

## Índice

1. [Tabla consolidada](#1-tabla-consolidada)
2. [Refutaciones: los casos de campo](#2-refutaciones-los-casos-de-campo)
3. [Preguntas para el jurado](#3-preguntas-para-el-jurado)
4. [Lo que vuelve al PO](#4-lo-que-vuelve-al-po)
5. [Lo que comprobé](#5-lo-que-comprobé)

## 1. Tabla consolidada

Si la fuente se sostiene: **sí** quiere decir que la abrí hoy o leí el código y dice lo que la voz cita; **no comprobada** quiere decir que no la abrí.

| # | Recomendación | Voz | Fuente | Clase | ¿Se sostiene? |
|---|---|---|---|---|---|
| 1 | Dos capas, fijo y sugerido; sin señal, la última configuración recibida | C §2, D §2, S 2.8 | Chrome (C af. 15-19), Intune (S 28) | K1 (ya decidido) | Sí: «a mandatory policy still overrides a recommended policy» (support.google.com/chrome/a/answer/9037717); «the device gets the policy or profile on its next sync» (Intune, página de la fila 5) |
| 2 | Esquema por ajuste: clave estable, tipo, valor por defecto, `fijable`, versión de alta y retiro | C-1, S 2.2 | `app_restrictions.xml`, AppConfig, catálogo | K2 | No comprobada. **Contradicción:** C dice que lo declara «la app»; S, que va embebido en el contenedor (ver Q5) |
| 3 | Valor del administrador con `modo`, `motivo` y `origen`; tabla `ajustes` aparte de `configuracion` | C-2, C-8 | `Tablas.cs:101-106` | K2 | No comprobada (el código lo citan igual C, D3 y S 2) |
| 4 | Entre las capas resuelve el contenedor: fijo > usuario > sugerido > por defecto | C-3 | Tramo 1, §3.1 | K2 | Coherente con S 2.1: S resuelve perfil contra perfil en el servidor y C, administrador contra usuario en el teléfono. No se contradicen |
| 5 | El servidor resuelve los perfiles y baja la configuración efectiva, con el origen de cada ajuste | S 2.1 | Intune: «Apple randomly applies the settings» (S 15) | K2 | Sí, en learn.microsoft.com/en-us/intune/intune-service/configuration/device-profile-troubleshoot |
| 6 | Dos etiquetas que chocan: el conflicto bloquea esos equipos hasta que el administrador ordene. La alternativa es una prioridad explícita siempre | S 2.1 / D 2.2 (lo deja a S) | Intune «Manually resolve these conflicts»; Google por orden de grupos (S 16) | K2 | Intune: sí. Google: no comprobada. Falla en el campo (§2, caso 3); ver Q1 |
| 7 | Fijo sobre sugerido «en el mismo nivel» | S 2.1 | Chrome (S 18) | K2 | **Mal trasladada.** En Chrome lo obligatorio le gana a lo recomendado aunque venga de una fuente de más prioridad. Con «en el mismo nivel», un sugerido de una etiqueta destraba un fijo de «todos» |
| 8 | Puente: `config.get`, `config.set` con el error `AjusteFijo`, y el evento `config.changed` | C-4 | Catálogo con versión (C af. 7) | K2 | No comprobada |
| 9 | Baja como un conjunto más (`referencias/configuracion`), en una foto completa; una clave que falta saca el valor del administrador | C-5 | `ClienteDelReceptor.cs:102-123` | K2 | El código sí. Dato que la voz no trae: al sacar un equipo de un grupo, en Android «Settings aren't removed from the device» (misma página de Intune). Las dos conductas existen; hay que elegir una a propósito (caso 3) |
| 10 | Lo que no se entiende: C rechaza sólo la clave inválida y aplica el resto; S rechaza todo y conserva la última válida | C-6 / S 2.4 | ODK `SettingsImporter.kt` (C af. 40) | K2 | **Contradicción.** Propuesta: el formato y la autenticidad se juzgan sobre el todo (S); el valor, clave por clave (C), y el rechazo se reporta |
| 11 | Acuse: versión aplicada y claves rechazadas, informadas en la sincronización siguiente | C-7, D 2.1 | `appliedPolicyVersion` (D8-D9), estados de la app (C af. 27) | K2 | No comprobada |
| 12 | El ajuste fijo se muestra con candado y motivo en todos los lugares donde aparece | C-9 | Chrome `policy_design.md` (C af. 17) | K2 | No comprobada; lo respalda README §1 («lo ve, bloqueado, con el motivo») |
| 13 | Nada secreto en la configuración; un alta por QR lleva un código de un solo uso | C-10, S 2.5 | ODK: contraseñas en claro (C af. 38) | K2 | No comprobada |
| 14 | Autenticidad: C deja abierta una firma; S, para la primera versión, pide TLS con token, versión estrictamente mayor, equipo destino igual al propio y esquema | C-11 / S 2.4 | TUF (S 26); `Actualizador.cs:436-438` | K2 | El código sí (anti-rollback por SemVer). Leve diferencia: gana S para la primera versión. El «estrictamente mayor» falla al restaurar el servidor (caso 9, Q4) |
| 15 | Un sugerido nuevo no pisa la elección del usuario | C-12 | Chrome (C af. 16) | C la marca K3; **propongo K2**: se deduce de README §1 («sirve de valor inicial») | No comprobada |
| 16 | Ajustes de la primera versión: sincronización automática, envío con la app cerrada, umbrales, tema inicial | C-13 | Tramo 1 | K3 | Va al PO (K3-7) |
| 17 | El reporte viaja con cada sincronización y, con el envío con la app cerrada encendido, una vez por día | D 2.1 | Latido de CommCare (D19) | K2 | No comprobada. En Trayecto el envío viene apagado: el panel queda ciego (caso 5) |
| 18 | Campos del reporte | D 2.1 / S 2.6 | Intune «nunca/siempre» (D11, S 39) | K3 | No comprobada. **Contradicciones:** D apaga el modelo en Trayecto y S lo reporta en las dos apps; D sube el `Mensaje` de la falla (500 caracteres) y S sólo códigos «sin contenido de respuestas» (K3-2) |
| 19 | Vista de equipos, filtros, etiquetas de una lista cerrada | D 2.2 | CommCare (D19) | K2 | No comprobada |
| 20 | Lote: conteo antes de confirmar, «aplicado en N de M» y tope a medir | D 2.2 | Intune, 100 por lote (D12) | K2 | No comprobada. No alcanza para el perfil equivocado (caso 4, Q6) |
| 21 | Salida: hasta que el usuario acepta en el teléfono, el equipo «sigue en la oficina» | D 2.3 | D13 (pedido contra cumplido) | K2 y K3 | Falla sin señal (caso 7, Q8, K3-4) |
| 22 | La devolución con pendientes no se cierra | D 2.3 | CommCare cuenta (D19) | K3 | K3-5 |
| 23 | Reinstalar = equipo nuevo; el panel ofrece «es el mismo equipo que…» | D 2.3 | `IdentidadDelDispositivo.cs:14-25` | K2 | Sí: el id vive sólo en la base local |
| 24 | Aviso local del plan nuevo, sin push; «listo sin señal» calculado por el teléfono | D 2.4 | ODK (D21), Workforce (D23) | K2 | No comprobada. No dice qué pasa con el plan viejo mientras baja el nuevo (caso 8) |
| 25 | Roles: administrador, encargado y lector; las asignaciones se suman | S 2.2 | Intune RBAC (S 19-20) | K2; los roles, K3 | No comprobada (K3-6) |
| 26 | Auditoría de sólo agregar, que nadie apaga | S 2.3 | Intune (S 23); Ley 25.326 art. 9 (S 38) | K2 | No comprobada |
| 27 | Credencial del teléfono: nace en el Keystore, sólo sube, se revoca y la revocación no borra lo pendiente | S 2.5 | Keystore (S 31), ODK (S 30) | K2 | Lo que S 4 dice del receptor, sí: sin opciones, «el receptor acepta sin token». Eso le saca efecto a la revocación (caso 6, Q7) |
| 28 | Equipo perdido: revoca la credencial y la sesión, sin borrar ni ubicar | S 2.5 | Intune borrado (S 32) | K2; el borrado, K3 | Lo de Intune, no comprobado (K3-3) |
| 29 | Pantalla «qué ve la organización» y lectura del art. 5 | S 2.6 | Ley 25.326 (S 34-37) | K3 | No comprobada; S pide que la confirme un abogado |

## 2. Refutaciones: los casos de campo

1. **El ajuste fijo que el usuario necesita cambiar en el lugar, sin señal.** El administrador fijó «sincronizar sólo con wifi». El agente está en un hotel sin wifi, con datos móviles, y le falta un mapa de 800 MB. Con C-9 y C-4 («`AjusteFijo`») no tiene salida, y la oficina no puede destrabarlo porque el cambio llega recién con la próxima sincronización, que el mismo ajuste impide. ODK resuelve esto con una clave de administrador que destraba en el teléfono (C af. 36), pero la guarda como texto (C af. 40), y C-10 la prohíbe con razón. Falla el par C-9 + C-4: tratan igual cambiar el ajuste y hacer una acción puntual («bajar esto ahora por datos»). Es una pregunta de producto (K3-1).
2. **Semanas sin señal con una configuración vieja, y la nueva llega a mitad de una encuesta.** C-5 aplica «toda junta» al recibir, y ninguna voz dice *cuándo*. Si el ajuste nuevo cambia algo de la captura, por ejemplo un umbral o el envío, la encuesta abierta queda con la mitad de cada regla. Android lee al arrancar o al volver al frente (C af. 24) y Firebase ofrece «Load new values for next startup» (C af. 45): el momento se elige. Y una respuesta no dice con qué configuración se tomó. Ver Q3. Las semanas en sí no rompen nada: S 2.8 no vence la configuración, con razón.
3. **Dos etiquetas que chocan, y el equipo sin etiqueta.**
   - El bloqueo por conflicto de S 2.1 congela en silencio. Pasa un viernes: el encargado le pone «prueba» a diez equipos de «cuadrilla norte». Los diez quedan «en conflicto» y con su configuración anterior. Si ese mismo perfil apagaba el envío por datos, para esos diez el cambio no llega hasta que alguien ordene las etiquetas.
   - S tampoco dice si se bloquea todo el perfil o sólo la clave en conflicto.
   - Con «fijo sobre sugerido en el mismo nivel» (fila 7), una etiqueta destraba lo que «todos» fijó.
   - El equipo sin etiqueta recibe sólo «todos». El recién dado de alta que sale antes de que lo etiqueten lleva «todos», que puede no ser lo suyo. Al que le sacan una etiqueta por error se le caen los ajustes fijos en el próximo contacto (C-5), sin aviso.
   - Ver Q1 y Q6.
4. **El administrador aplica un perfil equivocado a todos.** D 2.2 cuenta los equipos antes de confirmar y S 2.3 lo audita. Ninguna de las dos cosas evita el daño. Lo peor es un perfil que corta el canal por el que llega la corrección: «sincronización automática: apagada» o «sólo wifi». Los equipos que lo reciben ya no traen el arreglo solos, y los que están en el campo lo arrastran por semanas. La versión nueva que lo corrige le gana al antirretroceso (S 2.4), pero no llega. Ver Q2 y Q6.
5. **El teléfono del encuestador (Trayecto) frente al de la organización (RelevamientoVial).**
   - El PO decidió que el envío con la app cerrada lo configura el administrador, con qué red (README §3). Si lo puede *fijar* con datos móviles, la organización gasta el abono del encuestador sin que él lo pueda evitar. Es una K3 que el PO no respondió: la de qué es fijable por app (K3-7).
   - El reporte diario de D 2.1 depende del envío con la app cerrada, que en Trayecto viene apagado: el panel ve al equipo sólo cuando la persona abre la app.
   - Cuando el encuestador deja la organización, en su teléfono quedan respuestas de terceros (los encuestados). S 2.5 no borra nada y la revocación sólo corta la subida. Intune, para el teléfono personal, tiene «Retire»: saca sólo los datos de la empresa (D12). Ver K3-3.
   - La salida del equipo no aplica a Trayecto: es una pieza que ahí va apagada.
6. **El equipo perdido o robado, con pendientes y con la credencial.**
   - La revocación de S 2.5 sólo sirve si el receptor *exige* la credencial. Hoy, sin opciones, «el receptor acepta sin token» (`Demo/tools/UICascaron.Receptor/AutenticacionDelReceptor.cs:15`), y el modo por defecto del contenedor es `FcIngreso=Ninguno` (`Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs:24`). En modo sin cuenta, quien tenga el teléfono sube igual por el camino sin token. Ver Q7.
   - Lo pendiente «retenido hasta que la persona ingrese» no le sirve al teléfono robado, porque nunca vuelve. Lo útil es que el panel sepa cuántos pendientes había y desde cuándo, en el último contacto, como propone D 2.1.
   - Lo que sube entre la pérdida y la revocación no se distingue de lo legítimo. Propuesta: el receptor marca esas filas para revisión.
7. **La salida sin terminal de retiro: el visto bueno no llega porque el agente ya está sin señal.** Con D 2.3, si el administrador habilita la salida cuando el agente ya se fue, o si el teléfono no hizo contacto antes de salir, el panel dice «en la oficina» durante días con el equipo en otra provincia. Y si el plan nuevo se asigna «al que lo tiene a cargo», no se asigna. Además, en modo sin cuenta no hay un «U» autenticado que acepte. El dato verdadero es el que escribe el administrador. La aceptación en el teléfono se guarda sin señal, con la hora local, y sube después; nunca traba el trabajo ni el plan. Ver Q8 y K3-4.
8. **El plan con mapas pesados que no terminó de bajar.** D 2.4 calcula «listo sin señal», y está bien, pero falla en tres lugares.
   - Si el plan v8 llega mientras se usa el v7, nadie dice que el v7 se conserva hasta que el v8 esté completo. Si se borra antes, el agente se queda sin uno ni otro. El control de espacio tiene que contar las dos copias.
   - «Listo» es todo o nada. Con un proyecto listo y otro sin mapa, se tiene que poder trabajar en el que está listo.
   - Si el agente sale con «no listo», la oficina tiene que verlo como alerta. Hoy es sólo una columna.
   Ver Q3.
9. **La configuración falsa o de otro servidor.**
   - S 2.4, en la primera versión, se apoya en TLS y en la versión estrictamente mayor. Ese número falla en dos casos legítimos. (a) Si se restaura una copia de respaldo del servidor, el contador vuelve atrás y todos los teléfonos rechazan la configuración nueva hasta que el número vuelva a superar el viejo. (b) Un equipo que pasó por el servidor de prueba trae un número más alto que el de producción. Las dos fallas son silenciosas.
   - La foto completa de C-5 tiene otra: una respuesta vacía pero válida, por un error del servidor o de un portal cautivo que devuelva JSON, borra todos los ajustes fijos de todos los equipos. Una configuración vacía tiene que ser explícita.
   - A favor: la dirección del receptor y del canal se fija al compilar (`ConfiguracionDelCascaron.cs:16-18`). Ningún ajuste del esquema puede tocarlas (S 2.4, «no abre capacidades»).
   - Ver Q4.
10. **El contenido nuevo espera un ajuste que el contenedor viejo no conoce.** Si el esquema vive sólo en el contenedor (S 2.2), un ajuste que pide el contenido nuevo exige pasar por la tienda, y eso anula la actualización sin tienda. C-6 ignora la clave desconocida y lo informa, pero el panel recién se entera *después* de aplicar, y en los contenedores viejos el ajuste queda libre aunque el administrador lo haya fijado. Hoy hay una sola guarda: el índice rechaza otro mayor del puente (`Demo/src/UICascaron.Core/Update/VerificacionDelIndice.cs:22`). No cubre una capacidad nueva de versión menor. Ver Q5.

## 3. Preguntas para el jurado

Cada característica es una pieza que se enciende o se apaga (README §3).

| Q | Pregunta | Opciones | Propuesta | Clase | Mínimo para la primera versión |
|---|---|---|---|---|---|
| Q1 | ¿Cómo se resuelven dos etiquetas que chocan? | (a) El conflicto bloquea hasta que el administrador ordene (S 2.1). (b) Prioridad explícita siempre: las etiquetas tienen un orden y «todos» va al fondo, como los grupos de Google (S 16). (c) Gana el más restrictivo | **(b)**. Además, un fijo de cualquier nivel le gana a un sugerido de cualquier nivel, como en Chrome (fila 7) | K2 | Una lista ordenada de etiquetas en el panel. El panel muestra, por equipo y por ajuste, de dónde viene el valor. No existe el estado «en conflicto» |
| Q2 | ¿La configuración puede cortar el canal por el que llega? | (a) La bajada sigue a la red permitida (C-5). (b) La consulta de configuración y el reporte, que pesan pocos KB, viajan en cualquier contacto y por cualquier red, aunque la sincronización esté apagada o «sólo wifi» | **(b)** | K2 | Una regla del esquema: ningún ajuste apaga la bajada de configuración. Lo demás sigue a la red permitida |
| Q3 | ¿Cuándo se aplica lo nuevo (configuración y plan)? | (a) Al recibirlo (C-5). (b) En un punto seguro: nunca con una encuesta abierta, sino al cerrarla o al volver al frente; el plan viejo se conserva hasta que el nuevo esté completo | **(b)** | K2 | Cada respuesta guarda la versión de configuración con la que se tomó. El plan se cambia entero, en un solo paso, cuando el nuevo terminó de bajar |
| Q4 | ¿Con qué se ordena la versión de la configuración? | (a) Un entero estrictamente mayor (S 2.4). (b) El par (identidad del servidor, número): otra identidad reinicia el orden, y el rechazo por «versión no mayor» se reporta y se ve en el panel | **(b)** | K2 | El par, la configuración vacía explícita (caso 9) y la columna «rechazó la configuración» en el panel |
| Q5 | ¿Dónde vive el esquema de los ajustes? | (a) En el contenedor (S 2.2). (b) Lo declara la app (C-1, sin precisar dónde). (c) Dos familias: los ajustes del contenedor (sincronización y envío, que usa el trabajo de fondo) y los del contenido, que vienen en el paquete firmado del contenido | **(c)**, por etapas | K2 | Sólo (a), con la lista de K3-7, que es toda del contenedor. Antes de aplicar, el panel avisa «N equipos con un contenedor menor que X no conocen esta clave». (c) queda como pieza posterior |
| Q6 | ¿Qué protege de un perfil equivocado aplicado a todos? | (a) El conteo y la confirmación (D 2.2). (b) Lo anterior, más la diferencia de la configuración efectiva («cambian estos ajustes en N equipos»), una segunda confirmación para «todos» y «volver a la anterior» en un clic (una versión nueva con el contenido viejo). (c) Lo anterior, más pasar antes por la etiqueta «prueba» | **(b)**. (c) como pieza que se enciende | K2 | (b) y la regla de Q2 |
| Q7 | ¿La revocación de la credencial tiene efecto en el modo sin cuenta? | (a) La credencial vale sólo con cuenta, como dijo el PO, y el modo sin cuenta sigue aceptando sin token. (b) Si la pieza «credencial» está encendida, el receptor la exige para subir a la bandeja en todos los modos | **(b)** | K2 (no reabre §3: el PO decidió que va con cuenta, no que el modo sin cuenta quede abierto) | (b), y que el receptor marque lo que se recibió entre «equipo perdido» y la revocación |
| Q8 | ¿Cuál es el dato verdadero de la salida del equipo? | (a) La aceptación en el teléfono; hasta entonces el equipo «sigue en la oficina» (D 2.3). (b) El registro del administrador; la aceptación del teléfono es una confirmación que se guarda sin señal y sube después | **(b)** | K2 la mecánica; K3 si el visto bueno es obligatorio (K3-4) | (b). La salida nunca traba el trabajo ni el plan. La pieza va apagada en Trayecto |

## 4. Lo que vuelve al PO

Las K3, sin respuesta por defecto. Saqué de la lista lo que ya decidió (README §3): las dos capas, el tema y el envío con la app cerrada. La C-12 baja a K2 (fila 15).

- **K3-1. ¿El ajuste fijo bloquea también una acción puntual?**
  - *Historia:* el agente está sin wifi en un hotel, con datos móviles, el ajuste «sólo wifi» fijado y un mapa sin bajar.
  - *Pregunta:* ¿puede pedir «bajar esto ahora por datos» una sola vez, o el ajuste fijo lo impide?
  - *Propuesta:* el administrador elige, por ajuste, si permite la acción puntual. Se registra y se reporta.
- **K3-2. ¿Qué datos del equipo se reportan, por app?**
  - *Historia:* el teléfono de Trayecto es del encuestador, y el mensaje de una falla puede arrastrar lo que respondió un encuestado.
  - *Propuesta:* la lista «Sí» de S 2.6, con el modelo encendido en RelevamientoVial y apagado en Trayecto (D 2.1). Las fallas suben con su tipo y su código, sin el `Mensaje` ni la pila, salvo que el administrador pida el diagnóstico y la persona lo vea.
- **K3-3. ¿Se borra lo que ya recibió el servidor cuando se revoca la credencial?**
  - *Historia:* un encuestador deja la organización, o le roban el teléfono, y en ese teléfono quedan respuestas de terceros.
  - *Pregunta:* en el próximo contacto con la credencial revocada, ¿se borra lo que el receptor ya confirmó?
  - *Propuesta:* sí. Es un retiro selectivo, como «Retire» de Intune (D12). Lo pendiente no se borra.
- **K3-4. ¿El visto bueno de la salida lo da el usuario en el teléfono, o alcanza con el panel?**
  - *Historia:* el administrador habilita la salida cuando el agente ya está sin señal.
  - *Propuesta:* alcanza con el panel. La aceptación en el teléfono es optativa y puede llegar tarde.
- **K3-5. ¿Se puede dar por devuelto un equipo con pendientes?**
  - *Historia:* el agente devuelve el teléfono con dos encuestas sin subir.
  - *Propuesta:* no. Queda «devuelto con pendientes» y con una alerta, hasta que suban o el administrador los dé por perdidos con un motivo (D 2.3).
- **K3-6. ¿Quién puede revocar la credencial?**
  - *Historia:* un equipo se pierde un domingo.
  - *Pregunta:* ¿lo puede revocar el encargado de su etiqueta, o sólo el administrador?
  - *Propuesta:* también el encargado. Queda en la auditoría (S 2.7).
- **K3-7. ¿Qué ajustes hay en la primera versión y cuáles son fijables, por app?**
  - *Historia:* el encuestador de Trayecto tiene un abono prepago de pocos GB.
  - *Propuesta:* la lista de C-13. En Trayecto, la red del envío con la app cerrada sólo se puede sugerir. En RelevamientoVial se puede fijar.

## 5. Lo que comprobé

- **Web**, abiertas hoy:
  - support.google.com/chrome/a/answer/9037717: lo obligatorio gana a lo recomendado, y el orden de las fuentes.
  - learn.microsoft.com/en-us/intune/intune-service/configuration/device-profile-troubleshoot: los conflictos; «the device gets the policy or profile on its next sync»; y, en Android, que «Settings aren't removed from the device» al sacar el perfil.
- **Código**, en la rama principal del framework:
  - `Demo/tools/UICascaron.Receptor/AutenticacionDelReceptor.cs:15-24`
  - `Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs:16-24`
  - `Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:102-123`
  - `Demo/src/UICascaron.Core/Update/Actualizador.cs:436-438`
  - `Demo/src/UICascaron.Core/Update/VerificacionDelIndice.cs:18-24`
  - `Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs:5-25`
- **Lo demás**, no comprobado.
- **Ninguna prueba corrida.** Q1, Q3 y Q4 se prueban como funciones puras, igual que `VerificacionDelIndice`, en otra fase.
