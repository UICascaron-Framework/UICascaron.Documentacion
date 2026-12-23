# Informe · expediente 0004 · Configuración remota con bloqueo y gestión de equipos

> Lo que encontró la mesa en sus tres frentes: C (configuración remota con bloqueo), D (gestión de equipos desde el panel) y S (administración y seguridad). Consolida `comisiones/voz-C.md`, `voz-D.md` y `voz-S.md`, que se escribieron por separado. No propone: las propuestas están en `Propuesta.md`. Se lee solo; las palabras del expediente (ajuste fijo y sugerido, equipo, etiqueta, perfil, credencial del teléfono, contenedor, contenido, K1 a K3) son las del `README.md` §1.

## Índice

1. [Palabras y cómo se citan las fuentes](#1-palabras-y-cómo-se-citan-las-fuentes)
2. [Lo que ya hace el framework](#2-lo-que-ya-hace-el-framework)
3. [Frente C: configuración remota con bloqueo](#3-frente-c-configuración-remota-con-bloqueo)
4. [Frente D: gestión de equipos](#4-frente-d-gestión-de-equipos)
5. [Frente S: administración y seguridad](#5-frente-s-administración-y-seguridad)
6. [Lo que ya decidió el PO, frente a lo encontrado](#6-lo-que-ya-decidió-el-po-frente-a-lo-encontrado)
7. [Dónde las voces no coinciden](#7-dónde-las-voces-no-coinciden)
8. [Diseño de la prueba en un teléfono](#8-diseño-de-la-prueba-en-un-teléfono)
9. [Lo que no se miró](#9-lo-que-no-se-miró)
10. [Fuentes web](#10-fuentes-web)

## 1. Palabras y cómo se citan las fuentes

| Palabra o marca | Qué quiere decir |
|---|---|
| **C-n, D-n, S-n** | La afirmación n de la voz C, D o S, en su informe de `comisiones/`. |
| **[Wn]** | Una página web que abrió una voz; la lista con su enlace está en §10. Las citas literales están en el informe de la voz. |
| **Shell/, Core/, Receptor/** | En el repositorio `UICascaron`: `Demo/src/UICascaron.Shell/`, `Demo/src/UICascaron.Core/` y `Demo/tools/UICascaron.Receptor/`. |
| **Tramo 1** | El expediente `0003-Sincronizacion-Resiliente`, que trata la sincronización y la bajada. |
| **ACS** | En los routers, el servidor del proveedor que configura los equipos (TR-069). |
| **EMM o MDM** | El sistema de gestión de equipos de una empresa (por ejemplo, Intune). |
| **TUF** | The Update Framework: una especificación de amenazas y reglas para canales de actualización. |
| **[SIN VERIFICAR]** | La voz no pudo abrir una fuente que lo diga. Se deja así. |

## 2. Lo que ya hace el framework

| Pieza | Qué hace hoy | Archivo y línea | Voces |
|---|---|---|---|
| Configuración del contenedor | Se fija al compilar con propiedades `-p:Fc…`; no baja del servidor | Shell/`ConfiguracionDelCascaron.cs:6-11`, `:16-32`, `:75-77` | C-1, S-1 |
| Tabla `configuracion` | Pares `Clave`/`Valor` sin origen, modo, tipo ni versión | Shell/`Data/Tablas.cs:101-106`; Shell/`Data/ContextoDelCascaron.cs:48-50` | C-2, D-3, S-2 |
| Escritura de un valor | Agrega o pisa por clave, sin mirar quién escribe | Shell/`Data/DbSqlite.cs:281-298` | C-3 |
| Uso actual de esa tabla | Estado interno: id de instalación, sesión, fotos, captura pendiente | Shell/`Sync/IdentidadDelDispositivo.cs:14,20-24`; Shell/`Auth/SesionDelUsuario.cs:484-486,688-689,802-810`; Shell/`Bridge/DespachadorDelPuente.cs:276-278`; Shell/`Catalogo/CamaraDelCascaron.cs:77,167` | C-4 |
| Identidad del equipo | `"dispositivo-" + Guid` en `instalacion.id`; identifica, no autentica; dueño de las filas sin cuenta. Si se reinstala, es un equipo nuevo (deducido del código) | Shell/`Sync/IdentidadDelDispositivo.cs:5-11`, `:21-25` | D-1, D-2, S-3 |
| Puente | Sin capacidad para leer o cambiar ajustes; los ids del catálogo son estables y no se reutilizan | Core/`Contracts/Puente/CatalogoDeCapacidades.cs:8-9,38,42,58,68`; Shell/`Bridge/DespachadorDelPuente.cs:172-253` | C-5, C-7 |
| Bajada | `GET referencias/{conjunto}` → `{ version, datos }`, con token si hay sesión | Shell/`Sync/ClienteDelReceptor.cs:102-123` | C-6 |
| Fallas | JSONL local, 256 KiB por archivo; campos `Id`, `Fecha`, `Origen`, `Tipo`, `Mensaje` (500), `Detalle` (4000), `Pantalla` | Core/`Fallas/RegistroDeFallas.cs:6-9,17`; Core/`Fallas/Falla.cs:8-18,30-35` | D-4 |
| Reporte al servidor | Cola de 50 reportes sin implementación ni servidor; `IPuertoDeReporte` se consume y nadie lo implementa; no hay latido ni inventario | Core/`Fallas/ColaDeReportes.cs:5-8,32`; Shell/`App.cs:29-31`; Shell/`Fallas.cs:99` | D-5, D-6 |
| Receptor sin cuenta | Acepta sin token; no existe la credencial del teléfono | Receptor/`AutenticacionDelReceptor.cs:15-24` | S-4 |
| Panel, roles, auditoría | No existen (búsqueda en Receptor/) | Receptor/`IngresoApi/IngresoApiDelReceptor.cs:43`, `CanalEstatico.cs:37` (sólo encabezados) | S-5 |
| Índice del contenido | Firmado ECDSA P-256 con `keyId`, vence a los 30 días; sin firma válida no se usa nada | `01-Actualizacion-Sin-Tienda.md:36,104-113`; Core/`Update/VerificacionDelIndice.cs:18-22,50,67-68` | C-8, S-7 |
| Anti-retroceso | Versión estrictamente mayor que la instalada | Core/`Update/Actualizador.cs:436-438`; Core/`Update/PoliticaDeDefiniciones.cs:50` | S-8 |
| Claves revocadas | Se rechazan, pero publicar una revocación no está implantado | `FirmaEs256.cs:41-42`; Shell/`Actualizacion/ConjuntoDeClaves.cs:6-10` | S-9 |
| Sesión | Al cerrarla, revoca el token de renovación (RFC 7009); no hay revocación desde el servidor; cerrar o vencer no borra lo pendiente | Shell/`Auth/ClienteDelEmisor.cs:45-59`; `07-Red-Y-Autenticacion.md:43`; `Decisiones/ADR-0002-Autenticacion-Por-Piezas.md:143` | S-10, S-11 |
| Receptor | Separa por dueño; el cliente manda `Idempotency-Key` | Receptor/`RecepcionDeRespuestas.cs:65`; Shell/`Sync/ClienteDelReceptor.cs:53` | S-12 |
| Tramo 1 (propuesta, no código) | `sync.setAutomatic`; comprobante con `fin`, `bajadas` y `pendientes`; incompletos «trabado»; con cuenta, un trabajo sin pantalla no puede enviar | `0003-Sincronizacion-Resiliente/Propuesta.md:67`, §3.1, §3.2, §3.3 | C-5, D-7, S-6 |

## 3. Frente C: configuración remota con bloqueo

- **TR-069.** El ACS lee y escribe parámetros; el router abre la sesión (Inform) y reintenta si falla [W1]. Cada parámetro tiene Notification (activa o pasiva) y Access List; un cambio se aplica enseguida o queda pendiente hasta reiniciar [W2] (C-9 a C-11). Que la Access List «Subscriber» sea el bloqueo: [SIN VERIFICAR] (C-12).
- **TR-369.** Varios controladores por equipo, cada uno con un rol; modelo de datos con versión `Device:2` [W3] (C-13). Permisos r, w, x y n por ruta con un orden: de una implementación [W4]; en la norma, [SIN VERIFICAR] (C-14).
- **Chrome.** Políticas obligatorias y recomendadas; la obligatoria gana [W5][W7]. La recomendada es sólo el valor inicial y exige un lugar donde cambiarla; un control bloqueado se deshabilita con un mensaje en todos los lugares donde aparece; las políticas viejas se siguen aceptando al deprecarlas [W6] (C-15 a C-19). Sin conexión: [SIN VERIFICAR] (C-20).
- **Android Enterprise.** La app declara su esquema (`app_restrictions.xml`, con tipos y claves únicas) y la consola se arma con él; llega por otra app del equipo, en cualquier momento; la lectura es local; el bloqueo lo hace la app, sin modo fijo o sugerido por clave; la app puede responder a la consola con su estado [W8] (C-21 a C-27).
- **iOS.** Vía vieja por `NSUserDefaults`, sin cifrado, sin secretos [W9]; vía declarativa con datos de hasta 1 MB, secretos aparte y firma de código verificada, que prevalece sobre la vieja [W10] (C-28, C-29). Qué ve la persona: [SIN VERIFICAR] (C-30).
- **Intune.** Dos canales, por equipo o por app; el esquema es del desarrollador; fijo o sugerido por ajuste según la app (clave compañera `…UserChangeAllowed`); asignación por grupos y filtros; consulta cada 30 o 720 minutos; estado por equipo en la consola [W11] (C-31 a C-35).
- **ODK Collect y Central.** Ajustes protegidos con contraseña, que se esconden [W12]; el QR es un JSON con ajustes generales y protegidos, con las contraseñas en claro, y reinicia lo que no trae; Central lo usa como ingreso sin contraseña [W13]; en el código, la importación valida el JSON entero y migra claves viejas (`ProtectedProjectKeys.kt:4,47`, `AdminPasswordProvider.java:14-20`, `SettingsImporter.kt:25-26,49,52,69-72`, en `github.com/getodk/collect`) (C-36 a C-40). Que borrar los datos saque la contraseña: [SIN VERIFICAR] (C-41).
- **Firebase Remote Config** (contraste). Cambia la app sin publicarla; no sirve para bloquear ni para secretos; segmenta por versión e idioma; sin conexión usa los valores por defecto y los de la sesión anterior [W14][W15]. No hay fijo ni sugerido (C-42 a C-46). El intervalo de 12 horas: [SIN VERIFICAR].

### 3.1 Tabla comparativa

| Sistema | Qué se fija | Quién | Cómo llega | Cómo se ve bloqueado | Sin conexión | Versión del esquema |
|---|---|---|---|---|---|---|
| TR-069 | Parámetros del modelo de datos [W1][W2] | El proveedor, desde el ACS | Sesión que abre el router, con reintentos [W1] | Access List sin «Subscriber» [SIN VERIFICAR] | Aplicado o pendiente hasta reiniciar [W2]; lo demás [SIN VERIFICAR] | Modelo con versión [W3] |
| TR-369 | Igual, con permisos por ruta [W4] | Varios controladores con rol [W3] | Mensajes USP | Rol sin escritura [SIN VERIFICAR en la norma] | [SIN VERIFICAR] | `Device:2` [W3] |
| Chrome | Obligatorias o recomendadas [W5] | Administrador | Plataforma o nube, con precedencia [W7] | Control deshabilitado con mensaje [W6] | [SIN VERIFICAR] | Las viejas se mantienen [W6] |
| Android Enterprise | Claves que declara la app [W8] | Administrador, por el EMM | App del EMM en el equipo [W8] | Lo decide la app [W8] | Lectura local [W8] | `app_restrictions.xml` con la app |
| iOS | Diccionario, o datos y secretos [W9][W10] | Administrador, por el MDM | Vía vieja o declarativa [W10] | [SIN VERIFICAR] | [SIN VERIFICAR] | XML de AppConfig [W9] |
| Intune | Claves de la app [W11] | Administrador, por grupos y filtros | Consulta cada 30 o 720 min [W11] | Por ajuste, si la app lo soporta [W11] | [SIN VERIFICAR] | Lo define el desarrollador [W11] |
| ODK Collect | Ajustes generales y protegidos [W13] | Quien tiene la contraseña, o el QR de Central [W12][W13] | QR: foto completa [W13] | Se esconde [W12] | Todo local | Migración de claves al importar |
| Firebase Remote Config | Parámetros con condiciones [W14] | El equipo de la app | Pedido y activación [W15] | No hay [W14] | Por defecto y sesión anterior [W15] | Por versión de la app [W14] |
| UICascaron hoy | Sólo al compilar (§2) | Quien compila | No baja | No hay | No aplica | No hay |

## 4. Frente D: gestión de equipos

- **Gestores de empresa.** Android Enterprise guarda por equipo la versión de política aplicada, el último reporte, la última vez que trajo la política, el cumplimiento y el inventario [W16]; la política sube de versión con cada cambio, y el par vigente contra aplicada es el acuse [W17]; cada categoría de reporte se enciende o se apaga, y varias no dan datos en perfiles personales [W17] (D-8 a D-10). Intune separa lo que nunca ve, lo que siempre ve y la ubicación sólo del equipo de la organización perdido [W18]; actúa por lotes de hasta 100 equipos, con topes diarios, y distingue «completado en el servidor» de «cumplido en el equipo»; sus acciones remotas exigen conexión [W19] (D-11 a D-14).
- **Routers.** En GenieACS, los presets tienen peso, precondiciones y acciones como agregar o quitar una etiqueta, y las etiquetas son parámetros del equipo [W20][W21] (D-15, D-16). El aviso periódico de TR-069: [SIN VERIFICAR] (D-17). Los eventos de TR-369 se nombran con «!» [W3]; su contenido: [SIN VERIFICAR] (D-18).
- **Instrumentos de relevamiento.** CommCare informa por usuario: último envío, última sincronización, versiones y formularios sin enviar, por latido, y aparte un registro de errores por equipo [W22] (D-19). ODK Central no tiene inventario: el usuario de app hace de equipo, y al revocarlo el teléfono pierde acceso; no dice qué pasa con lo no enviado [W23] (D-20). Collect avisa de formularios nuevos y del resultado de la bajada automática [W12] (D-21). KoboToolbox sólo tiene los metadatos de cada formulario [W24] (D-22). ArcGIS Workforce pide bajar el mapa con conexión, trabaja sin señal y sincroniza cada 15 minutos con conexión; no menciona avisos de asignación nueva [W25] (D-23).
- **Lo común, según la voz D.** Los gestores tienen una entidad equipo aparte del usuario; los instrumentos informan por usuario. Los gestores separan lo asignado de lo aplicado. El reporte llega con el contacto del equipo, no porque el panel lo pida. Lo que no invade se resuelve con listas cerradas y categorías que se encienden o se apagan (D §1.5).

## 5. Frente S: administración y seguridad

- **Precedencia.** Intune muestra el conflicto entre perfiles de configuración y pide resolverlo a mano; en protección de apps gana el más restrictivo y el primero aplicado se queda; en perfiles personalizados de Apple el sistema elige al azar [W26] (S-13 a S-15). La consola de Google y Chrome por grupos: gana un solo grupo por prioridad explícita, sin sumar valores, y se ve de dónde viene cada valor [W27][W28]; Chrome por origen: jerarquía fija, y lo obligatorio gana a lo recomendado [W7] (S-16 a S-18). Ninguno suma valores de un ajuste escalar.
- **Roles.** En Intune, un rol es permisos por categoría y acción, con alcance por grupos; las asignaciones se suman y pueden dar más acceso del buscado; los cambios de roles y el borrado remoto pueden pedir doble aprobación [W29][W30] (S-19 a S-21). ODK Central tiene cuatro roles web, y el usuario de app no entra al sitio [W23] (S-22).
- **Auditoría.** Intune registra todo cambio, no se puede apagar, guarda actor y propiedades cambiadas, y leerla es un permiso aparte [W31][W29] (S-23, S-24). Qué ve la persona de la auditoría: [SIN VERIFICAR] (S-25).
- **Autenticidad.** TUF nombra el retroceso, el congelamiento, la instalación arbitraria y el avance forzado, y pide no aceptar versiones menores ni archivos vencidos [W32] (S-26). Según la voz, el índice firmado del framework ya cubre retroceso, instalación arbitraria y congelamiento (S-27). Intune entrega la política al equipo desconectado en su próxima sincronización y no dice que venza [W26] (S-28). Cómo autentican el canal Android e iOS: [SIN VERIFICAR] (S-29).
- **Credencial y equipo perdido.** El usuario de app de ODK Central es la misma pieza: QR con un secreto, revocable, y lo subido queda con su autor [W23] (S-30). Una clave del Keystore de Android no se puede sacar del teléfono, pero quien lo tenga la puede usar; StrongBox admite ECDSA P-256 [W33] (S-31). El borrado remoto de Intune pide un rol y tiene tope; la ubicación sólo en equipos de la organización perdidos [W30][W18] (S-32, S-33).
- **Datos del equipo y Ley 25.326** (fuente oficial [W34]). El identificador asociable a quien lo usa es dato personal (art. 2); sólo lo necesario y para esa finalidad (art. 4); consentimiento libre, expreso e informado, salvo relación contractual (art. 5 inc. 1 y 2 d); aviso previo con finalidad, responsable y derechos (art. 6); seguridad que detecte desviaciones (art. 9) (S-34 a S-38). La voz aclara que su lectura no es la de un abogado. Reglamentación, reforma y normas laborales: [SIN VERIFICAR] (S-40).

## 6. Lo que ya decidió el PO, frente a lo encontrado

- **Dos capas con fijo y sugerido.** Lo confirman Chrome (obligatoria y recomendada) e Intune (`…UserChangeAllowed`); Android e iOS lo dejan a la app (C §2).
- **Sin señal, la última configuración recibida.** Coincide con Android, Firebase (C §2), Intune y Workforce (D §2, S-28). TUF pide no confiar en lo vencido; la voz S señala que para la configuración eso dejaría sin configuración al teléfono que pasa días sin señal (S §2.8).
- **El tema no se puede fijar.** Intune deja que cada app decida qué ajustes respetan al usuario, pero ningún sistema mirado tiene una lista de ajustes no fijables (C §2).
- **`sync.setAutomatic` contesta con error.** Chrome deshabilita el control antes de que la persona lo toque; con el error solo, el contenido se entera tarde (C §2).
- **Credencial del teléfono en la primera versión.** ODK la acepta con revocación; el Keystore impide copiarla, no usarla en el equipo (S §2.8).

## 7. Dónde las voces no coinciden

| Tema | Una voz | Otra voz |
|---|---|---|
| Un valor inválido en la configuración que baja | C-6 de su §2: se rechaza sólo esa clave y las demás se aplican | S §2.4: si algo falla, el teléfono conserva la última configuración válida |
| Firma de la configuración | C-11: firmada como el índice, si el frente S lo pide | S §2.4: sin firma propia en la primera versión, porque obligaría a una clave en línea |
| Quién resuelve | C-3: el contenedor resuelve fijo, usuario, sugerido y valor por defecto | S §2.1: el servidor resuelve los perfiles y el teléfono nunca resuelve un conflicto. Hablan de capas distintas; ninguna cruza la otra |
| El modelo del teléfono | D §2.1: pregunta al PO; apagado por defecto en Trayecto | S §2.6: en la lista «Sí», sin distinguir apps |
| Las fallas que suben | D §2.1: `Fecha`, `Origen`, `Tipo` y `Mensaje` | S §2.6: errores como códigos, sin contenido |
| El reporte con la app cerrada | D §2.1: el trabajo de fondo lo manda una vez por día | S §2.5: la credencial del teléfono sólo sube a la bandeja. Ninguna voz dice con qué credencial va el reporte |
| El texto de un ajuste fijo | C-9: «Lo fijó el administrador: <motivo>» | S §2.3: «lo fijó la organización» y la fecha de la configuración, sin quién |

## 8. Diseño de la prueba en un teléfono

La trae la voz D (§2.5). No se corrió: en este tramo no se usan teléfonos.
- **Qué mide:** el tiempo desde que el administrador asigna un plan en el panel hasta que el panel ve el acuse con «listo sin señal»; que se trabaje sin señal y la oficina reciba los datos al volver.
- **Equipos:** un Android y un iPhone físicos, con el receptor de prueba; sin emulador, porque el trabajo de fondo y el ahorro de batería son la variable.
- **Casos:** app abierta; en segundo plano; cerrada por el usuario; ahorro de batería encendido; permiso de notificaciones negado; mapa de 1 GB sólo con wifi y el teléfono con datos móviles; modo avión después del acuse, con foto y audio, y vuelta a la red; devolución con 2 pendientes.
- **Medidas:** tiempo hasta el acuse en 5 repeticiones por caso (mediana y máximo), si apareció el aviso, el estado del panel en cada paso y el comprobante final; en la devolución, que el panel muestre los 2 pendientes y no se pierda ninguna fila.
- **Criterio:** no se fija de antemano un tiempo máximo; la primera corrida da la medida y su rango.

## 9. Lo que no se miró

- **Normas de los routers:** el texto del Broadband Forum para TR-069 (pidió verificación de navegador), la página de QACafe, la sección de control de acceso de TR-369 (leído un sexto de la página) y sus eventos `Boot!` y `Periodic!` (C §3, D §3, S §3).
- **Chrome:** el comportamiento sin conexión y el ícono de «administrado por tu organización» (C §3).
- **iOS:** qué ve la persona en un ajuste gestionado, la clave `com.apple.feedback.managed`, Keychain y Secure Enclave para la credencial (C §3, S §3).
- **Android:** el campo de configuración gestionada en la API de gestión, y cómo autentican el canal Android e iOS (C §3, S §3).
- **Intune:** dos políticas de configuración que chocan en la misma app, el comportamiento sin conexión, la página de inventario, sus filtros, el modo de equipo compartido y la página de retiro (C §3, D §3, S §3).
- **Consola de Google:** la lista de equipos móviles y su auditoría (D §3, S §3).
- **ODK:** usuarios de app y si Collect vuelve a bajar ajustes tras el QR; último uso y auditoría en Central; qué pasa con lo no enviado al revocar; KoboCollect (C §3, D §3, S §3).
- **Otros:** Survey123 y ArcGIS Field Maps (no se buscaron); la página de CommCare sobre el origen de la versión; el intervalo de Firebase; el push con la app cerrada en iOS y Android (D §3, C-46).
- **Lo legal:** reglamentación de la Ley 25.326, proyecto de reforma y normas laborales; ninguna lectura de un abogado (S §3).
- **Pruebas:** ninguna se corrió. El validador de esquema y la resolución de precedencia quedan propuestos como funciones puras con su prueba (S §3).

## 10. Fuentes web

| Id | Enlace | Voz |
|---|---|---|
| W1 | https://techdocs.audiocodes.com/multi-service-business-routers/mp-5xx/user-manual/version-720/Content/UM/TR-069.htm | C |
| W2 | https://www.iol.unh.edu/services/testing/hnc/knowledgebase/TR-069_Crash_Course.pdf | C |
| W3 | https://usp.technology/specification/index.html | C, D |
| W4 | https://klab-ambiorix.github.io/libamxa/md_doc_acl.html | C |
| W5 | https://www.chromium.org/administrators/linux-quick-start/ | C |
| W6 | https://chromium.googlesource.com/chromium/src/+/HEAD/docs/enterprise/policy_design.md | C |
| W7 | https://support.google.com/chrome/a/answer/9037717 | C, S |
| W8 | https://developer.android.com/work/managed-configurations | C |
| W9 | https://www.appconfig.org/ios.html | C |
| W10 | https://developer.apple.com/documentation/devicemanagement/configuring-managed-apps-and-extensions | C |
| W11 | https://learn.microsoft.com/en-us/intune/intune-service/apps/app-configuration-policies-overview | C |
| W12 | https://docs.getodk.org/collect-settings/ | C, D |
| W13 | https://docs.getodk.org/collect-import-export/ | C |
| W14 | https://firebase.google.com/docs/remote-config | C |
| W15 | https://firebase.google.com/docs/remote-config/loading | C |
| W16 | https://developers.google.com/android/management/reference/rest/v1/enterprises.devices | D |
| W17 | https://developers.google.com/android/management/reference/rest/v1/enterprises.policies | D |
| W18 | https://learn.microsoft.com/en-us/intune/user-help/enrollment/data-visibility | D, S |
| W19 | https://learn.microsoft.com/en-us/intune/intune-service/remote-actions/bulk-device-actions | D |
| W20 | https://github.com/genieacs/genieacs-gui/wiki/Presets-Tab | D |
| W21 | https://docs.genieacs.com/en/latest/provisions.html | D |
| W22 | https://dimagi.atlassian.net/wiki/spaces/commcarepublic/pages/2143945944/Manage+Deployment+Reports | D |
| W23 | https://docs.getodk.org/central-users/ | D, S |
| W24 | https://support.kobotoolbox.org/form_meta.html | D |
| W25 | https://doc.arcgis.com/en/workforce/android-phone/help/complete-your-first-assignment.htm | D |
| W26 | https://learn.microsoft.com/en-us/intune/intune-service/configuration/device-profile-troubleshoot | S |
| W27 | https://knowledge.workspace.google.com/admin/users/advanced/customize-service-settings-using-configuration-groups | S |
| W28 | https://support.google.com/chrome/a/answer/13264197 | S |
| W29 | https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/role-based-access-control | S |
| W30 | https://learn.microsoft.com/en-us/intune/intune-service/remote-actions/devices-wipe | S |
| W31 | https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/monitor-audit-logs | S |
| W32 | https://theupdateframework.github.io/specification/latest/ | S |
| W33 | https://developer.android.com/privacy-and-security/keystore | S |
| W34 | http://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm | S (oficial) |
