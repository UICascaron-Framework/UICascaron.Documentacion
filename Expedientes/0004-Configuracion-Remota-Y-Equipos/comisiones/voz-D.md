# Voz D · La gestión de equipos desde el panel

> Informe de la voz D de la mesa del expediente 0004 (README §5, frente D). Trabajado sin ver los informes de las otras voces. Las citas de código van con la ruta relativa al repositorio `UICascaron`; las de la web, con el enlace que se abrió y la frase literal en inglés.

## Índice

1. [Qué encontré](#1-qué-encontré)
   - 1.1 El framework hoy
   - 1.2 La gestión de equipos de empresa (Intune y Android Enterprise)
   - 1.3 Los routers: TR-069 y TR-369
   - 1.4 Los instrumentos de relevamiento (CommCare, ODK, KoboToolbox, ArcGIS)
   - 1.5 Lo que tienen en común
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
   - 2.1 Qué reporta el teléfono y cuándo
   - 2.2 La vista de equipos del panel
   - 2.3 La salida y la devolución del equipo
   - 2.4 El plan de trabajo que llega solo
   - 2.5 La prueba en un teléfono (diseño; se corre en otra fase)
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)

## 1. Qué encontré

### 1.1 El framework hoy

- **D1.** El equipo se identifica por instalación, no por aparato: en el primer arranque se crea `"dispositivo-" + Guid` y se guarda con la clave `instalacion.id` en la tabla de configuración (`Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs:14`, `:21-25`). Si se reinstala la app o se borran sus datos, el mismo teléfono aparece como un equipo nuevo (deducido del código: el identificador sólo vive en la base local).
- **D2.** Ese identificador es el «dueño» de las filas de la bandeja en modo Dispositivo; con cuenta, el dueño pasa a ser la identidad autenticada, y cambiar el modo de ingreso envía antes lo pendiente (`IdentidadDelDispositivo.cs:5-11`).
- **D3.** La tabla de configuración es de pares clave-valor sin tipo, sin versión y sin origen (administrador o usuario): `FilaDeConfiguracion { Clave, Valor }` (`Demo/src/UICascaron.Shell/Data/Tablas.cs:101-106`).
- **D4.** El registro de fallas es un JSONL local fuera de la base, con tope de 256 KiB por archivo y un archivo anterior que se pisa (`Demo/src/UICascaron.Core/Fallas/RegistroDeFallas.cs:6-9`, `:17`). Cada falla lleva `Id`, `Fecha`, `Origen` (cascarón, contenido o sistema), `Tipo`, `Mensaje` (500 caracteres), `Detalle` (4000, la pila) y `Pantalla` (`Demo/src/UICascaron.Core/Fallas/Falla.cs:8-18`, `:30-35`).
- **D5.** Hay una cola de reportes con estado y tope de 50 entradas, pero «El framework NO trae una implementación ni un servidor» para enviarla (`Demo/src/UICascaron.Core/Fallas/ColaDeReportes.cs:5-8`, `:32`; `Demo/src/UICascaron.Shell/App.cs:29-31`).
- **D6.** Hoy el teléfono no le reporta al servidor ningún estado del equipo: no hay latido ni inventario. Búsqueda en `Demo/src`: `IPuertoDeReporte` sólo se consume (`Demo/src/UICascaron.Shell/Fallas.cs:99`) y ningún archivo lo implementa.
- **D7.** El tramo 1 ya define la materia prima del reporte: el comprobante de cada sincronización con `fin` (hora del servidor), `bajadas: {conjunto, version}[]` y `pendientes`, y la «Última sincronización que ve el panel» (`../0003-Sincronizacion-Resiliente/Propuesta.md`, §3.2); y una vista de incompletos con la marca «trabado» contada desde el último contacto del teléfono (§3.3).

### 1.2 La gestión de equipos de empresa

