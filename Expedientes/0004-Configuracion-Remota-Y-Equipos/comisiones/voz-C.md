# Voz C · Configuración remota con bloqueo

Frente C del expediente 0004 (README §5). Las palabras (ajuste fijo, ajuste sugerido, configuración del administrador y del usuario, contenedor, contenido, K1, K2, K3) son las del README §1. Las páginas web se abrieron el 2026-12-23. El código de UICascaron se cita con la ruta relativa al repositorio, en su rama principal. El de ODK Collect, de la rama `master` de `github.com/getodk/collect`, leída el mismo día.

## Índice

1. [Qué encontré](#1-qué-encontré)
   - 1.1 Qué hay hoy en UICascaron
   - 1.2 TR-069 y TR-369 (routers)
   - 1.3 Políticas de Chrome
   - 1.4 Android Enterprise: configuraciones gestionadas
   - 1.5 iOS: configuración de apps gestionadas
   - 1.6 Intune: políticas de configuración de apps
   - 1.7 ODK Collect y ODK Central: ajustes protegidos y QR
   - 1.8 Firebase Remote Config, como contraste
   - 1.9 Tabla comparativa
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)

## 1. Qué encontré

### 1.1 Qué hay hoy en UICascaron

1. La configuración del contenedor se fija al compilar, con propiedades `-p:Fc…` que quedan como atributos del ensamblado. No baja del servidor. Fuente: `Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs:6-11` (comentario) y `:75-77` (lectura de `AssemblyMetadataAttribute`). Fija el canal, las direcciones del canal y del receptor, el `keyId` y las piezas de ingreso y desbloqueo (`:16-32`).
2. La tabla local `configuracion` sólo guarda pares de texto `Clave`/`Valor`, sin columna de origen (administrador o usuario), de modo (fijo o sugerido) ni de versión. Fuente: `Demo/src/UICascaron.Shell/Data/Tablas.cs:101-106` y `Demo/src/UICascaron.Shell/Data/ContextoDelCascaron.cs:48-50`.
3. Leer y escribir son por clave. La escritura agrega la fila o le pisa el valor, sin mirar quién escribe. Fuente: `Demo/src/UICascaron.Shell/Data/DbSqlite.cs:281-298`.
4. Hoy esa tabla guarda estado interno del contenedor, no ajustes: el id de instalación (`Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs:14,20-24`, clave `instalacion.id`), el estado de la sesión (`Demo/src/UICascaron.Shell/Auth/SesionDelUsuario.cs:484-486,688-689,802-810`), las fotos nombradas (`Demo/src/UICascaron.Shell/Bridge/DespachadorDelPuente.cs:276-278`) y la captura pendiente (`Demo/src/UICascaron.Shell/Catalogo/CamaraDelCascaron.cs:77,167`).
5. El puente no tiene ninguna capacidad para leer o cambiar ajustes. El catálogo trae `device.info`, `network.status`, `auth.session` y `camera.capture` (`Demo/src/UICascaron.Core/Contracts/Puente/CatalogoDeCapacidades.cs:38,42,58,68`), y el despachador atiende `bridge.*`, `documents.*`, `encuestas.*`, `diagnostics.*` y `outbox.status` (`Demo/src/UICascaron.Shell/Bridge/DespachadorDelPuente.cs:172-253`). `sync.setAutomatic` todavía es una propuesta (`Expedientes/0003-Sincronizacion-Resiliente/Propuesta.md:67`, en el repositorio de la documentación).
6. La bajada nativa ya existe y trae conjuntos versionados: `GET referencias/{conjunto}` → `{ version, datos }`, con token si hay sesión. Fuente: `Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:102-123`.
7. El catálogo ya sigue una regla útil para las claves de ajustes: el id de cada capacidad «Estable […] No se reutiliza», con versión propia (`Demo/src/UICascaron.Core/Contracts/Puente/CatalogoDeCapacidades.cs:8-9`).
8. El contenido que se baja viaja con un índice firmado con ECDSA P-256 y con vencimiento (`01-Actualizacion-Sin-Tienda.md:36`). La configuración del administrador todavía no tiene un canal así (la autenticidad es del frente S).

### 1.2 TR-069 y TR-369 (routers)

