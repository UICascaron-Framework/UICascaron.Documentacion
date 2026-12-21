# Voz B · La resiliencia de la red en el teléfono (Android y .NET MAUI)

Frente B del expediente 0003. Las rutas de código son relativas al repositorio `UICascaron`. «Cuenta» quiere decir un
cálculo propio hecho con datos citados; no es una medición.

## Índice

1. [Qué encontré](#1-qué-encontré)
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)
4. [Diseño de la prueba de la fase siguiente](#4-diseño-de-la-prueba-de-la-fase-siguiente)

Fuentes abiertas (se citan por su letra):

- [M1] .NET, «HttpClient guidelines»: https://learn.microsoft.com/en-us/dotnet/fundamentals/networking/http/httpclient-guidelines
- [M2] .NET para Android, clase `AndroidMessageHandler`: https://learn.microsoft.com/en-us/dotnet/api/xamarin.android.net.androidmessagehandler
- [M3] .NET para Android, propiedades de compilación: https://learn.microsoft.com/en-us/dotnet/android/building-apps/build-properties
- [M4] NuGet `Xamarin.AndroidX.Work.Runtime`: https://www.nuget.org/packages/Xamarin.AndroidX.Work.Runtime
- [A1] Android, Doze y App Standby: https://developer.android.com/training/monitoring-device-state/doze-standby
- [A2] Android, tipos de servicio en primer plano: https://developer.android.com/develop/background-work/services/fgs/service-types
- [A3] Android, opciones para transferir datos en segundo plano: https://developer.android.com/develop/background-work/background-tasks/data-transfer-options
- [A4] Android 15, cambios de comportamiento: https://developer.android.com/about/versions/15/behavior-changes-15
- [A5] WorkManager, definir el trabajo: https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work
- [A6] AOSP, módulo DNS Resolver: https://source.android.com/docs/core/ota/modular-system/dns-resolver
- [A7] AOSP, `resolv.h` de netd: https://android.googlesource.com/platform/system/netd/+/49a16134f2ce8ac573d3967c868aade1a2e85c5a/resolv/include/netd_resolv/resolv.h
- [A8] Android Emulator, consola: https://developer.android.com/studio/run/emulator-console

## 1. Qué encontré

### 1.1 El cambio de red y el DNS: tres capas

**Sistema (Android)**

1. Android resuelve nombres en un módulo del sistema que «implements sending and receiving DNS queries and caching the
   results» [A6]. La caché es **por red**: la cabecera de netd declara «Flush the cache associated with a certain
   network», «Delete the cache associated with a certain network» y «Set name servers for a network» [A7]. Al pasar de
   wifi a datos, las consultas van a los servidores y a la caché de la red nueva.
2. Si el sistema vacía la caché de una red cuando deja de ser la red por defecto, y cuánto tarda el DNS del operador o
   el DNS privado en contestar: **[SIN VERIFICAR]**. No encontré documentación oficial que lo diga.
3. Para lo que el PO describe («cambia de red, pero el DNS tarda en actualizarse») hay tres causas posibles, y cada una
   se corrige distinto. (a) Conexiones abiertas por la red vieja, que siguen en el pool del cliente y fallan o se
   cuelgan hasta el timeout. (b) Una resolución lenta en la red nueva. (c) Un cliente que guarda la IP más allá del TTL.
   La (c) está documentada para .NET (punto 4). La (a) y la (b) son hipótesis **[SIN VERIFICAR]**: la prueba de §4 las
   separa.

**Cliente HTTP del contenedor (.NET)**

4. «HttpClient only resolves DNS entries when a connection is created. It doesn't track any time to live (TTL)
   durations specified by the DNS server»; para eso se limita la vida de la conexión con `PooledConnectionLifetime`,
   «so that DNS lookup is repeated when the connection is replaced» [M1]. El ejemplo usa 15 minutos, «chosen
   arbitrarily»; la recomendación dice «such as 2 minutes, depending on expected DNS changes» [M1].
5. `PooledConnectionLifetime` es una propiedad de `SocketsHttpHandler` [M1]. `AndroidMessageHandler` es «A custom
   implementation of HttpMessageHandler which internally uses HttpURLConnection», y entre sus propiedades no hay vida de
   conexión: tiene `ConnectTimeout` y `ReadTimeout`, las dos de 24 horas por defecto [M2].
6. El framework crea todos los `HttpClient` del receptor y del canal sobre `HttpClientHandler`
   (`Demo/src/UICascaron.Shell/FabricaHttp.cs:23-35`). Según su comentario, en Android ese manejador es
   `AndroidMessageHandler` (`FabricaHttp.cs:15-16`). En la documentación oficial no encontré cuál es el manejador por
   defecto: [M3] sólo dice que `AndroidHttpClientHandlerType` «is not supported in .NET 11 [...] use
   `UseNativeHttpHandler` instead», sin dar su valor por defecto **[SIN VERIFICAR]**. Si el comentario está bien,
   `PooledConnectionLifetime` **no se aplica hoy** al contenedor en Android.
7. Sobre `ReadTimeout`, [M2] dice: «Since there's no way for the handler to access Timeout directly, this property
   should be set by the calling party to the same desired value». El framework no fija `ReadTimeout` ni `ConnectTimeout`
   (`FabricaHttp.cs:23-35`). El único tope es el `Timeout` de 20 s del cliente del receptor
   (`Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:41`), el mismo para el JSON y para cada foto
   (`ClienteDelReceptor.cs:63-73`).
8. Cuenta: con los perfiles del emulador, la subida de «edge» es de 118,4 kbit/s y la de «umts» de 128 kbit/s [A8]. En
   20 s entran entre 296 y 320 KB. Si el `Timeout` del `HttpClient` cubre también el cuerpo del pedido **[SIN VERIFICAR,
   se mide en §4]**, una foto más grande no termina nunca de subir en esa red. La fila no va a carta muerta: reintenta
   cada vez más espaciado, hasta 10 min (`SincronizadorDelOutbox.cs:197`), y en una red lenta y estable no sale nunca.
9. El monitor de red escucha `Connectivity.ConnectivityChanged` (`Demo/src/UICascaron.Shell/Red/MonitorDeRed.cs:60`).
   Al cambiar de red invalida el chequeo anterior, «otra red: el chequeo anterior no vale» (`MonitorDeRed.cs:88`), y
   despierta su bucle (`MonitorDeRed.cs:93`). El chequeo es un `GET /salud` con un `HttpClient` propio
   (`MonitorDeRed.cs:23`) y un timeout de 3 s (`Demo/src/UICascaron.Core/Red/TransicionesDeRed.cs:59`). Si falla,
   reintenta a los 5, 10, 20, 40 y 60 s (`MonitorDeRed.cs:12`).
10. Cuenta, con el punto 9: si en la red nueva el DNS tarda más de 3 s, el primer chequeo falla y la app queda «sin
    servidor» aunque la red funcione. Cuando el DNS ya contesta, lo pendiente puede tardar hasta un paso del backoff en
    salir (hasta 60 s, más 3 s). Lo mismo pasa con un primer pedido que se cuelga por una conexión vieja (causa a).
11. El monitor no descarta las conexiones del pool de los clientes del receptor y del canal cuando cambia la red. Lo que
    sí hace es invalidar el chequeo (`MonitorDeRed.cs:82-93`), y el cliente del receptor reintenta cualquier falla de
    transporte (`ClienteDelReceptor.cs:95-98`).

**Webview**

12. Cómo resuelve nombres y reutiliza conexiones el webview (Chromium) al cambiar de red: **[SIN VERIFICAR]**.

### 1.2 Lo que el sincronizador ya hace

13. Cada envío lleva su clave en `Idempotency-Key` (`ClienteDelReceptor.cs:53`). Los 408, 429, 5xx y las fallas de
    transporte se reintentan; el resto de los errores es rechazo (`ClienteDelReceptor.cs:87-98`). El backoff va de 5 s
    a 10 min, sin límite de intentos (`SincronizadorDelOutbox.cs:29-31`, `:197`).
14. Sólo envía cuando el monitor confirma el servidor (`SincronizadorDelOutbox.cs:132`). Al volver el servidor sale
    enseguida, sin esperar el backoff de cada fila (`SincronizadorDelOutbox.cs:78-89`, `:134`). «Enviar ahora» y el
    bucle no mandan la misma fila en paralelo (`SincronizadorDelOutbox.cs:34-35`, `:128`).
15. Todo eso corre **sólo con el proceso vivo**: el bucle es un `Task.Run` dentro de la app
    (`SincronizadorDelOutbox.cs:92`, `:105-119`). En `Demo/` no hay WorkManager, servicio en primer plano ni permisos de
    segundo plano: los busqué en los `.cs`, `.csproj` y `.xml` y no hubo resultados.
16. El sincronizador está registrado como singleton, igual que el cliente del receptor y el monitor
    (`Demo/src/UICascaron.Shell/MauiProgram.cs:64`, `:84-85`). Un trabajo en segundo plano dentro del mismo proceso
    puede llamar a la misma pasada y queda bajo el mismo cerrojo.
17. La bajada ya tiene una pieza nativa: `BajarReferenciaAsync`, un `GET referencias/{conjunto}` por la misma cadena
    (`ClienteDelReceptor.cs:106-123`).

### 1.3 Enviar con la app cerrada o el teléfono bloqueado

18. En Doze el sistema «Suspends network access», «Ignores wake locks» y no deja correr `JobScheduler`; «`WorkManager`
    uses `JobScheduler` internally, so `WorkManager` tasks don't run». Las ventanas de mantenimiento se espacian con el
    tiempo [A1].
19. En App Standby, «If the device is idle for long periods of time, the system allows idle apps network access about
    once a day». Una app con un servicio en primer plano no cuenta como inactiva, pero [A1] advierte: «Don't start a
    foreground service just to prevent the system from determining that your app is idle».
20. Sobre la exención de batería, [A1] dice: «Google Play policies prohibit apps from requesting direct exemption from
    Power Management features [...] unless the core function of the app is adversely affected». La tabla de casos
    aceptables no incluye nada parecido a un instrumento de relevamiento.
21. WorkManager se recomienda «For scheduling tasks with duration less than 10 minutes that should execute when the app
    is not visible», por ejemplo «Downloading or uploading media while on the network» [A3]. «WorkManager is free to
    cancel and retry a job if necessary» [A3]. Para más de 10 minutos, el worker crea un servicio en primer plano y queda
    sujeto a sus restricciones [A3].
22. En WorkManager, la condición de red es `NetworkType`, «For example, Wi-Fi (`UNMETERED`)»; «In the event that a
    constraint becomes unmet while your work is running, WorkManager will stop your worker» y lo reintenta cuando se
    vuelve a cumplir. El trabajo periódico tiene un mínimo de 15 minutos. El reintento por defecto es «`EXPONENTIAL` with
    a delay of 30 seconds», con un mínimo de 10 s. El trabajo acelerado (`setExpedited`) depende de una cuota cuando la
    app está en segundo plano, y en primer plano no tiene límite [A5].
23. El trabajo de transferencia iniciado por el usuario conviene si «The user began the data transfer», hay que mostrar
    el progreso y una interrupción perjudica al usuario. Si no, se usa WorkManager [A3]. El permiso que pide y la versión
    mínima de Android: **[SIN VERIFICAR]**.
24. Un servicio `shortService` corre «about 3 minutes» y no necesita permiso propio del tipo [A2]. Es para cuando «The
    user initiates an action (like syncing data to the server) and you want to make sure the operation finishes even if
    the user immediately sends the app to the background» [A3].
25. Un servicio `dataSync` necesita `FOREGROUND_SERVICE_DATA_SYNC` y no tiene requisitos en tiempo de ejecución [A2].
    Desde Android 14 hay que declarar el tipo de cada servicio en el manifiesto y en la consola de Play [A2]. Con destino
    Android 15 «The system permits an app's `dataSync` services to run for a total of 6 hours in a 24-hour period»;
    después llama a `onTimeout`, y el plazo se renueva si el usuario trae la app al frente [A4]. Además, no se puede
    lanzar desde `BOOT_COMPLETED` [A2].
26. Desde .NET MAUI: el paquete `Xamarin.AndroidX.Work.Runtime` 2.12.0 «provides .NET for Android and MAUI bindings for
    the Java library `androidx.work:work-runtime`». Apunta a `net10.0-android36.0` y lo publica Microsoft [M4]. Cómo
    obtiene un worker los servicios de MAUI cuando el sistema levanta el proceso sin pantalla: **[SIN VERIFICAR]**.
27. Cuánta batería gasta cada camino: no encontré ninguna cifra oficial **[SIN VERIFICAR]**. Hay que medirlo.

### 1.4 El webview y lo nativo

28. El contenido se guarda en el teléfono, corre sin red y se sirve «desde un origen local»
    (`01-Actualizacion-Sin-Tienda.md:64`, `:78`). El contenido no habla con el servidor para guardar datos: encola por
    el puente, y la clase `Encolable` sale «cuando haya red y sesión» (`07-Red-Y-Autenticacion.md` §2.6, que cita
    `Demo/src/UICascaron.Core/Red/PoliticaDeAcciones.cs`). El problema de la otra app del PO (un webview que consume el
    servicio en vivo) ya está evitado en el diseño.
29. Una desactualización menor: `07-Red-Y-Autenticacion.md` §2.6 cita `SincronizadorDelOutbox.cs` L71–L85 y L23, que
    hoy son las líneas 74–89 y 29.

## 2. Qué conviene tomar para UICascaron

| # | Propuesta | Clase | Base |
|---|---|---|---|
| B1 | **Primero medir cuál de las causas ocurre** (conexión vieja, DNS lento, IP guardada) con la prueba de §4, antes de tocar el cliente | K1 | 3, 10 |
| B2 | Al recibir `ConnectivityChanged` con cambio de red, **recrear los clientes del receptor y del canal**, para que el próximo pedido abra una conexión nueva y resuelva de nuevo. Se queda `AndroidMessageHandler`, para no perder la configuración de red de Android (`FabricaHttp.cs:15-18`). Pasar a `SocketsHttpHandler` con `PooledConnectionLifetime` (1–2 min [M1]) es la alternativa; queda como opción si B1 muestra que recrear no alcanza, porque su efecto sobre la validación de certificados en Android está **[SIN VERIFICAR]** | K2 | 4–7, 11 |
| B3 | **Timeouts separados por clase de pedido.** El JSON sigue con 20 s. Los archivos no llevan un tope total fijo: `ConnectTimeout` corto (10–15 s) y `ReadTimeout` por inactividad, en `AndroidMessageHandler` [M2], o un tope calculado por tamaño. El video sigue a la subida reanudable del frente E. Las cifras salen de §4 | K2 (cifras K1) | 7, 8 |
| B4 | **Chequeo de salud después de un cambio de red:** separar «DNS lento» de «sin servidor». Por ejemplo, un primer reintento corto (2–3 s) antes de entrar en el backoff de 5→60 s. Así se baja el peor caso del punto 10 sin cargar al servidor | K2 | 9, 10 |
| B5 | **Envío con la app cerrada por WorkManager**, sin un servicio permanente. Un trabajo único se encola al guardar una fila y al pasar la app a segundo plano. Su condición de red sale del ajuste: «apagada», no se encola; «sólo con wifi», `UNMETERED`; «con wifi y datos», `CONNECTED`. Se suma un periódico de 15 min o más como respaldo. El worker llama a la misma pasada del singleton y devuelve «reintentar» si quedaron filas por la red. La idempotencia cubre un envío doble entre el worker y el bucle (13) | K2 | 15, 16, 21, 22, 26 |
| B6 | **«Sincronizar» manual:** con la app abierta, la pasada directa que ya existe. Si el usuario sale a mitad de camino, un trabajo acelerado (`setExpedited`, que se ejecuta como normal si se acaba la cuota) para terminarlo. `shortService` y el trabajo iniciado por el usuario quedan como alternativas si la prueba muestra cortes | K2 | 22–24 |
| B7 | **No usar un servicio `dataSync` para la bandeja.** Tiene un tope de 6 h cada 24 h en Android 15 y hay que declararlo en Play. Se reserva para una subida larga iniciada por el usuario, si el frente E no la parte en tramos de menos de 10 min | K2 | 21, 25 |
| B8 | **No pedir la exención de optimización de batería** (política de Play) | K2 | 20 |
| B9 | **¿El envío con la app cerrada justifica su gasto de batería, y la automática viene encendida y con qué red?** Propuesta: sí, por WorkManager (B5), con «sólo con wifi» sugerido. Sin respuesta por defecto | K3 | 18–22, 27 |
| B10 | **Toda la red de datos la hace el contenedor:** el contenido encola y lee estados y comprobantes por el puente. Esto ya es así (28). La bajada de formularios y configuración sigue el mismo camino que `BajarReferenciaAsync` (17) | K2 | 17, 28 |

## 3. Lo que no pude mirar

- Cuál es el manejador HTTP por defecto en .NET para Android, en la documentación oficial (punto 6).
- Cómo maneja el webview (Chromium) el DNS y las conexiones al cambiar de red (punto 12).
- Si Android vacía la caché DNS de una red cuando deja de ser la red por defecto, y cómo influye el DNS privado
  (punto 2).
- El permiso y la versión mínima del trabajo iniciado por el usuario (punto 23), y cómo se integra un worker con el
  contenedor de servicios de MAUI (punto 26).
- Cifras de batería (punto 27). Las restricciones de cada fabricante, más allá de Doze y App Standby.
- iOS: este frente quedó acotado a Android.
- El tamaño real de las fotos que genera el framework, para cerrar la cuenta del punto 8.

## 4. Diseño de la prueba de la fase siguiente

**Qué se prueba:** que lo encolado llegue al receptor completo y una sola vez cuando la red cambia, el DNS tarda o la
red es lenta, y separar las causas a, b y c del punto 3. Se cuenta lo que llega al receptor, no lo que dice la app
(`07-Red-Y-Autenticacion.md` §2.6, «Cómo se mide»).

**Preparación común**

- Un guion crea en el teléfono N = 20 filas con claves conocidas: 15 sin fotos y 5 con fotos de 300 KB, 1 MB y 3 MB.
  Esa lista de claves y fotos es la **verdad esperada**.
- Un nombre de receptor nuevo en cada corrida (un subdominio por corrida), para que ninguna caché tenga la respuesta y
  la prueba no pase por casualidad.
- Un resolvedor DNS propio con demora configurable D y respuesta conmutable entre dos IP (A y B), con TTL de 30 s. Hay
  dos instancias del receptor, A y B, que escriben en el mismo registro.
- Un registro de eventos del lado del que provoca los cambios, con la hora de cada cambio de red, la hora en que el DNS
  vuelve a contestar y los cambios de respuesta. Los relojes se sincronizan.

**Escenarios**

| Id | Escenario | Variable |
|---|---|---|
| E1 | Referencia: la red estable y el DNS sano | — |
| E2 | Se pasa de wifi a datos con un envío en curso | el momento del corte |
| E3 | DNS lento en la red nueva | D = 0, 2, 5, 15, 30 s |
| E4 | El DNS cambia de respuesta (A muere y pasa a B) | — (separa la causa a/c de la b) |
| E5 | Red lenta | `network speed edge`, `umts`; `network delay gprs` |
| E6 | Corte y vuelta de la red en medio de un PUT de foto | 3 cortes por corrida |
| E7 | App cerrada y teléfono bloqueado (cuando exista B5) | Doze forzado o no |

**En el emulador**

- Celular: `gsm data off|on`. Latencia y velocidad: `network delay …` y `network speed …`, que valen sólo para Ethernet
  y celular [A8]. Desde la versión 36.5 del emulador, el wifi va por netsim [A8].
- Wifi: apagarlo y prenderlo con `adb shell svc wifi disable|enable` **[SIN VERIFICAR]**.
- DNS: arrancar el emulador apuntando al resolvedor propio (opción `-dns-server`) **[SIN VERIFICAR]**, o demorar el
  UDP/53 en el anfitrión con `tc netem` **[SIN VERIFICAR]**.
- Doze: `adb shell dumpsys deviceidle force-idle` y `unforce`. App Standby: `am set-inactive <paquete> true` [A1].
- En el emulador, wifi y celular salen por el mismo anfitrión, así que la IP de origen no distingue la red
  **[SIN VERIFICAR]**. La red de cada envío se toma de la bitácora del teléfono.

**En un teléfono real**

- Un router de prueba cuyo DNS es el resolvedor propio. El cambio se provoca **apagando el router**, no el wifi del
  teléfono, para que Android pase a datos solo, como en la calle. Después se vuelve a prender.
- Los datos móviles quedan con el DNS del operador, sin tocarlo.
- E7: bloquear la pantalla y cerrar la app desde recientes. Doze forzado con los mismos comandos [A1] y también sin
  forzar, dejando el teléfono quieto.

**Qué se mide en el receptor (por pedido)**

Hora de llegada, `Idempotency-Key`, ruta (respuesta o foto), bytes recibidos contra `Content-Length`, código devuelto,
IP de origen, instancia (A o B) y si era repetido.

| Medida | Definición | Éxito |
|---|---|---|
| m1 Entregadas | claves aceptadas / claves esperadas | 100 % en cada corrida |
| m2 Procesadas dos veces | claves contadas más de una vez | 0 (los repetidos se registran, pero no se cuentan) |
| m3 Completas | filas con todas sus fotos / filas con fotos | 100 % |
| m4 Recuperación | primera llegada − hora en que el servidor vuelve a ser alcanzable por la red nueva | E1–E2: ≤ 10 s (el presupuesto de §2.6 del documento 07). E3: se fija después de la corrida de referencia, con lo esperado por el código: D + 3 s + un paso de backoff |
| m5 Vaciado | última llegada − primera | ≤ 60 s para 20 filas en E1 (§2.6); E5 se informa por perfil |
| m6 Fotos que no terminan | PUT cortados por el timeout de 20 s (bitácora y bytes parciales) | se informa: confirma o descarta la cuenta del punto 8 |
| m7 App cerrada | llegada después de cumplirse la condición de red | todas, dentro de la primera ventana de mantenimiento o al salir de Doze |

- Cada escenario se corre 5 veces como mínimo, y se informan la mediana y el máximo.
- Las cifras de éxito de m4 a m7 son **propuesta**. Se fijan con la corrida de referencia (E1) y no se trasladan de un
  escenario a otro sin medirlas.
- **Qué modelo malo pasaría:** una app que vacía «Por enviar» sin mandar nada pasa una medida tomada en la app, por eso
  todo se mide en el receptor. Un receptor que cuenta los repetidos como distintos esconde m2, por eso se cuenta por
  clave. Un DNS demorado con la respuesta ya en caché no prueba nada, por eso se usa un nombre nuevo por corrida.
- **Cómo se leen E3 y E4 para elegir entre B2 y la alternativa:** si E4 tarda más que el TTL en llegar a B, o E2
  muestra pedidos colgados hasta el timeout, la causa es la conexión vieja o la IP guardada, y se aplica B2. Si sólo E3
  empeora con D, la causa es el DNS lento, y se aplica B4.