- **D8.** Android Enterprise (Android Management API) guarda por equipo, entre otros: `appliedPolicyVersion` («The version of the policy currently applied to the device»), `lastStatusReportTime` («The last time the device sent a status report»), `lastPolicySyncTime` («The last time the device fetched its policy»), `policyCompliant` y `nonComplianceDetails` («Details about policy settings that the device is not compliant with»), `softwareInfo`, `hardwareInfo`, `enrollmentTime` y `userName`. Fuente: https://developers.google.com/android/management/reference/rest/v1/enterprises.devices
- **D9.** La política tiene versión: «The version is incremented each time the policy is updated». Con `appliedPolicyVersion` del D8, el servidor sabe si cada equipo ya aplicó la última: es el acuse de recibo de la configuración. Fuente: https://developers.google.com/android/management/reference/rest/v1/enterprises.policies
- **D10.** En Android Enterprise, cada categoría de reporte se enciende o se apaga por política (`StatusReportingSettings`: `applicationReportsEnabled`, `softwareInfoEnabled`, `memoryInfoEnabled`, `networkInfoEnabled`, `hardwareStatusEnabled`, `powerManagementEventsEnabled` y otras), y varias dicen «No data for personally owned work-profile devices». Fuente: la misma página de políticas del D9.
- **D11.** Intune separa lo que la organización nunca ve («Calling and web browsing history», «Email and text messages», «Contacts», «Calendar», «Passwords», «Pictures», «Content of user-created documents») de lo que siempre ve (dueño, nombre, número de serie, modelo, fabricante, sistema operativo y versión, IMEI). Sobre la ubicación: «Your organization can view a lost corporate-owned device's location. They can't view a personal device's location». En un teléfono personal sólo ve las apps gestionadas. Fuente: https://learn.microsoft.com/en-us/intune/user-help/enrollment/data-visibility
- **D12.** Intune aplica acciones a lotes de hasta 100 equipos («perform tasks on up to 100 devices at the same time»); en Android, las acciones por lote son borrar, renombrar, reiniciar, restablecer y activar eSIM. «Retire» quita los datos y la configuración de la empresa y deja los personales; «Wipe» restablece el equipo de fábrica. Fuente: https://learn.microsoft.com/en-us/intune/intune-service/remote-actions/bulk-device-actions (redirige a la página de acciones de equipos).
- **D13.** En la misma página: «Retire, Wipe, and Delete actions take precedence over all other actions»; hay topes diarios por organización (Wipe 500, Retire 1.000, Delete 1.000); y «A status of Completed on a delete action means the process is complete on the server side; it doesn't confirm that the client device finished the Retire». Intune distingue lo pedido en el servidor de lo cumplido en el equipo.
- **D14.** Intune puede mandar a un equipo Android o iOS un aviso propio («Send custom notification»), y la acción «Sync» hace que el equipo traiga «the latest policies and configurations». Ambas acciones exigen que el equipo tenga conexión («Devices must be connected to the Internet to receive remote commands»). Fuente: la misma página del D12.

### 1.3 Los routers: TR-069 y TR-369

- **D15.** En GenieACS, un servidor de configuración TR-069 de código abierto, la configuración se asigna con «presets», que tienen peso, precondiciones y acciones: «Presets with higher weight take precedents over those with a lower weight»; entre las acciones están «Add Tag: Adds a tag to the CPE» y «Remove Tag». Si no se indican eventos, el preset se revisa en cada contacto del equipo, y se puede limitar a una franja horaria. Fuente: https://github.com/genieacs/genieacs-gui/wiki/Presets-Tab (la wiki de la interfaz anterior; la actual puede diferir).
- **D16.** En GenieACS: «Provisions are mapped to devices using presets», y las etiquetas son parámetros del equipo: «Tags appear as child parameters that are writable and have boolean value». La página usa los eventos `0 BOOTSTRAP`, `1 BOOT` y `7 TRANSFER COMPLETE` del equipo para decidir cuándo aplicar. Fuente: https://docs.genieacs.com/en/latest/provisions.html
- **D17.** El aviso periódico de TR-069 (evento `2 PERIODIC`, con el intervalo `PeriodicInformInterval`) es la forma en que el router se reporta solo, sin que el servidor lo llame. `[SIN VERIFICAR]`: la página de qacafe que lo explica no abrió (pide verificación de navegador) y no abrí el documento del Broadband Forum.
- **D18.** En TR-369 (USP), los eventos se nombran como parámetros terminados en «!», por ejemplo `Device.Boot!` (§2.6.3), y «A Role refers to the set of permissions (i.e., an access control list) that a Controller is granted by an Agent» (§1.4). Fuente: https://usp.technology/specification/. El contenido de `Boot!` y `Periodic!` está más adelante en esa página y no lo leí `[SIN VERIFICAR]`.

### 1.4 Los instrumentos de relevamiento