9. En TR-069, el servidor del proveedor (ACS) lee y escribe parámetros del router: «TR-069 defines a generic mechanism by which an ACS can read or write parameters to configure a CPE». El router abre la sesión: «A CPE must call this method to initiate a transaction sequence whenever a connection to an ACS is established» (Inform). Si la sesión falla: «The CPE retries a failed session after waiting for an interval of time specified by the TR-069 protocol». Fuente (manual de un fabricante): https://techdocs.audiocodes.com/multi-service-business-routers/mp-5xx/user-manual/version-720/Content/UM/TR-069.htm
10. «Every parameter in CWMP has two XML attributes, Notification and Access List». Con Notification activa, el router avisa del cambio enseguida, y con la pasiva, en el próximo contacto: «Active – CPE must start a session and inform the ACS of a value change as soon as it occurs»; «Passive – CPE must inform the ACS of a value change when it next contacts it». Fuente: curso de UNH-IOL, láminas 31 y 32, https://www.iol.unh.edu/services/testing/hnc/knowledgebase/TR-069_Crash_Course.pdf
11. Un cambio puede aplicarse enseguida o quedar pendiente: «A Status of "0" means the changes have already been immediately applied. A Status of "1" means they will be applied later, possibly after a reboot» (misma fuente, lámina 30).
12. El bloqueo de los routers está en la Access List: con el valor «Subscriber», la persona puede escribir el parámetro desde la red de la casa; con la lista vacía, sólo lo escribe el ACS. **[SIN VERIFICAR]**: lo vi sólo en los resúmenes de búsqueda (QACafe y un manual de Cisco BAC). La página de QACafe y la norma del Broadband Forum pidieron una verificación de navegador.
13. En TR-369 (USP) hay varios controladores para un mismo equipo, y cada uno tiene su rol: «A Role refers to the set of permissions (i.e., an access control list) that a Controller is granted by an Agent» (§1.4). Un controlador puede ser la cara de una app del usuario: «A Controller usually acts as an interface to a user application or policy engine» (§2.1.2). El modelo de datos tiene versión: «The Device:2 Data Model» (§2.4). Fuente: https://usp.technology/specification/index.html
14. Los permisos van por ruta, con letras r, w, x y n, y un orden: «A higher `Order` means the permissions of overlapping `Targets` will be overridden». Fuente: una implementación, https://klab-ambiorix.github.io/libamxa/md_doc_acl.html. **[SIN VERIFICAR] en la norma**: no llegué a leer esa sección (ver §3).

### 1.3 Políticas de Chrome

15. Hay dos niveles: «one set that is required and mandated by an administrator» y «one set that is recommended for users but not required». Los archivos obligatorios «get higher priority». Fuente: https://www.chromium.org/administrators/linux-quick-start/
16. La recomendada es un valor inicial: «Recommended policies mean the admin only sets the initial value of the policy, but allows users to modify them later». Y sólo sirve si hay dónde cambiarla: «make sure the user can actually modify that settings. (e.g. Having a UI or an extension API)». Fuente: https://chromium.googlesource.com/chromium/src/+/HEAD/docs/enterprise/policy_design.md
17. Cómo se ve bloqueado: «please make sure the UI is disabled when the policy is set» […] «with a proper message or UI element which tells end users that the option is controlled by their administrator». Además: «There might be multiple UI entries, make sure all of them are covered» (misma fuente).
18. La compatibilidad del esquema: «The old policy will be deprecated in this case. However, for the sake of backward compatibility, we still need to support the old one» (misma fuente).
19. La obligatoria le gana a la recomendada: «a mandatory policy still overrides a recommended policy». Entre fuentes, el orden por defecto es: «Platform policies», «Machine cloud policies», «OS-user policies», «Cloud-user policies». Fuente: https://support.google.com/chrome/a/answer/9037717
20. Sin conexión, Chrome aplica la última política que guardó. **[SIN VERIFICAR]**: no abrí una fuente que lo diga.

### 1.4 Android Enterprise: configuraciones gestionadas

Fuente de 21 a 27: https://developer.android.com/work/managed-configurations

