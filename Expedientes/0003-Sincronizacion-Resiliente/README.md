# Expediente 0003 · Sincronización resiliente (tramo 1: frentes A, B y E)

> Carta de la mesa de investigación sobre cómo sincronizan las apps de relevamiento hechas con UICascaron. Se lee sola. La pidió el PO el 2026-12-20. Este tramo cubre la sincronización (A), la resiliencia de la red en el teléfono (B) y que lo que se sube llegue completo (E). La configuración remota con bloqueo (C) y la gestión de equipos desde el panel (D) quedan para el tramo 2.

## Índice

1. [Palabras](#1-palabras)
2. [Qué pasó](#2-qué-pasó)
3. [Lo que ya tiene el framework](#3-lo-que-ya-tiene-el-framework)
4. [Qué se investiga](#4-qué-se-investiga)
5. [Los casos de las apps](#5-los-casos-de-las-apps)
6. [La mesa](#6-la-mesa)
7. [Qué se entrega](#7-qué-se-entrega)
8. [Reglas](#8-reglas)

## 1. Palabras

| Palabra | Qué quiere decir |
|---|---|
| **Instrumento de relevamiento** | Una app con la que una persona toma datos en el campo, muchas veces sin señal: encuestas, inspecciones, relevamiento vial. |
| **Bandeja de salida** (outbox) | Una tabla local, en SQLite, donde queda cada registro hasta que el servidor confirma que lo recibió. Un proceso la va vaciando. |
| **Sincronizar** | Subir lo pendiente y bajar lo que cambió: formularios, configuración, estado del período o de la asignación. |
| **Comprobante de sincronización** | Lo que el usuario ve al terminar: qué subió, qué bajó, qué quedó pendiente y a qué hora. |
| **Idempotencia** | Que el servidor reciba dos veces el mismo registro y lo cuente una sola vez. Cada registro lleva una clave única que genera el teléfono. |
| **Subida reanudable** | Subir un archivo grande por partes, de modo que si la red se corta se sigue desde la última parte confirmada y no desde cero. |
| **Paquete completo** | Un registro con todo lo suyo: los datos del formulario y todas sus fotos, audios y videos. |
| **Contenedor** | La app nativa de UICascaron (.NET MAUI) que aloja el contenido web en un webview y le da capacidades nativas por un puente. |
| **Contenido** | La parte web de la app, que se actualiza desde el servidor sin pasar por la tienda. |
| **K1, K2, K3** | Las clases de decisión: K1 se comprueba con evidencia; K2 es técnica y la decide la mesa, con aviso al PO y un plazo para objetar; K3 es del producto y la decide el PO. |

## 2. Qué pasó

El 2026-12-20, mientras trabajaba los nombres de cada situación de una encuesta, el PO pidió que el momento de conectarse diga «datos sincronizados», porque sincronizar «no solamente es subir datos sino bajar formlarios o actualizaciones». Contó el problema que tiene hoy con una aplicación suya: depende de internet, y al moverse cambia de red, pero el DNS tarda en actualizarse; el webview que consume un servicio web le da la actualización fácil desde el servidor, sin depender tanto de la tienda, pero no le da resiliencia cuando la red fluctúa. Pidió sincronización manual, porque a veces el usuario tiene que insistir, y automática configurable. Preguntó si conviene una cola o una tabla local tipo bandeja en SQLite, y pidió controlar «que lo que se suba, sea completo y no queden datos del formulario sin imagenes».

Lo que el PO ya aceptó para la app de encuestas (Trayecto), y que esta investigación confirma o corrige con lo que hace la industria:

- sincronización manual siempre y automática configurable (apagada, sólo con wifi, o con wifi y datos);
- comprobante «Datos sincronizados», con lo que subió, lo que bajó y la hora;
- «Última sincronización» visible en el teléfono y en el panel;
- configuración en dos capas, donde cada ajuste del administrador es fijo o sugerido, y el teléfono sin señal usa la última que recibió (eso es del tramo 2, pero la bajada que la trae es de este).

## 3. Lo que ya tiene el framework

En el repositorio `UICascaron`:

- **El código:** `Demo/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs`, con una fila por registro y clave de idempotencia, reintentos con esperas de 5 s a 10 min, «carta muerta» para lo que no se puede enviar, las fotos como archivos que viajan con su fila, y un receptor que no duplica.
- **El diseño:** `07-Red-Y-Autenticacion.md`, §2.6 y §2.7. Del lado del teléfono, la fila pasa a «Enviada» recién cuando el receptor aceptó todas las fotos, y una foto que falta manda la fila a carta muerta con su motivo.
- **Lo que falta,** según ese mismo material:
  - enviar con la app cerrada (el sincronizador corre mientras la app está viva);
  - la bajada (formularios, configuración y estado del período);
  - la subida reanudable de archivos grandes, como el video;
  - verificar en un teléfono lo que hoy figura como NO VERIFICADO;
  - saber qué hace el servidor con un registro cuyas fotos todavía no llegaron.

## 4. Qué se investiga

**A. Cómo sincronizan los instrumentos de relevamiento.** Como mínimo ODK Collect y ODK Central, KoboToolbox (KoboCollect), ArcGIS Survey123 y QuickCapture, CommCare y CSPro (CSEntry). Si aparece otro relevante, se suma. En cada uno:
- la bandeja local y sus estados; el envío automático y sus opciones por tipo de red; el envío manual;
- los reintentos y lo que hace con el registro que no sale;
- la subida reanudable de archivos grandes;
- el comprobante que ve el usuario;
- qué baja y cuándo (formularios, versiones, configuración, asignaciones);
- los conflictos cuando el mismo dato cambia en dos lados;
- el teléfono compartido entre varios usuarios;
- lo que ve el administrador de lo pendiente (sin entrar en la gestión de equipos, que es del tramo 2).

Fuentes: documentación oficial y, donde el código es abierto (ODK, Kobo, CommCare), el código, con archivo y línea.

**B. La resiliencia de la red en el teléfono.**
- **Los cambios de red y el DNS:** qué pasa al pasar de wifi a datos o de una red a otra, y por qué el DNS tarda. Separar lo que es del sistema (Android), lo que es del webview y lo que es del cliente HTTP del contenedor .NET MAUI, por ejemplo el tiempo de vida de las conexiones del `HttpClient` y del `SocketsHttpHandler`.
- **Enviar con la app cerrada o el teléfono bloqueado:** WorkManager con la condición «hay red», un servicio en primer plano, y las restricciones de Doze y del ahorro de batería. Qué permiso necesita cada camino y cuánta batería gasta. Cómo se hace desde .NET MAUI.
- **El webview y lo nativo:** qué conviene que haga el contenedor y qué el contenido, sin perder la actualización desde el servidor sin pasar por la tienda.
- **La prueba que viene después:** diseñar cómo reproducir el cambio de red con el DNS que tarda, en el emulador y en un teléfono real, contando lo que llega al receptor y no lo que dice la app. La prueba se corre en la fase siguiente; acá sólo se diseña.

**E. Que lo que se sube llegue completo.**
- Cómo lo garantizan los instrumentos de relevamiento, por ejemplo el envío por partes de OpenRosa (ODK), que marca un envío como incompleto hasta que llega lo último.
- Una lista de lo que trae cada registro, con el tamaño y la huella de cada archivo.
- Que el servidor no cuente ni procese un registro hasta tenerlo completo, y que el administrador vea los incompletos con lo que les falta.
- Cómo se combina con la subida reanudable y con la idempotencia.

## 5. Los casos de las apps

- **Trayecto** (encuesta de movilidad urbana, en `UICascaron-Framework/Ejemplos/EncuestaMovilidadUrbana`). Encuestas tomadas sin señal durante días; sincronizar sube y baja; comprobante «Datos sincronizados» y «Sincronización incompleta»; cada encuesta con clave única; manual siempre y automática configurable. Normalizado: `CDD/Intake.md`, §4.1, decisiones D5, D10 y D12.
- **RelevamientoVial** (relevamiento de rutas, en `UICascaron-Framework/Ejemplos/RelevamientoVial`). Fotos y notas de voz en la primera versión y video en la segunda; la subida reanudable es imprescindible (segunda en el orden de capacidades) y el video depende de ella; el plan de trabajo baja solo cuando hay internet y avisa si quedó «listo para trabajar sin señal»; capturas periódicas del asfalto, que pesan. Normalizado: `RelevamientoVial.Documentacion/PROMPTs/00-Fase-Previa/03-Normalizado/Intake.md`, versión 1.2.
- **La guía 7 de una serie de guías de estudio** (aplicaciones móviles con UICascaron), que enseña la bandeja a estudiantes.

## 6. La mesa

| Voz | Qué hace | Escribe |
|---|---|---|
| A. Investigador de instrumentos de relevamiento | El frente A, con documentación oficial y código abierto | `comisiones/voz-A.md` |
| B. Especialista en redes móviles en Android y .NET MAUI | El frente B y el diseño de la prueba | `comisiones/voz-B.md` |
| E. Especialista en integridad de envíos | El frente E, contra el código del framework y OpenRosa | `comisiones/voz-E.md` |
| Refutador | Busca dónde falla en el campo: el teléfono compartido, la isla sin señal, la batería, la red que va y viene en medio de una subida, el registro a medio llegar. Propone el mínimo que alcanza para la primera versión | `comisiones/refutador.md` |
| Jurado de cinco | Vota las opciones del refutador desde cinco lentes: evidencia, impacto, costo y beneficio, coherencia con el framework, y riesgo | `comisiones/jurado-<lente>.md` |
| Integrador | Escribe el informe, la propuesta y el ADR en borrador | `Informe.md`, `Propuesta.md` y el ADR (hoy en `Decisiones/ADR-0004-Sincronizacion-Resiliente.md` del repositorio `UICascaron`) |
| Impacto | Qué cambia en Trayecto, RelevamientoVial y la guía 7 | `Impacto.md` |

Independencia: las voces A, B y E trabajan por separado, sin ver los informes de las otras. El refutador y los jurados no escribieron ninguno de los informes que juzgan.

## 7. Qué se entrega

1. **Informe** (`Informe.md`): lo encontrado en A, B y E, cada afirmación con su fuente verificada.
2. **Propuesta para el framework** (`Propuesta.md`): las capacidades que faltan y su contrato —la bandeja que sigue enviando con la app cerrada, la sincronización de subida y bajada con comprobante, la subida reanudable y la regla del paquete completo—, con lo mínimo para la primera versión.
3. **ADR**, con la forma de `Decisiones/ADR-0002-Autenticacion-Por-Piezas.md` del repositorio `UICascaron`. Se escribió en borrador y, con las K3 contestadas por el PO y las K2 vigentes desde el 2026-12-21, quedó aceptado en `Decisiones/ADR-0004-Sincronizacion-Resiliente.md` del repositorio `UICascaron`.
4. **Impacto en las apps** (`Impacto.md`).
5. **Lo que decide el PO:** las K3, como preguntas concretas con su propuesta y sin respuesta por defecto (por ejemplo, si la sincronización automática viene encendida y con qué red, y si el envío con la app cerrada justifica su gasto de batería).
6. **Mandato** (`Mandato-2026-12-21.md`): el testimonio del PO del 2026-12-21, cinco mensajes literales con los que contesta y delega las K3, y su alcance por pregunta.
7. **Respuestas** (`Respuestas.md`): cómo quedó cada una de las 14 K3 (respuesta, quién la decidió y qué cambia en la Propuesta) y que las 12 K2 rigen desde el 2026-12-21.

## 8. Reglas

- **Fuentes:** cada afirmación lleva su fuente verificada: un enlace que se abrió, o archivo y línea. Lo que no se pudo verificar se marca `[SIN VERIFICAR]`. Nada de memoria sin fuente.
- **Repositorio público:** sin nombres de personas, equipos o servidores internos, sesiones de trabajo, números de tarea o de fase, rutas de gestión ni nombres de modelos de IA. El PO es «el PO».
- **Límites:** no se instala nada; no se usan teléfonos ni emuladores en este tramo; ningún secreto va al texto.
