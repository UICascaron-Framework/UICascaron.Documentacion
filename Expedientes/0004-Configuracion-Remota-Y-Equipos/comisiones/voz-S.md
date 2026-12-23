# Voz S · Administración y seguridad · expediente 0004

> Informe de la especialista en administración y seguridad de la mesa del expediente 0004 (configuración remota con bloqueo y gestión de equipos). Cubre la precedencia entre perfiles que chocan, los roles de administrador, la auditoría, la autenticidad de la configuración que baja, la credencial del teléfono y los datos del equipo que se pueden reportar sin invadir a la persona. Se escribió sin ver los informes de las otras voces. Las palabras (ajuste fijo, sugerido, etiqueta, perfil, credencial del teléfono, K1, K2, K3) son las del README §1.

## Índice

1. [Qué encontré](#1-qué-encontré)
   - 1.1 Lo que hay hoy en el framework · 1.2 Precedencia · 1.3 Roles · 1.4 Auditoría · 1.5 Autenticidad · 1.6 Credencial del teléfono y equipo perdido · 1.7 Datos del equipo y Ley 25.326
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
   - 2.1 a 2.6 por tema · 2.7 Reglas mínimas para la primera versión · 2.8 Observaciones sobre lo que ya decidió el PO
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)

Las citas de código van con la ruta relativa al repositorio `UICascaron`. Las de la web, con la URL que se abrió y la frase literal en inglés o en castellano, como está en la página.

## 1. Qué encontré

### 1.1 Lo que hay hoy en el framework

1. **La configuración del contenedor se fija al compilar y no baja del servidor.** «La configuración del cascarón, fijada al compilar (propiedades -p:FcCanal, …)». Fuente: `Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs:6-11`.
2. **La tabla local de configuración es clave-valor, sin origen ni marca de fijo.** `FilaDeConfiguracion` tiene sólo `Clave` y `Valor`. Fuente: `Demo/src/UICascaron.Shell/Data/Tablas.cs:101-106`.
3. **El equipo se identifica con un valor aleatorio que no es secreto.** En modo `Dispositivo`, el dueño de las filas es `"dispositivo-" + Guid` creado en el primer arranque y guardado en la tabla de configuración. Identifica, no autentica. Fuente: `Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs:5-11` y `:23`.
4. **Sin cuenta, el receptor acepta sin token.** «Opciones (sin ninguna, el receptor acepta sin token …)»; el token se exige sólo con `--ingreso-api` u `--oidc-emisor`, y «el operador lee el almacén en disco». Fuente: `Demo/tools/UICascaron.Receptor/AutenticacionDelReceptor.cs:15-24`. Hoy no existe la credencial del teléfono.
5. **No hay panel, roles de administrador ni auditoría.** Una búsqueda de `admin`, `rol`, `roles`, `auditor` y `panel` en el código del receptor (`Demo/tools/UICascaron.Receptor/`) sólo encuentra encabezados HTTP (`IngresoApi/IngresoApiDelReceptor.cs:43`, `CanalEstatico.cs:37`).
6. **Con cuenta, un trabajo sin pantalla no puede enviar**: el token de renovación vive en memoria o sellado con la huella. Fuente: `../0003-Sincronizacion-Resiliente/Propuesta.md` §3.1, que cita `SesionDelUsuario.cs:17-20` y ADR-0002.
7. **El índice del contenido está firmado y se verifica antes de leerlo.** ECDSA P-256 con SHA-256 sobre los bytes, con `keyId`; `expires` = emisión + 30 días; lista firmada de retiradas (`01-Actualizacion-Sin-Tienda.md:104-113`). El orden es firma y clave, `keyId`, formato, vencimiento, canal y mayor del puente (`Demo/src/UICascaron.Core/Update/VerificacionDelIndice.cs:18-22`); «nada de lo que dice un índice sin firma válida se usa» (`:50`); un índice vencido se rechaza (`:67-68`).
8. **Hay defensa contra el retroceso de versión.** «Anti-rollback: estrictamente mayor que la instalada» (`Demo/src/UICascaron.Core/Update/Actualizador.cs:436-438`); lo mismo para las definiciones (`Demo/src/UICascaron.Core/Update/PoliticaDeDefiniciones.cs:50`).
9. **Una clave marcada como revocada se rechaza, pero no hay cómo publicar la revocación.** `FirmaEs256.cs:41-42` devuelve `ClaveRevocada`; y «La de reserva fuera de línea y publicar una revocación son diseño, no están implantados» (`Demo/src/UICascaron.Shell/Actualizacion/ConjuntoDeClaves.cs:6-10`).
10. **Al cerrar la sesión, el teléfono revoca el token de renovación en el emisor (RFC 7009)** si el emisor publica el punto de revocación. No hay revocación iniciada desde el servidor por un administrador. Fuente: `Demo/src/UICascaron.Shell/Auth/ClienteDelEmisor.cs:45-59`.
11. **Cerrar o vencer la sesión nunca borra lo pendiente.** Fuente: `07-Red-Y-Autenticacion.md:43`. La puerta sin cuenta «protege el teléfono perdido o prestado, no dice quién cargó» (`Decisiones/ADR-0002-Autenticacion-Por-Piezas.md:143`).
12. **El receptor ya separa por dueño e ignora el doble envío.** Compara el dueño de una fila existente con el del pedido (`Demo/tools/UICascaron.Receptor/RecepcionDeRespuestas.cs:65`); el cliente manda `Idempotency-Key` (`Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:53`).