- **D19.** CommCare muestra, por usuario y por app, el informe «Aggregate User Status» con «Last Submission», «Last Sync», «Application Version», «CommCare Version» y la cantidad de formularios sin enviar en el teléfono. Según la misma página, los datos llegan por un latido: «Mobile devices send heartbeat requests to update all of the above information». «Last Sync» es «the time elapsed since the mobile worker last got data back from the CommCareHQ server». Aparte, «Device Log Details» lista fecha, tipo, usuario, «Device ID» y mensaje de error. Filtros: usuarios, aplicación y fecha; la página no menciona filtros por grupo ni por ubicación. Fuente: https://dimagi.atlassian.net/wiki/spaces/commcarepublic/pages/2143945944/Manage+Deployment+Reports. Otra página de la misma ayuda, que no abrí, diría que la versión sale del último formulario enviado `[SIN VERIFICAR]`.
- **D20.** ODK Central no tiene inventario de equipos: sugiere que los usuarios de app «can represent devices (device1, device2) or roles». El QR de cada usuario de app «contains information about how to find your ODK Central server, and how to prove to the server that the mobile device belongs to a valid App User». Al revocarlo, «any mobile devices already configured with their code will no longer have access to the project»; lo ya enviado queda. La página no dice qué pasa con lo que el teléfono todavía no envió. Fuente: https://docs.getodk.org/central-users/
- **D21.** ODK Collect tiene tres modos de actualizar los formularios: «Manual» (el modo por defecto), «Previously downloaded forms only» y «Exactly match server». En el segundo, «Enumerators will receive a notification when one or more forms on the device have an update available»; en la bajada automática, «The user will receive a notification when the automatic download completes with either a success or failure». Con clave de administrador, «some settings may be hidden». Fuente: https://docs.getodk.org/collect-settings/
- **D22.** KoboToolbox no tiene informe de equipos. Lo que sabe del equipo sale de los metadatos que cada formulario elige: inicio, fin, fecha, `audit`, usuario, número de teléfono, `device id` y la ubicación al abrir el formulario. Fuente: https://support.kobotoolbox.org/form_meta.html
- **D23.** ArcGIS Workforce: «While in a connected environment, download the map you'll be working with for the day», y después se trabaja «with or without an internet connection». Lo hecho sin señal se sube cuando ocurre «an automated sync or manual sync»; la sincronización automática corre cada 15 minutos con conexión. Las asignaciones pasan por «Assigned», «In progress» y «Completed». La página no menciona avisos de asignación nueva. Fuente: https://doc.arcgis.com/en/workforce/android-phone/help/complete-your-first-assignment.htm

### 1.5 Lo que tienen en común

- Los gestores de equipos (Android Enterprise, Intune, TR-069) tienen una entidad **equipo** separada del usuario, con su versión de configuración aplicada y su último contacto (D8, D9, D11, D16). Los instrumentos de relevamiento informan **por usuario** (CommCare, D19) o hacen del usuario un equipo (ODK, D20; Kobo, D22). La definición de «Equipo» del README §1, «Se identifica aparte del usuario», sigue a los gestores, y la industria la respalda.
- Los gestores separan **lo asignado** de **lo aplicado**: versión de la política contra versión aplicada (D9), acción «Completed» en el servidor contra el retiro cumplido en el equipo (D13). Ese par es el acuse que pide la historia del plan de trabajo.
- El reporte llega con el contacto del equipo (latido de CommCare, D19; contacto con el servidor de configuración en TR-069, D15), no porque el panel lo pida: sin conexión, ninguna acción llega (D14).
- Lo que no invade a la persona se resuelve por lista cerrada y por categorías que se encienden o se apagan (D10, D11), con menos datos en el teléfono que no es de la organización.

## 2. Qué conviene tomar para UICascaron

Clases según README §1. Lo que el PO ya decidió (README §3) no se reabre. **Observación sobre §3:** que el teléfono sin señal use la última configuración que recibió coincide con lo que hacen Workforce (D23) y los gestores (D14). Ningún sistema de los que miré aplica un cambio sin que el equipo tenga contacto.

### 2.1 Qué reporta el teléfono y cuándo

**El reporte del equipo** viaja con cada sincronización, sin un trabajo de fondo propio: el panel ve «último contacto» y el estado del equipo en esa fecha (D7, D19). Si el envío con la app cerrada está encendido (README §3), el mismo trabajo de fondo del tramo 1 manda el reporte una vez por día aunque no haya nada que subir (K2: frecuencia).

| Campo | Para qué | Clase |
|---|---|---|
| Identificador de instalación (`instalacion.id`, D1) | Distinguir el equipo del usuario | K2 |
| Plataforma, versión del sistema y modelo | Explicar fallas por aparato (Intune siempre lo ve, D11) | K3 (lista de datos) |
| Versión del contenedor y del contenido | Saber quién quedó atrás (CommCare, D19) | K2 |
| Versión de la configuración aplicada y perfil | El acuse de configuración (D9) | K2 |
| Versión de cada conjunto bajado (plan de trabajo, definiciones) | El acuse del plan (D7, `bajadas`) | K2 |
| Última sincronización (hora del servidor) y resultado | «Última sincronización» del panel (D7) | K2 |
| Pendientes: cantidad y antigüedad del más viejo | Ver lo que no llegó antes de una devolución (CommCare, D19) | K2 |
| «Listo sin señal» (sí o no, y qué falta) | La historia del plan de trabajo (§2.4) | K2 |
| Espacio libre por tramos (bajo umbral sí o no) | Mapas pesados; enlaza con K2-1 del tramo 1 | K2 |
| Permiso de notificaciones (sí o no) | Sin él no hay aviso de trabajo nuevo ni aviso de pendientes | K2 |
| Fallas desde el último reporte: `Fecha`, `Origen`, `Tipo` y `Mensaje` (D4) | Errores reportados (pedido del PO, README §2) | K2 |