21. «Managed configurations, previously known as application restrictions, allow the organization's IT admin to remotely specify settings for apps.» Un ejemplo de la página: «Configure whether an app is allowed to sync content via cellular, or just by Wi-Fi».
22. La app declara su esquema en `app_restrictions.xml`, y la consola se arma con él: «an EMM will typically use the managed configuration schema to generate a remote console for IT admins». Tipos: `bool`, `string`, `integer`, `choice`, `multi-select`, `hidden` y `bundle_array`. Para `hidden`: «shouldn't be presented to the user in the UI». Cada clave es única y no se traduce: «each configuration must have a unique key string».
23. Llega por otra app del equipo: «The managed configurations provider is another app running on the same device». Puede cambiar en cualquier momento: «at any time, even when the app is not running».
24. La app lee al arrancar o volver al frente, y escucha los cambios: «use the `RestrictionsManager` object to check the current managed configurations» y «Listen for the `ACTION_APPLICATION_RESTRICTIONS_CHANGED` intent». Ese aviso llega sólo a los receptores registrados en ejecución.
25. El valor por defecto es de la app: «you *cannot* assume that a configuration will be present in the bundle just because you defined a default value». La lectura es local: «requires reading from data storage», o sea que funciona sin conexión con lo último recibido.
26. El bloqueo lo hace la app, no el sistema: «It is up to your app to take appropriate action» y, en el ejemplo, «show appropriate notices to user». No hay un modo fijo o sugerido por clave.
27. La app responde a la consola: «keyed app states […] can act as confirmation that your app set managed configurations successfully or it can include an error message».

### 1.5 iOS: configuración de apps gestionadas

28. Vía vieja: el MDM escribe un diccionario en `NSUserDefaults`, bajo la clave `com.apple.configuration.managed`, y la app lo lee. «only this EMM server can write to the managed configurations section of the application», pero iOS «does not provide encryption of these configuration values», así que «Sensitive information such as passwords or certificates should not be sent». El esquema de claves es un XML: «a standard scheme to document the accepted configs and values». Fuente: https://www.appconfig.org/ios.html
29. Vía declarativa: `AppManaged` con `AppConfig` (datos de hasta 1 MB, y secretos aparte: contraseñas, identidades y certificados). El equipo verifica la firma de código de la app antes de entregarla: «The device provides declarative app configuration only to apps with verified code signatures». Las dos vías conviven, y la nueva prevalece: «the framework configuration takes precedence». Fuente: https://developer.apple.com/documentation/devicemanagement/configuring-managed-apps-and-extensions
30. Que la persona no pueda cambiar esos valores en la app, y qué ve si están bloqueados: **[SIN VERIFICAR]**. Ninguna de las dos páginas lo dice.

### 1.6 Intune: políticas de configuración de apps

Fuente de 31 a 35: https://learn.microsoft.com/en-us/intune/intune-service/apps/app-configuration-policies-overview

31. Hay dos canales: «Managed devices», por el canal del sistema operativo (configuraciones gestionadas de Android y configuración gestionada de iOS), y «Managed apps», con el SDK de Intune, que «does not require the device to be enrolled».
32. El esquema lo pone el desarrollador: «The available configuration parameters and the implementation of the configuration parameters are decided by the developers of the application».
33. Fijo o sugerido, por ajuste y según la app: «with Outlook for iOS and Android, the Focused Inbox app configuration setting will respect the user setting, allowing the user to override admin intent. Other settings may let you control whether a user can or cannot change the setting». En el registro de ejemplo de la página aparece una clave compañera: `com.microsoft.outlook.Mail.NotificationsEnabled.UserChangeAllowed` = `false`.
34. Asignación: a grupos incluidos y excluidos, con los integrados «All Users», «All Devices» y «All Users + All Devices», y con filtros.
35. Frecuencia: «check in with an interval of 30 minutes» con una política de protección de apps, y si no, «720 minutes». La consola muestra el estado por equipo: «display all the assigned policies and their state».

### 1.7 ODK Collect y ODK Central: ajustes protegidos y QR