### 1.2 Precedencia cuando dos perfiles chocan

13. **Intune, perfiles de configuración: el conflicto se muestra y se resuelve a mano.** «If a configuration policy setting conflicts with a setting in another configuration policy, this conflict is shown in Intune. Manually resolve these conflicts.» Entre políticas de cumplimiento, «the most restrictive compliance policy setting applies»; y el cumplimiento gana sobre la configuración. Fuente: https://learn.microsoft.com/en-us/intune/intune-service/configuration/device-profile-troubleshoot (sección «Conflicts»).
14. **Intune, protección de apps: gana el más restrictivo, y el primero aplicado se queda.** «Any conflicting settings are set to the most restrictive values», salvo los campos numéricos; y «the first policy takes precedence, and stays applied. The second policy shows a conflict». Misma fuente.
15. **Intune, perfiles personalizados de Apple: el sistema elige al azar.** «If a custom policy and its settings conflict, then Apple randomly applies the settings.» Misma fuente. Es el caso que hay que evitar.
16. **Consola de Google: el grupo gana a la unidad organizativa, gana un solo grupo y no se suman.** «A user's group settings always override their organizational unit's settings.» «Settings aren't added across a user's groups.» «A user then gets the setting of the highest priority group they belong to.» El orden se fija «by dragging the group up or down». Excepción: la verificación en dos pasos de una unidad hija gana a un grupo. Para ver el origen: «click the configuration group or organization unit that determined the user's settings». Fuente: https://knowledge.workspace.google.com/admin/users/advanced/customize-service-settings-using-configuration-groups
17. **Chrome, por grupos: el grupo gana y el orden puede ser distinto por ajuste.** «Groups always take precedence over organizational units.» «You can set a different group order for each setting.» «the group with the highest priority determines which policies apply.» Fuente: https://support.google.com/chrome/a/answer/13264197
18. **Chrome, por origen: una jerarquía fija, y lo obligatorio gana a lo recomendado.** Orden por defecto: plataforma, nube de máquina, usuario del sistema, nube de usuario; «the policy at top of the hierarchy is applied, and all other policies are ignored»; «a mandatory policy still overrides a recommended policy». Las listas se pueden fusionar sólo si el administrador lo pide (`PolicyListMultipleSourceMergeList`). Fuente: https://support.google.com/chrome/a/answer/9037717

**En común (13-18):** nadie suma valores de un ajuste escalar; gana uno, por una regla que el administrador conoce: prioridad explícita (Google, Chrome por grupos), jerarquía fija por origen (Chrome), «el más restrictivo» (Intune, sólo donde los valores se ordenan por restricción) o conflicto visible que bloquea hasta resolver (Intune configuración). La única salida mala documentada es la del azar (15).

### 1.3 Roles de administrador y su alcance