**Lo que no se reporta** (K3, propuesta): ubicación, número de teléfono, IMEI o número de serie, lista de apps, contactos y contenido del teléfono. Es la lista de Intune de lo que nunca se ve (D11) más la ubicación, que Intune sólo muestra en el equipo de la organización perdido. El `Detalle` de una falla (la pila, D4) no sube por defecto: puede arrastrar valores de un formulario. Sube sólo cuando el administrador pide el diagnóstico de un equipo, y el usuario lo ve (K2). En el teléfono del encuestador, que es suyo (Trayecto, README §6), el modelo también se puede apagar: cada campo optativo es una pieza que se enciende o se apaga, como en Android Enterprise (D10) y según el criterio del PO (README §3).

**Pregunta K3 para el PO:** ¿el panel muestra el modelo del teléfono? Propuesta: sí en RelevamientoVial (el teléfono es de la organización), apagado por defecto en Trayecto.

### 2.2 La vista de equipos del panel

- **Columnas:** nombre del equipo (lo pone el administrador; por defecto, el identificador corto) · etiquetas · a cargo de (usuario, si hay salida registrada, §2.3) · último contacto · última sincronización completa · pendientes (cantidad, el más viejo) · versión del contenedor y del contenido · configuración: perfil, versión aplicada contra vigente («al día» o «atrasada») · plan: versión en el equipo contra la asignada, y «listo sin señal» · fallas de los últimos 7 días · espacio («bajo» o vacío) · notificaciones («apagadas» o vacío) · credencial (activa o revocada). K2.
- **Filtros:** etiqueta · sin contacto hace más de N días · configuración atrasada · plan no recibido · versión menor que X · con pendientes · con fallas · a cargo o en la oficina · credencial revocada. Son las preguntas que responden los informes de CommCare (D19) y que la vista de incompletos del tramo 1 ya cuenta desde el último contacto (D7). K2.
- **Etiquetas:** varias por equipo (README §1); se crean en el panel y se eligen de una lista, sin texto libre en cada asignación, para no tener «norte» y «Norte». Un perfil se aplica a una etiqueta o a todos. La precedencia cuando dos chocan es del frente S. K2.
- **Acciones por lote:** agregar o quitar una etiqueta (como «Add Tag» en GenieACS, D15) · aplicar un perfil · pedir que sincronice · mandar un aviso (como en Intune, D14) · habilitar la salida o registrar la devolución · revocar la credencial. Antes de confirmar, el panel muestra cuántos equipos y cuáles; después, «aplicado en N de M», contado con los acuses (D9, D13), porque cada equipo lo recibe en su próximo contacto. Tope por lote: Intune usa 100 (D12); para UICascaron, K2 con un valor que se mida. Revocar la credencial a más de un equipo por vez pide una segunda confirmación (K2; los roles y la auditoría son del frente S).

### 2.3 La salida y la devolución del equipo (sin terminal de retiro)

- **Salida.** El administrador, en el panel, pone «a cargo de U» al equipo E. En el próximo contacto, el teléfono muestra «Este equipo queda a tu cargo desde el día D» y el usuario lo acepta: ese es el visto bueno. La aceptación vuelve como acuse y el panel pasa de «salida habilitada» a «a cargo de U». Hasta que el usuario acepta, el equipo sigue en la oficina. Es el par asignado y aplicado de los gestores (D13). K2 la mecánica; K3 si el visto bueno lo da el usuario en el teléfono o alcanza con el panel.
- **Devolución.** La pide el usuario («Devolver equipo») o el administrador. El teléfono sincroniza primero. Con pendientes, el panel muestra «devolución con N pendientes» y no la da por cerrada. Al cerrarla se cierra la sesión del usuario y su cofre, pero las filas de otro dueño no se borran sin enviar (D2, ADR-0002 §5). La industria ofrece borrado selectivo (Retire de Intune, D12) o revocación sin regla para lo no enviado (ODK, D20); ninguna de las páginas que abrí resuelve lo pendiente, y CommCare sólo lo cuenta (D19).
- **Pregunta K3 para el PO:** ¿se puede dar por devuelto un equipo con pendientes? Propuesta: no; queda «devuelto con pendientes» con una alerta en el panel, hasta que suban o el administrador los dé por perdidos con un motivo.
- **Reinstalación.** Si se reinstala la app, el teléfono aparece como equipo nuevo (D1). Propuesta: el panel ofrece «es el mismo equipo que…» para pasar las etiquetas y la carga al nuevo identificador. K2.