36. «Protected settings are useful when you would like to limit the options available to enumerators»; «You can password protect the protected settings, so enumerators cannot adjust settings or access restricted features». Fuente: https://docs.getodk.org/collect-settings/
37. ODK esconde, no muestra bloqueado: «To hide features, uncheck them»; «If a password is set, when settings are opened, the Protected section will only contain Unlock protected settings» (misma fuente).
38. El QR es un JSON con «unprotected ("general") and protected ("admin") settings» y el proyecto. Va comprimido con zlib, no cifrado: «Settings QR codes contain the admin and server passwords in plain text». Fuente: https://docs.getodk.org/collect-import-export/
39. El QR es una foto completa: «When a code is scanned in, settings not explicitly included in the code are reset to their default values». Lo da el servidor: «Settings QR codes can be provided by servers (like ODK Central)», y «When using Central App Users, settings QR codes are used as passwordless authentication» (misma fuente).
40. En el código: la clave `admin_pw` (`settings/src/main/java/org/odk/collect/settings/keys/ProtectedProjectKeys.kt:4`), la lista de claves protegidas (`:47`), y la contraseña leída como texto de los ajustes protegidos (`collect_app/src/main/java/org/odk/collect/android/utilities/AdminPasswordProvider.java:14-20`). Al importar, se valida el JSON entero, y si no vale, `INVALID_SETTINGS` (`settings/src/main/java/org/odk/collect/settings/importing/SettingsImporter.kt:25-26`). Después, `general` va a los ajustes no protegidos (`:49`) y `admin` a los protegidos (`:52`), y se migran las claves viejas y se cargan los valores por defecto (`:69-72`).
41. Borrar los datos de la app saca la contraseña y vuelve todo a los valores por defecto. **[SIN VERIFICAR]**: lo vi sólo en el resumen de búsqueda de un hilo del foro de ODK.

### 1.8 Firebase Remote Config, como contraste

42. Cambia la app sin publicar una versión: «change the behavior and appearance of your client app or server […] without requiring users to download an app update». Fuente: https://firebase.google.com/docs/remote-config
43. No sirve para bloquear ni para secretos: «Don't store confidential data in Remote Config parameter keys or parameter values»; «Don't use Remote Config to make app updates that should require a user's authorization»; «end users can access any default or fetched Remote Config parameter» (misma fuente).
44. Elige por segmentos: «by app version, language», y con condiciones que pisan el valor por defecto de la app (misma fuente).
45. Sin conexión: «Don't rely on network connectivity to obtain Remote Config values»; los valores por defecto en la app, y al activar, «applies any values you've downloaded from the server in a previous session». Hay tres estrategias de carga, entre ellas «Load new values for next startup». Fuente: https://firebase.google.com/docs/remote-config/loading
46. En las dos páginas que abrí no hay idea de ajuste fijo o sugerido ni de configuración del usuario: el valor remoto reemplaza al de la app. El intervalo mínimo de 12 horas para pedir valores: **[SIN VERIFICAR]**.

### 1.9 Tabla comparativa

| Sistema | Qué se fija | Quién | Cómo llega | Cómo se ve bloqueado | Sin conexión | Versionado del esquema |
|---|---|---|---|---|---|---|
| TR-069 | Parámetros del modelo de datos (af. 9-10) | El proveedor, desde el ACS | Sesión que abre el router (Inform) y reintentos (af. 9) | Access List sin «Subscriber» [SIN VERIFICAR] (af. 12) | Aplicado o pendiente hasta reiniciar (af. 11); lo demás [SIN VERIFICAR] | Modelo de datos con versión (af. 13) |
| TR-369 | Igual, con permisos r, w, x y n por ruta (af. 14) | Varios controladores, cada uno con su rol (af. 13) | Mensajes USP | Rol sin escritura [norma SIN VERIFICAR] | [SIN VERIFICAR] | `Device:2` (af. 13) |
| Chrome | Políticas obligatorias o recomendadas (af. 15) | Administrador | Plataforma o nube, con orden de precedencia (af. 19) | Control deshabilitado con mensaje (af. 17) | [SIN VERIFICAR] (af. 20) | Las viejas se mantienen al deprecarlas (af. 18) |
| Android Enterprise | Claves que declara la app (af. 22) | Administrador, por la consola del EMM | App del EMM en el equipo (af. 23) | Lo decide la app (af. 26) | Lectura local (af. 25) | `app_restrictions.xml` publicado con la app |
| iOS | Diccionario de la app, o datos y secretos (af. 28-29) | Administrador, por el MDM | MDM: vía vieja o declarativa (af. 29) | [SIN VERIFICAR] (af. 30) | [SIN VERIFICAR] | XML de AppConfig; conviven las dos vías (af. 28-29) |
| Intune | Claves de la app, por canal de equipo o de app (af. 31) | Administrador, por grupos y filtros (af. 34) | Consulta cada 30 o 720 min (af. 35) | Por ajuste, si la app lo soporta (`…UserChangeAllowed`) (af. 33) | [SIN VERIFICAR] | Lo define el desarrollador (af. 32) |
| ODK Collect | Ajustes generales y protegidos (af. 38) | Quien tiene la contraseña de administrador, o el QR de Central (af. 36, 39) | QR escaneado: foto completa (af. 39) | Se esconde (af. 37) | Todo local | Migración de claves al importar (af. 40) |
| Firebase Remote Config | Parámetros, con condiciones (af. 44) | El equipo de la app | Pedido y activación (af. 45) | No hay (af. 46) | Valores por defecto y los de la sesión anterior (af. 45) | Por versión de la app (af. 44) |
| UICascaron hoy | Sólo al compilar (af. 1) | Quien compila | No baja (af. 1) | No hay (af. 5) | No aplica | No hay (af. 2) |