19. **Intune: rol = permisos por categoría y acción; asignación = miembros, alcance por grupos y etiquetas de alcance.** «Permissions are composed of one or more management categories like *Device configuration* or *Audit data*, and sets of actions that can be taken like *Read*, *Write*, *Update*, and *Delete*.» «Scope (Groups) … define the groups of users and devices that an admin with this role assignment can manage.» Las etiquetas de alcance limitan qué objetos ve cada asignación. Fuente: https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/role-based-access-control
20. **Intune: los permisos de varias asignaciones se suman, y eso puede dar más acceso que el buscado.** «Permissions are incremental …»; «this behavior can result in broader access than intended». Recomienda el mínimo privilegio y no usar el rol global para el día a día. Misma fuente.
21. **Intune: doble aprobación para los cambios de roles y para el borrado remoto.** «a second administrator must approve changes to roles» (misma fuente); el borrado «might be governed by an Intune access policy that requires Multiple Administrative Approval» (https://learn.microsoft.com/en-us/intune/intune-service/remote-actions/devices-wipe).
22. **ODK Central: cuatro roles web y un usuario de app sin acceso web.** Administrator («all actions on all resources across the system»), Project Manager («any action on their assigned Project»), Project Viewer («cannot edit anything»), Data Collector; y «App Users never gain any access to the management website». Fuente: https://docs.getodk.org/central-users/

### 1.4 Auditoría de cambios

23. **Intune registra todo cambio y no se puede apagar.** «the create, update (edit), delete, assign, and remote actions all create audit events.» «Auditing is enabled for all customers. It can't be disabled.» Lo leen sólo quienes tienen el permiso «Audit data - Read». Cada entrada trae «Initiated by (actor)» y «Target(s)» con «the properties that were changed». Por Graph, dos años de eventos. Fuente: https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/monitor-audit-logs
24. **La auditoría es, además, un permiso aparte**: en la tabla de roles de Entra hay una columna «Intune audit data» distinta de «All Intune data» (fuente de 19).
25. **Qué ve la persona del teléfono de esa auditoría**: no encontré una fuente que lo diga. `[SIN VERIFICAR]`

### 1.5 Autenticidad de lo que baja

26. **Las amenazas de un canal de actualización, según The Update Framework (TUF):** retroceso («cannot trick clients into installing software that is older …»), congelamiento («cannot respond to client requests with the same, outdated metadata without the client being aware»), instalación arbitraria y avance forzado de versión. Reglas: «Clients MUST NOT replace a metadata file with a version number less than the one currently trusted» y «Clients MUST NOT trust an expired file». Fuente: https://theupdateframework.github.io/specification/latest/ (§1.5.2 y §4.3).
27. **El índice firmado del framework ya cubre retroceso (8), instalación arbitraria (7) y congelamiento (vencimiento, 7).** Comparación propia de 7, 8 y 26.
28. **Intune: el equipo desconectado recibe la política en la próxima sincronización.** «In this case, the device gets the policy or profile on its next sync with Intune.» Fuente de 13. No dice que la configuración vigente venza.
29. **Cómo autentican el canal las configuraciones gestionadas de Android e iOS** (si van firmadas o sólo por el canal de la tienda o del sistema de gestión): no lo abrí; es del frente C. `[SIN VERIFICAR]`

### 1.6 Credencial del teléfono y equipo perdido

30. **ODK Central tiene la misma pieza que pide el PO: el usuario de app.** El código QR «includes a secret identifier just for that App User and should be kept private»; un usuario nuevo «does not have access to any Forms»; puede llenar y subir a los formularios asignados. Se revoca si «their QR Code has been stolen or if they have left the organization»; después «will still be visible as the submitter of any submissions they uploaded» y «any mobile devices already configured with their code will no longer have access to the project». La página no dice qué pasa con lo no enviado. Fuente: https://docs.getodk.org/central-users/
31. **Una clave del Keystore de Android no se puede sacar del teléfono, pero quien tenga el teléfono la puede usar.** «the key material remaining non-exportable»; «the attacker might be able to use any app's Android Keystore keys on the Android device, but it can't extract them from the device». StrongBox admite «ECDSA, ECDH P-256». Fuente: https://developer.android.com/privacy-and-security/keystore
32. **Intune: el borrado remoto es para el equipo perdido o robado, pide un rol y tiene tope.** «securely erased if lost or stolen»; exige «Help Desk Operator» o el permiso «Remote tasks/Wipe»; «up to 500 Wipe actions per day». Fuente de 21.
33. **Intune: la ubicación sólo se ve en un equipo de la organización perdido.** «Your organization can view a lost corporate-owned device's location. They can't view a personal device's location.» Fuente: https://learn.microsoft.com/en-us/intune/user-help/enrollment/data-visibility

### 1.7 Datos del equipo y Ley 25.326

34. **El identificador del equipo, si se puede asociar a quien lo usa, es dato personal.** Art. 2: «Información de cualquier tipo referida a personas físicas o de existencia ideal determinadas o determinables.» Fuente oficial: http://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm
35. **Sólo lo necesario y para esa finalidad.** Art. 4 inc. 1: «ciertos, adecuados, pertinentes y no excesivos en relación al ámbito y finalidad para los que se hubieren obtenido»; inc. 3: no «para finalidades distintas o incompatibles». Misma fuente.
36. **Consentimiento, con una excepción contractual.** Art. 5 inc. 1: consentimiento «libre, expreso e informado»; inc. 2 d): no hace falta cuando los datos «Deriven de una relación contractual, científica o profesional del titular de los datos, y resulten necesarios para su desarrollo o cumplimiento». Misma fuente.
37. **Aviso previo, expreso y claro**: finalidad y destinatarios, existencia del banco y su responsable, si responder es obligatorio, consecuencias, y derechos de acceso, rectificación y supresión (art. 6, a-e). Misma fuente.
38. **Seguridad que permita «detectar desviaciones, intencionales o no»** (art. 9 inc. 1). Misma fuente. Es una base para la auditoría de 2.3.
39. **El mínimo de la industria: Intune separa «nunca», «siempre» y «quizás».** Nunca: «Calling and web browsing history», «Email and text messages», «Contacts», «Calendar», «Passwords», «Pictures», «Content of user-created documents». Siempre: dueño, nombre, número de serie, modelo, fabricante, sistema y versión, IMEI. En equipos personales, sólo el inventario de apps gestionadas y los últimos cuatro dígitos del teléfono. Fuente de 33. La página misma es el aviso a la persona.
40. **Reglamentación de la autoridad de aplicación, proyecto de reforma de la ley y normas laborales sobre control del empleado**: no las abrí. `[SIN VERIFICAR]`

