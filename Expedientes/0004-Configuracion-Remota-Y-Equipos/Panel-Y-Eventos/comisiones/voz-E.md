# Voz E · Segunda parte · Los eventos del equipo y el diagnóstico remoto

Frente E de la carta de esta parte (`../README.md` §5, punto 5 del PO). Base que no se reabre: `../../Propuesta.md` §3.1 a §3.3. Lo que el Informe de la primera parte ya cubrió (gestores de empresa, routers, instrumentos de relevamiento, `../../Informe.md` §4) se cita y no se repite.

## Índice

1. [Qué encontré](#1-qué-encontré)
   - 1.1 Lo que el framework guarda hoy
   - 1.2 Servicios de reporte de fallas y registros del sistema
   - 1.3 Lo que busqué y no encontré
   - 1.4 Lo común
2. [Qué conviene tomar para UICascaron](#2-qué-conviene-tomar-para-uicascaron)
3. [Lo que no pude mirar](#3-lo-que-no-pude-mirar)

Las rutas del framework son relativas a `Demo/src/` del repositorio UICascaron.

## 1. Qué encontré

### 1.1 Lo que el framework guarda hoy

1. **Registro de fallas.** Un JSONL en dos archivos, `fallas.jsonl` y `fallas.1.jsonl`, con un tope de 256 KiB cada uno: cuando la línea nueva haría pasar el tope, el actual reemplaza al anterior. En disco ocupa a lo sumo unos 512 KiB. `Leer` devuelve las últimas 50. Fuente: `UICascaron.Core/Fallas/RegistroDeFallas.cs:13-17,44-47,52,74`.
2. **Qué es una falla.** `Id`, `Fecha`, `Origen` (cascarón, contenido o sistema), `Tipo`, `Mensaje` (hasta 500 caracteres), `Detalle` (hasta 4000) y `Pantalla` (hasta 200). Fuente: `UICascaron.Core/Fallas/Falla.cs:8-15,30-35`.
3. **El mensaje crudo entra.** Una excepción sin manejar se anota con el nombre de la clase y `excepcion.Message` en `Mensaje` y con `excepcion.ToString()` (la pila completa con el mensaje) en `Detalle`. Lo que se encola para reportar es esa misma falla. Fuente: `UICascaron.Core/Fallas/CapturaDeFallas.cs:32-37,42-44,72-73`. Si una excepción arrastra un dato cargado por la persona, hoy viaja.
4. **Cola de reportes.** `reportes.json` con hasta 50 entradas, cada una con estado (pendiente o enviada) y número de intentos. Al pasar el tope se quitan primero las enviadas más viejas y después las pendientes más viejas. Fuente: `UICascaron.Core/Fallas/ColaDeReportes.cs:15-32,104-105`. El puerto `IPuertoDeReporte` no tiene implementación (`ColaDeReportes.cs:5-8`); si alguna app registra uno, la cola se procesa una vez al abrir (`UICascaron.Shell/App.cs:29-31`, `UICascaron.Shell/Fallas.cs:97-103`). Es lo mismo que vio la primera parte (`../../Informe.md` §2).
5. **No hay contador de descartes.** Entre los miembros públicos de `ColaDeReportes.cs` no encontré nada que cuente cuántas pendientes se perdieron al recortar (busqué `public` y `const` en el archivo). No leí el cuerpo de `Recortar`.
6. **La bitácora no guarda nada en el equipo.** Escribe en logcat con la etiqueta «FC» en Android y en el registro unificado en iOS; se lee con el equipo conectado. Los errores manejados pasan a la captura de fallas por un gancho. Fuente: `UICascaron.Shell/Bitacora.cs:3-15,46-56`. No sirve para el diagnóstico remoto.
7. **Cierre anterior.** Al arrancar, en Android, se piden las últimas 5 salidas del paquete y se elige la del proceso principal, porque la última suele ser la del proceso aislado del WebView. Fuente: `UICascaron.Shell/Platforms/Android/MainApplication.cs:34-45`, `UICascaron.Core/Fallas/SalidasDelSistema.cs:16-19`. Se guarda en `cierre-anterior.json` con código, estado, marca de tiempo y descripción del sistema (`UICascaron.Core/Fallas/CierreAnterior.cs:17,25,83-85`) y se clasifica (salida propia, señal, falta de memoria, excepción, excepción nativa…) en `UICascaron.Core/Fallas/CausaDeCierre.cs:35-57`.
8. **Versión del WebView.** Se lee del proveedor activo desde Android 8 (API 26); en Android 7 se lee el paquete de Google. Fuente: `UICascaron.Shell/Hosting/MotorWeb.cs:40-47`.
9. **Nivel de API.** Se lee en `UICascaron.Shell/Auth/CofreDeSesion.cs:49` para otro fin; no entra en la falla ni en ningún reporte.
10. **iOS no tiene equivalente.** No hay uso de MetricKit en el framework (busqué `MetricKit` y `MXMetricManager` en `Demo/src`: sin resultados).

### 1.2 Servicios de reporte de fallas y registros del sistema

11. **El registro de salidas de Android es un anillo.** «System stores this historical information in a ring buffer and only the most recent records will be returned». `getHistoricalProcessExitReasons` existe desde la API 30 y devuelve los registros «sorted in the order from most recent to least recent». Fuente oficial: https://developer.android.com/reference/android/app/ActivityManager (abierta).
12. **El proceso puede dejar 128 bytes para su propio cierre.** `setProcessStateSummary` (API 30) guarda un estado que viaja en el registro de la salida: «the new process of the app can know what the previous process of the app was doing». La página advierte: «DO NOT include sensitive information/data (PII, SPII, or other sensitive user data) here. Maximum length is 128 bytes». Misma fuente oficial.
13. **Sentry para .NET MAUI guarda sin señal con tope por cantidad.** `CacheDirectoryPath`: «Specifies a local directory used for caching payloads», por defecto `Path.Combine(FileSystem.CacheDirectory, "sentry")`. `MaxCacheItems`: «The default is `30`». `InitCacheFlushTimeout`: 1 segundo. `SendDefaultPii` viene apagado; encendido, «certain personally identifiable information (PII) is added by active integrations». `MaxBreadcrumbs`: 100. Fuente oficial: https://docs.sentry.io/platforms/dotnet/guides/maui/configuration/options/ (abierta).
14. **Crashlytics topa por tamaño y por cantidad.** Los registros propios: «limits logs to 64kB and deletes older log entries». Hasta 64 claves propias, y «Each key-value pair can be up to 1 kB in size». Las fallas no fatales se mandan en el próximo arranque y «Crashlytics only stores the most recent eight recorded exceptions». Con la recolección apagada, «Crashlytics will store crash information locally on the device», y si después se enciende, se envía. Fuente oficial: https://firebase.google.com/docs/crashlytics/android/customize-crash-reports (abierta, versión .md.txt).
15. **MetricKit entrega los diagnósticos enseguida desde iOS 15.** «The system delivers metric reports at most once per day per metric source, and diagnostic reports immediately in iOS 15 and later and macOS 12 and later». También da los diagnósticos anteriores con `pastDiagnosticPayloads`. Fuente oficial: https://developer.apple.com/documentation/metrickit/mxmetricmanager (abierta, versión .md). Que los cierres por bloqueo (hang) lleguen poco en la práctica sale sólo de foros de desarrolladores: [SIN VERIFICAR].
16. **Instrumentos de relevamiento.** CommCare informa por usuario con un latido y tiene aparte un registro de errores por equipo; KoboToolbox sólo tiene los metadatos de cada formulario (`../../Informe.md` §4, [W22] y [W24]). No agrego nada nuevo.

### 1.3 Lo que busqué y no encontré

17. **Texto de los controles en Sentry MAUI.** En su página de opciones no hay ninguna que incluya el texto de botones o títulos en las migas; no puedo decir si se captura ni con qué valor por defecto (página del punto 13).
18. **Si el tope de ocho de Crashlytics es por sesión.** La página del punto 14 no lo dice.
19. **La página de registros de equipo de CommCare.** Una búsqueda en la documentación de Dimagi no la trajo; me quedo con lo de la primera parte.
20. **Cuánto retienen Crashlytics y Sentry.** No lo busqué: [SIN VERIFICAR].

### 1.4 Lo común

21. Los tres servicios guardan sin señal con un tope chico, de decenas de entradas (30 en Sentry, 8 en Crashlytics) o de pocos kB (64 kB), y pierden lo más viejo (puntos 13 y 14). El sistema operativo ofrece el cierre anterior al próximo arranque, también con tope (puntos 11, 12 y 15). Los datos de la persona vienen apagados por defecto o detrás de un consentimiento (puntos 13 y 14). Ninguno de los que miré trae algo pensado para la falla que impide subir el reporte: se manda en el próximo arranque y, si no se puede, se pierde por el tope.

## 2. Qué conviene tomar para UICascaron

Todo lo que sigue es una propuesta. Los números son supuestos que se miden en la prueba de la primera parte (`../../Informe.md` §8) antes de fijarlos.

**2.1 Catálogo mínimo de eventos (K2; los campos optativos dependen de la pregunta 5).** Campos comunes a todos: `id` (único, para que el envío sea idempotente), `sec` (secuencia del equipo, para que el servidor detecte huecos), `fecha` (del equipo) y `tipo`. Ninguno lleva texto libre, contenido cargado, ubicación ni mensaje de excepción.

| Tipo | Campos propios |
|---|---|
| `arranque` | versión de la app y del contenido; tiempo hasta el primer render |
| `cierreAnterior` | clase y código de Android, estado, fecha del sistema y los 128 bytes del punto 12. La descripción del sistema, no |
| `fallaSinManejo` | origen, tipo de excepción (nombre de la clase), pantalla sin parámetros y una huella: un hash de los nombres de método de la pila, sin mensajes |
| `fallaDelContenido` | código de una lista cerrada que publica el contenido y pantalla |
| `sincronizacion` | resultado (correcta o un código de error), duración, pendientes, antigüedad de la pendiente más vieja, red (wifi o móvil) y bytes |
| `configuracionAplicada` | versión de la política y nombres (no valores) de las claves rechazadas o desconocidas (`../../Propuesta.md` §3.3) |
| `permisoNegado` | permiso, de una lista cerrada |
| `motorWebCambio` | paquete y versión del WebView, cuando difiere del arranque anterior |
| `descartados` | cuántos eventos y fallas pendientes se perdieron por el tope, y de qué tipos |

El `Mensaje` y el `Detalle` de hoy (puntos 2 y 3) quedan en el equipo, para la pantalla de diagnóstico y para un diagnóstico pedido que la persona ve antes de mandar, como ya propone la pregunta 5 (`../../Propuesta.md` §6).

**2.2 Datos del sistema que viajan (K2; el modelo es K3, pregunta 5).** Una vez por reporte, no por evento: sistema y versión, nivel de API (ya se lee, punto 9), paquete y versión del WebView (ya se lee, punto 8), versión de la app y del contenido. El modelo, sólo si la pregunta 5 lo enciende para esa app. En iOS no hay WebView intercambiable: alcanza la versión del sistema.

**2.3 Sin señal: tope y rotación (K1).** Un `eventos.jsonl` aparte, con la misma rotación de dos archivos del registro de fallas (punto 1) y un tope de 64 KiB cada uno: 128 KiB en disco, del orden de los 64 kB de Crashlytics. Un evento repetido (mismo tipo y misma huella) dentro de un minuto se cuenta en lugar de escribirse de nuevo, para que un bucle de fallas no se coma el tope. La cola de 50 sigue igual (punto 4), pero cada pendiente que se recorta suma al contador de `descartados` (falta hoy, punto 5).

**2.4 Cómo suben y con qué tope (K2; pregunta 2 ya respondida, el número es nuevo).** Dentro del reporte de la primera parte (`../../Propuesta.md` §3.3), como una sección «eventos desde la última confirmación»: el servidor responde con la última `sec` que guardó y el equipo borra hasta ahí. Por datos móviles, un tope de 16 KB por reporte [SUPUESTO: a unos 200 bytes por evento comprimible son del orden de 80 eventos; se mide en la prueba]; por wifi, 64 KB. Si no entra todo, el orden es `cierreAnterior`, `fallaSinManejo`, `descartados`, `configuracionAplicada`, `sincronizacion` y el resto, y el reporte dice cuántos quedaron para la próxima. «Qué ve la organización» muestra los tipos y el tope.

**2.5 Qué ve el panel y cuánto se retiene (K3, pregunta 6).** Por equipo: la línea de tiempo de eventos con filtro por tipo, «sin contacto desde…», los huecos de `sec` y los `descartados`. Por flota: «N equipos con cierre por falta de memoria en la versión X del WebView» y las huellas más frecuentes por versión. Retención propuesta: 90 días para los eventos y el último reporte mientras el equipo esté activo. El plazo toca datos de un equipo que usa una persona, por eso es K3; no encontré el plazo de los servicios para compararlo (punto 20).

**2.6 La falla que impide sincronizar (K2).**
- **Camino aparte.** El reporte usa su propio `POST equipos/reporte` (`../../Propuesta.md` §3.3) y no pasa por la bandeja de salida de la sincronización: si la sincronización falla, el reporte que dice por qué igual sale.
- **Reportar antes de sincronizar.** Al abrir, la pasada de la cola (`UICascaron.Shell/App.cs:29-31`) va antes de bajar configuración o sincronizar. Si hubo dos cierres inesperados seguidos al arrancar, la app sólo reporta y espera, sin aplicar la configuración nueva.
- **Lo que deja el sistema.** Antes de sincronizar o de aplicar la configuración, la app escribe en los 128 bytes del punto 12 en qué estaba («sincronizando, lote N», «aplicando política vN»). Si el proceso muere, el próximo arranque lo lee aunque la app no haya llegado a anotar nada. En iOS, MetricKit da el cierre en el próximo arranque (punto 15); hoy falta (punto 10). Es K1 dentro de una pieza nueva para iOS.
- **El silencio como señal.** Si el equipo no llega ni a reportar (credencial revocada, red bloqueada), el panel ve la falta de contacto y el último reporte con `sincronizacion` fallida. No hay otra forma de enterarse desde el servidor.
- **Salida manual.** La pantalla de diagnóstico ofrece «compartir el diagnóstico»: la persona ve el texto y lo manda por el medio que tenga. Depende de la pregunta 5 (`../../Propuesta.md` §6).

**2.7 Pieza (criterio del PO, `../README.md` §3).** «Eventos del equipo» se enciende o se apaga por app. Apagada, la app sigue anotando en el equipo, como Crashlytics con la recolección apagada (punto 14), y el reporte de la primera parte sale sin esa sección. Costo: chico, porque el registro, la cola, el cierre anterior y la versión del WebView ya existen (puntos 1, 4, 7 y 8). Si se descarta, el administrador sólo ve la última configuración y la última sincronización, no por qué un equipo se cae.

## 3. Lo que no pude mirar

- El cuerpo de `ColaDeReportes.Recortar` y la identidad del equipo (`UICascaron.Shell/Sync/IdentidadDelDispositivo.cs`); tampoco lo que recibe hoy `Demo/contenedor/`.
- Cómo vacía Sentry su caché al recuperar la señal, y si se limita al vaciarla: sólo lo vi en hilos de su repositorio, sin abrirlos.
- La página de `ApplicationExitInfo` (motivos y descripciones) y la del registro de equipo de CommCare.
- ODK Collect: no lo miré para eventos.
- El texto de la Ley 25.326: la retención y lo que ve el panel quedan en la pregunta 6.
- Ninguna medida: los topes de 2.3 y 2.4 son supuestos hasta la prueba en un teléfono.