### 2.4 El plan de trabajo que llega solo

- **Aviso de trabajo nuevo.** Cuando la sincronización automática trae una versión nueva del plan, el teléfono muestra una notificación local con lo nuevo («3 proyectos nuevos»), como hace ODK Collect con los formularios (D21). En la primera versión no hay push: llega con la sincronización automática del tramo 1, y el panel muestra «asignado, todavía no llegó». K2. El push para despertar la sincronización queda para la segunda versión; su costo en iOS con la app cerrada no lo verifiqué (`[SIN VERIFICAR]`).
- **«Listo para trabajar sin señal».** Es un estado que calcula el teléfono: el plan de la versión asignada, con todos sus mapas y referencias, bajó completo (bytes y huella, como el paquete completo del tramo 1, §3.3, pero en la bajada), y el contenido que lo usa está instalado. Se lo muestra a la persona como una marca con lo que falta («falta el mapa de la ruta 12, 800 MB, esperando wifi») y sube en el reporte (§2.1). Workforce le pide a la persona que baje el mapa mientras tiene conexión (D23); acá lo hace la app y lo dice. K2.
- **Mapas pesados.** Bajan por la red que permita la sincronización automática (sólo wifi, o wifi y datos), se reanudan si se cortan y se controla el espacio antes de empezar (K2-1 del tramo 1). K2.
- **Acuse a la oficina.** El panel muestra, por equipo, «plan v7 asignado; en el equipo v7 desde la hora H; listo sin señal», con la versión aplicada que reporta el teléfono (D9). Al volver la señal, el comprobante (D7) le dice a la oficina que los datos llegaron. **Pregunta K3 para el PO:** además de «llegó», ¿se reporta «visto» (la persona abrió el aviso)? Propuesta: no en la primera versión; «llegó» alcanza para la historia del PO y «visto» mide a la persona.

### 2.5 La prueba en un teléfono (diseño; se corre en otra fase)

**Qué mide.** El tiempo desde que el administrador asigna un plan en el panel hasta que el panel ve el acuse con «listo sin señal», y que se pueda trabajar sin señal y la oficina reciba los datos al volver.

- **Equipos:** un Android físico y un iPhone físico, con el receptor de prueba; sin emulador, porque el trabajo de fondo y el ahorro de batería son la variable.
- **Casos:** (1) la app abierta; (2) la app en segundo plano; (3) la app cerrada por el usuario; (4) el ahorro de batería encendido; (5) el permiso de notificaciones negado; (6) un mapa de 1 GB sólo con wifi y el teléfono con datos móviles; (7) el modo avión después del acuse: registrar con foto y audio, y volver a la red; (8) la devolución con 2 pendientes.
- **Medidas:** el tiempo hasta el acuse (5 repeticiones por caso; mediana y máximo), si apareció el aviso, el estado que ve el panel en cada paso y el comprobante final. En el caso 8, que el panel muestre «devolución con 2 pendientes» y que no se pierda ninguna fila.
- **Criterio:** no se fija de antemano un tiempo máximo. La primera corrida da la medida y su rango, y recién después se propone el umbral del filtro «plan no recibido» (§2.2).

## 3. Lo que no pude mirar

- La consola de Google (lista de equipos móviles y sus columnas): sólo vi la API de Android Enterprise (D8 a D10).
- Los informes de equipos de Survey123: no los busqué. De ArcGIS sólo vi la ayuda de Workforce (D23), no la de Field Maps ni la de las áreas de mapa sin conexión.
- La página de inventario de Intune (las propiedades por equipo), sus filtros y el modo de equipo compartido (ingreso y salida de usuarios en un mismo teléfono), que es lo más cercano a la salida del equipo.
- El texto normativo de TR-069 (Broadband Forum) y los eventos `Boot!` y `Periodic!` de TR-369 (D17, D18).
- En ODK Central, si la lista de usuarios de app muestra el último uso, y su registro de auditoría.
- En CommCare, la página que daría el último formulario como fuente de la versión (D19).
- El push con la app cerrada en iOS y Android: costo y límites (§2.4).