## 2. Qué conviene tomar para UICascaron

### 2.1 Precedencia

- **El servidor resuelve y el teléfono recibe la configuración efectiva**, ya resuelta, con el origen de cada ajuste (perfil «todos» o etiqueta). El teléfono nunca resuelve un conflicto. Evita el caso 15 y deja una sola regla, comprobable con una prueba de función pura como `VerificacionDelIndice`. **K2.**
- **Orden fijo**: el perfil «todos» es la base; los perfiles por etiqueta van encima; fijo gana a sugerido en el mismo nivel (como obligatorio sobre recomendado, 18); nunca se suman valores de un ajuste escalar (16). **K2.**
- **Dos etiquetas que fijan el mismo ajuste con valores distintos**: el panel lo muestra al asignar y no lo aplica a esos equipos hasta que el administrador ordene las etiquetas (prioridad explícita, 16-17) o quite un valor (13). Esos equipos siguen con su configuración anterior y el panel los marca «en conflicto». No se usa «el más restrictivo» porque la mayoría de los ajustes no se ordenan por restricción (14 lo limita a la protección de apps). **K2**; el refutador puede preferir prioridad explícita siempre.
- **El panel muestra, por equipo y por ajuste, de dónde viene el valor**, como la consola de Google (16). **K2.**

### 2.2 Roles y alcance

- **Modelo**: un rol es un conjunto de permisos (recurso × acción: ver, cambiar, asignar); una asignación da un rol a una cuenta del panel sobre un alcance de etiquetas o sobre todos (19). Las asignaciones se suman (20); por eso el panel muestra, por cuenta, sus permisos efectivos. **K2.**
- **Roles de la primera versión**, propuesta: *Administrador* (todo, incluidos roles, credenciales y la auditoría); *Encargado de equipos* (etiquetar, aplicar perfiles existentes, habilitar la salida y la devolución, revocar la credencial, dentro de sus etiquetas); *Lector* (ve equipos y configuración, no cambia). Sin rol de auditor aparte hasta que haga falta. Qué roles hay y quién puede revocar es **K3**: pregunta concreta en 2.7.
- **Qué ajustes se pueden fijar lo dice el esquema embebido en el contenedor**, no el panel: cada ajuste declara `fijable: sí | no`. Así el tema, que el PO declaró no fijable (README §3), no se puede fijar por ningún rol. **K2** (la lista de ajustes fijables es **K3**, README §8).