## 2. Qué conviene tomar para UICascaron

**Lo que confirma la industria de lo que ya decidió el PO** (README §3; no se reabre):
- **Dos capas, con fijo y sugerido.** Es el par obligatorio y recomendado de Chrome (af. 15-16) y la clave compañera `UserChangeAllowed` de Intune (af. 33). Android e iOS no lo traen de fábrica, porque lo resuelve la app (af. 26, 30): el framework tiene que hacerlo él.
- **Sin señal, la última configuración recibida.** Así hacen Android (af. 25) y Firebase (af. 45).
- **El tema, que el administrador no fija.** Tiene un antecedente: Intune deja que cada app decida qué ajustes respetan la elección del usuario (af. 33). Observación: ningún sistema que miré tiene una lista de ajustes que no se pueden fijar, así que el esquema tiene que declararlo.
- **`sync.setAutomatic` devuelve un error con el motivo.** Observación: Chrome deshabilita el control *antes* de que la persona lo toque (af. 17). Con el error solo, el contenido se entera del bloqueo tarde, así que hace falta además una lectura que diga «fijo» y el motivo (C-4).

**El contrato mínimo de las dos capas.** Cada fila lleva su clase de decisión.

| # | Qué | Propuesta | Clase |
|---|---|---|---|
| C-1 | **Esquema de cada ajuste**, declarado por la app, como `app_restrictions.xml` o el XML de AppConfig (af. 22, 28) | `clave` estable que no se reutiliza (como el catálogo, af. 7); `tipo` (`bool`, `entero` con mín. y máx., `texto`, `eleccion`, `multieleccion`; los tipos de Android, af. 22); `porDefecto` (vive en la app, af. 25); `fijable` (sí o no: el tema dice «no»); `quienPuedeFijar` (rol; los roles los define el frente S); `titulo`, `descripcion`; `desde` (versión del esquema en que nace) y `retirada` (se sigue aceptando, af. 18) | K2 |
| C-2 | **Valor del administrador** | `{ clave, valor, modo: "fijo" \| "sugerido", motivo, origen }`, con `origen` = el perfil o la etiqueta que lo trajo (el frente D) | K2 |
| C-3 | **Resolución en el teléfono** | Fijo del administrador > elección del usuario > sugerido del administrador > valor por defecto de la app. La hace el **contenedor**, no el contenido, porque el trabajo de fondo del envío con la app cerrada corre sin el contenido (`Propuesta.md` §3.1) | K2 |
| C-4 | **Lectura por el puente** | Una capacidad nueva en el catálogo, con versión propia: `config.get { claves? }` → `{ version, ajustes: [{ clave, valor, origen: "fijo" \| "sugerido" \| "usuario" \| "app", motivo? }] }`; `config.set { clave, valor }` → el valor, o el error `AjusteFijo` con el motivo; evento `config.changed { version, claves }`. `sync.setAutomatic` usa la misma regla | K2 |
| C-5 | **Cómo baja** | Como un conjunto más de la bajada que ya existe (`referencias/configuracion` → `{ version, datos }`, af. 6), dentro de «Sincronizar» (tramo 1). Trae la capa completa del administrador para este equipo (como el QR de ODK, af. 39), pero una clave que falta sólo saca el valor del administrador: **no** borra la elección del usuario, a diferencia de ODK. Se aplica toda junta o nada, y se guarda con su versión y la hora del servidor | K2 |
| C-6 | **Qué hace con lo que no entiende** | Una clave desconocida (de un esquema más nuevo) se ignora y se informa. Un valor inválido se rechaza sólo en esa clave, y las demás se aplican. La validación del JSON entero, como ODK (af. 40), es sólo para el formato | K2 |
| C-7 | **Acuse a la oficina** | Después de aplicar, el teléfono informa la versión aplicada y las claves rechazadas, como los «keyed app states» (af. 27). Se informa con la sincronización siguiente. La vista del panel es del frente D | K2 |
| C-8 | **Dónde se guarda** | En una tabla aparte de `configuracion`, que hoy es estado interno (af. 4): `ajustes` con `clave`, `capa` (administrador o usuario), `valor` (JSON), `modo`, `motivo`, `version` y `recibidoEn` | K2 |
| C-9 | **Cómo se ve un ajuste fijo** | Se muestra, no se esconde (README §1, ya decidido; ODK esconde, af. 37). Control deshabilitado, un candado y «Lo fijó el administrador: <motivo>», en **todos** los lugares donde aparezca el ajuste (af. 17). El sugerido se ve normal, con la marca «sugerido por el administrador» | K2 |
| C-10 | **Nada secreto en la configuración** | Ni claves ni contraseñas en los ajustes (af. 28, 38, 43). La credencial del teléfono va por su propio camino (frente S). Si un día el alta se hace por QR, el QR lleva un código de un solo uso, no la credencial (ODK la lleva en claro, af. 38) | K2 |
| C-11 | **Autenticidad** | La configuración baja por el canal autenticado y, si el frente S lo pide, firmada como el índice del contenido (af. 8). Se rechaza entera si no pasa | K2, con el frente S |
| C-12 | **Un sugerido nuevo, ¿pisa la elección del usuario?** | Propuesta: no. El sugerido es sólo el valor inicial (af. 16) y vale mientras la persona no eligió. Si el administrador quiere imponer un valor, lo fija | K3 |
| C-13 | **Los ajustes de la primera versión** | Propuesta: la sincronización automática (`apagada`, `wifi`, `wifiYDatos`), el envío con la app cerrada (encendido o apagado, y con qué red), los umbrales de aviso (`Propuesta.md` K3 11) y el tema inicial (sugerido, nunca fijo) | K3 |