### 2.3 Auditoría

- **Registro en el servidor, sólo agregar, que ningún rol apaga** (23): quién (cuenta del panel), qué (perfil, ajuste, etiqueta, asignación, credencial, salida o devolución del equipo, rol), valor anterior y nuevo, a qué equipos o etiquetas, y hora del servidor. Ver la auditoría es un permiso aparte (24). Base legal: art. 9 inc. 1 (38). **K2.**
- **Lo que ve la persona**: en el teléfono, cada ajuste fijo dice «lo fijó la organización» y desde qué fecha de configuración, sin el nombre de quien lo cambió. No hay fuente de industria para esto (25): propuesta de la voz. **K2.**

### 2.4 Autenticidad de la configuración que baja

- **Primera versión: canal autenticado y reglas de TUF, sin firma propia.** La configuración efectiva baja con la sincronización por TLS, con el token de la persona o la credencial del teléfono, y el teléfono aplica: versión estrictamente mayor que la vigente (anti-retroceso, 26, como `Actualizador.cs:436-438`); identificador del equipo destino igual al propio; validación contra el esquema embebido (tipo, rango, `fijable`). Si algo falla, conserva la última válida, lo anota en Diagnóstico y lo reporta en la próxima sincronización. **K2.**
- **Diferencia con el índice firmado**: el índice es estático por canal y se firma fuera de línea (7); la configuración efectiva es distinta por equipo y cambia cuando el administrador guarda, de modo que firmarla obliga a una clave en línea en el servidor, que protege menos que la del índice. Por eso la firma no se propone para la primera versión; queda como pieza para cuando el receptor y el panel vivan en servidores distintos. **K2.**
- **La configuración no puede abrir capacidades**: un ajuste sólo toma valores del esquema del contenedor; un valor desconocido se ignora. Con eso, un servidor comprometido puede cambiar ajustes, pero no instalar código; el código sigue entrando sólo por el índice firmado. **K1** (se comprueba con una prueba del validador).

### 2.5 Credencial del teléfono

El PO la decidió para la primera versión (README §3). Diseño propuesto, **K2** salvo lo marcado:
- **Alta**: el teléfono genera un par ECDSA P-256 en el Keystore (31), sin exigir el desbloqueo, porque debe servir con la app cerrada. Manda la clave pública al servidor durante una sesión con cuenta; en modo `Dispositivo`, con un código de alta de un solo uso que da el panel. A diferencia del QR de ODK (30), el secreto no viaja: lo crea el teléfono y no sale de él.
- **Alcance**: sólo `POST` a la bandeja, de filas cuyo dueño sea la cuenta o el equipo atados a la credencial; no lee respuestas, no baja definiciones ni configuración. Cada pedido va firmado sobre método, ruta, `Idempotency-Key` y hora, y el receptor rechaza firmas viejas.
- **Revocación**: desde el panel, por equipo o por lote; se aplica en el servidor en el próximo pedido; queda en la auditoría. El teléfono pasa a «credencial revocada» y deja de intentar con la app cerrada.
- **Lo pendiente al revocar**: no se borra en el teléfono (como 11). Queda retenido hasta que la persona ingrese y lo envíe con su token, o hasta un alta nueva; la idempotencia del receptor (12) absorbe lo que ya hubiera llegado. Lo que llegó antes de revocar queda con su autor (como 30).
- **Equipo perdido o robado**: el panel tiene una acción «equipo perdido» que revoca la credencial, revoca en el servidor la sesión de la persona y marca el equipo. Quien tenga el teléfono puede subir hasta la revocación (31): ese es el costo aceptado. La app no es un sistema de gestión de equipos: no borra el teléfono ni lo ubica (32, 33). Si se ofrece «borrar lo local en el próximo contacto», se pierde lo pendiente: **K3**, pregunta en 2.7.

### 2.6 Datos del equipo que se reportan

**K3** (README §8). Propuesta, con la regla «lo necesario para administrar la app, no a la persona» (35):
- **Sí**: identificador de instalación aleatorio (3), no el IMEI ni el número de serie; versión de la app, del contenedor y del contenido; sistema y versión; modelo; última sincronización con hora del servidor; versión de la configuración vigente; cantidad de pendientes; errores como códigos, sin contenido de respuestas; estado de la credencial; espacio libre en rangos.
- **No**: ubicación, número de teléfono, IMEI, lista de apps, contactos, mensajes, fotos fuera de la app (como el «nunca» de 39).
- **Aviso**: una pantalla «Qué ve la organización de este equipo» dentro de la app, con la finalidad, quién lo ve, el responsable y los derechos (37), como la página de Intune (39).
- **Base legal**: en RelevamientoVial, con teléfono de la organización, la excepción contractual del art. 5 inc. 2 d) parece aplicar (36); en Trayecto el teléfono es del encuestador y hace falta el consentimiento del art. 5 inc. 1. Esta lectura es de la voz, no de un abogado: que la confirme quien asesore en lo legal.

### 2.7 Reglas mínimas para la primera versión

1. El servidor resuelve la configuración efectiva por equipo; el teléfono no resuelve conflictos (K2).
2. Orden: «todos», luego etiquetas; fijo sobre sugerido; nunca se suman valores; dos etiquetas en conflicto no se aplican hasta que el administrador ordene (K2).
3. El esquema de ajustes vive en el contenedor y dice qué es fijable; el tema no lo es (K2; la lista, K3).
4. Toda acción del panel sobre configuración, etiquetas, credenciales, roles y equipos queda en una auditoría de sólo agregar, que nadie apaga (K2).
5. La configuración baja por TLS autenticado, con versión estrictamente mayor y validación de esquema; si falla, queda la última válida (K2).
6. La credencial del teléfono nace en el Keystore, sólo sube a la bandeja, se revoca desde el panel y la revocación nunca borra lo pendiente (K2).
7. «Equipo perdido» revoca la credencial y la sesión, sin borrar ni ubicar (K2).
8. El teléfono reporta sólo la lista «Sí» de 2.6 y la app muestra qué ve la organización (K3).

Preguntas para el PO (K3), sin respuesta por defecto:
- **Roles.** Un encargado de una cuadrilla, ¿puede revocar la credencial de un equipo de su etiqueta, o sólo el administrador? Propuesta: el encargado también, porque el equipo perdido no espera; queda en la auditoría.
- **Borrado al próximo contacto.** Ante un equipo robado, ¿se ofrece borrar los datos de la app cuando vuelva a conectarse, perdiendo lo pendiente? Propuesta: no en la primera versión; la revocación alcanza para cortar la subida.
- **Datos del equipo.** ¿Alcanza con la lista «Sí» de 2.6? Propuesta: sí, sin ubicación, también en RelevamientoVial.

### 2.8 Observaciones sobre lo que ya decidió el PO

- **«Sin señal usa la última configuración que recibió»**: coincide con Intune (28). TUF pide no confiar en lo vencido (26); para la configuración no conviene, porque un teléfono cinco días sin señal quedaría sin configuración. Se compensa mostrando en el teléfono y en el panel la fecha de la configuración vigente.
- **La credencial del teléfono en la primera versión**: la mesa del tramo 1 advirtió que deja subir a quien robe el teléfono (`../0003-Sincronizacion-Resiliente/Propuesta.md` §6, pregunta 1). La industria lo acepta con revocación (ODK, 30), y el Keystore confirma que la clave no se copia pero se usa en el equipo (31). El riesgo queda acotado a subir filas, hasta la revocación.

## 3. Lo que no pude mirar

- Cómo autentican el canal las configuraciones gestionadas de Android Enterprise y AppConfig de iOS (29), y TR-069 y TR-369 en cuanto a roles y auditoría.
- El registro de auditoría de la consola de Google y qué ve la persona de una auditoría en cualquier sistema (25).
- El equivalente de iOS al Keystore (Keychain y Secure Enclave) para la credencial; la página de retiro de Intune, distinta de la de borrado.
- Qué pasa con lo no enviado en un teléfono con usuario de app revocado en ODK (30 no lo dice).
- La reglamentación de la autoridad de aplicación de la Ley 25.326, el proyecto de reforma y las normas laborales sobre control del empleado (40).
- Ninguna prueba: el validador de esquema y la resolución de precedencia se proponen como funciones puras con su prueba, que corren en otra fase.