**Pieza que se enciende o se apaga** (criterio del README §3):
- *Problema:* que el administrador configure muchos teléfonos sin tocarlos y que la persona no cambie lo que no debe.
- *Activación:* la app declara su esquema y el panel publica el conjunto `configuracion`.
- *Costo:* mediano. La bajada ya existe (af. 6); lo nuevo es el esquema, la tabla, la resolución, la capacidad del puente y la pantalla del bloqueo.
- *Si se descarta:* los ajustes quedan fijados al compilar (af. 1) o los elige cada persona.

## 3. Lo que no pude mirar

- **La norma de TR-069 del Broadband Forum** (el PDF pidió una verificación de navegador) y la página de QACafe: el significado de la Access List «Subscriber» quedó [SIN VERIFICAR] (af. 12). Para lo demás de TR-069 usé un manual de fabricante y un curso de un laboratorio de pruebas, no la norma.
- **La sección de control de acceso de TR-369**: la especificación es una sola página de unos 640 mil caracteres, y leí sólo los primeros 100 mil. El orden de los permisos sale de una implementación (af. 14).
- **Chrome sin conexión y el ícono de «administrado por tu organización»**: no abrí una fuente.
- **iOS**: qué ve la persona en un ajuste gestionado (af. 30) y la clave de respuesta `com.apple.feedback.managed` (sólo la vi en resúmenes de búsqueda).
- **Intune**: cómo resuelve dos políticas de configuración que chocan en la misma app (es del frente S); el comportamiento sin conexión.
- **La documentación de ODK Central** sobre los usuarios de app y si Collect vuelve a bajar los ajustes del servidor después del QR; KoboCollect.
- **La API de Android Management** (el campo de configuración gestionada en la política), y el intervalo de Firebase (af. 46).
