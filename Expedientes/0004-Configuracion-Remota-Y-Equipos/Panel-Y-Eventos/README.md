# Expediente 0004 · Segunda parte · El panel gobierna la configuración del equipo y ve sus eventos

> Carta de la segunda parte del expediente 0004. La primera parte es la carpeta de arriba (`../README.md`, `../Propuesta.md`): esta parte se apoya en ella y no la reabre.

## Índice

1. [Palabras](#1-palabras)
2. [Qué pasó](#2-qué-pasó)
3. [Lo que ya decidió el PO](#3-lo-que-ya-decidió-el-po)
4. [Lo que ya tiene el framework](#4-lo-que-ya-tiene-el-framework)
5. [Qué se estudia](#5-qué-se-estudia)
6. [La mesa](#6-la-mesa)
7. [Qué se entrega](#7-qué-se-entrega)
8. [Reglas](#8-reglas)

## 1. Palabras

| Palabra | Qué significa acá |
|---|---|
| Equipo | El teléfono o la tableta donde corre la app. |
| Configuración del administrador | Los ajustes que baja el servidor, fijos o sugeridos (primera parte, `../Propuesta.md` §3.1). |
| Configuración del usuario | Lo que la persona eligió en la pantalla de configuración de la app. El PO propone tomarla como la configuración del equipo. |
| Perfil | Un conjunto de ajustes que el administrador aplica a todos, a una etiqueta o, si se decide, a un equipo. |
| Evento de sistema | Un hecho que la app registra sobre sí misma: arranque, cierre inesperado, sincronización, configuración aplicada, permiso negado, falla. No incluye lo que la persona cargó. |
| Diagnóstico remoto | Entender una falla de un equipo desde el panel, sin tenerlo en la mano y sin depender del relato del usuario. |
| K1, K2, K3 | Clases de decisión: K1 es técnica y reversible, la toma la mesa; K2 es técnica y se avisa al PO con plazo para objetar; K3 toca alcance, dinero, seguridad, lo público, la persona o la experiencia, y la decide el PO. |
| Pieza | Una característica que se enciende o se apaga, la configura el administrador y se documenta con qué problema resuelve, cómo se activa, qué cuesta y qué pasa si se descarta. |

## 2. Qué pasó

El 2026-12-23 el PO contestó las preguntas 1 y 2 de la primera parte y, en el mismo mensaje, propuso un tema nuevo para la mesa. El literal está en `../Mandato-2026-12-23.md`. Lo que propone, en cinco puntos:

1. Que la configuración del usuario, que se toma como la del equipo, se pueda habilitar también desde el panel del administrador.
2. El mejor modo de que el administrador mantenga un perfil de configuración general: uno por equipo, o uno general.
3. Que la configuración que fija el administrador permita o no que el usuario entre a la configuración del equipo.
4. Que el panel permita revisar qué se configuró en cada equipo.
5. Un panel de eventos de sistema de la app, para diagnosticar fallas sin acceso físico al equipo.

El porqué, según el PO: en sus apps de producción pasa que no se sabe qué versión del sistema (iOS o Android) tiene el equipo, qué versión de la app corre ni qué eventos hubo. Hoy se cruzan datos del servicio de notificaciones para saber algo del equipo y del usuario, pero la falla no queda asociada, y hay que fiarse de lo que cuenta el usuario.

## 3. Lo que ya decidió el PO

No se reabre. Si la industria lo contradice, se dice como observación.

- **Todo la primera parte como base:** la configuración en dos capas (fijo > usuario > sugerido > valor por defecto), los perfiles por etiqueta o para todos, el reporte del equipo y la pantalla «qué ve la organización» (`../Propuesta.md` §3.1 a §3.3).
- **Pregunta 1, sí:** el administrador elige, ajuste por ajuste, si permite «bajar esto ahora por datos» una vez, con registro y reporte.
- **Pregunta 2, sí:** la consulta de configuración y el reporte pueden usar los datos móviles, con un tope de KB, y «qué ve la organización» lo dice.
- **Parámetro nuevo de la red:** la política de red también puede ser «lo maneja el sistema operativo», sin restricción propia de la app. Es una opción más, junto a «sólo con wifi» y las excepciones, y la elige el administrador.
- **Criterio de piezas:** cada característica es una pieza que se enciende o se apaga y la configura el administrador.
- **El tema** (claro u oscuro) nunca es fijable.

- **Confirmaciones A a D y preguntas 3 a 7 de la primera parte, sí** (mensaje 2 del mandato), como propone la mesa (`../Propuesta.md` §6). Las que tocan esta parte:
  - **Pregunta 3:** entran en la primera versión las dos capas, «todos» y las etiquetas ordenadas, el reporte, la revocación y el lote con doble confirmación. La salida del equipo (sólo el registro) y el plan con mapas van después.
  - **Pregunta 4:** los roles son administrador, encargado y lector. El encargado actúa sólo sobre su etiqueta y queda auditado.
  - **Pregunta 5:** el equipo reporta la lista «Sí» de la voz S de la primera parte, §2.6. El modelo del equipo va encendido en RelevamientoVial y apagado en Trayecto. Las fallas van con tipo y código, sin el mensaje ni la pila, salvo un diagnóstico pedido que la persona ve.
  - **Pregunta 6:** va la pantalla «qué ve la organización», con la lectura del art. 5 de la Ley 25.326. La confirmación de un abogado es aparte y la decide el PO.
  - **Pregunta 7:** al revocar, se borra del teléfono lo que el receptor ya confirmó (retiro selectivo); lo pendiente no se borra.
  - **Confirmación A:** en Trayecto el administrador sugiere la red del envío con la app cerrada, pero no la fija; en RelevamientoVial sí la fija.

Lo que proponga esta parte respeta esas respuestas. Si una recomendación pide ir más allá, por ejemplo un evento con el mensaje de la falla, se dice cuál respuesta toca y va como pregunta nueva al PO.

## 4. Lo que ya tiene el framework

Repositorio `UICascaron`, para leer:
- `Demo/src/UICascaron.Core/Fallas/RegistroDeFallas.cs` y `ColaDeReportes.cs`: el registro de fallas y la cola de reportes que nadie envía (primera parte, `../Propuesta.md` §3.3).
- `Demo/src/UICascaron.Shell/Bitacora.cs`: la bitácora local.
- `Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs`: la identidad del equipo.
- `Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs` y la tabla `configuracion`.
- `Demo/tools/UICascaron.Receptor/`: el receptor de la demo, donde vive lo que hoy hace de panel. (`Demo/contenedor/` sólo tiene el Dockerfile de compilación.)

## 5. Qué se estudia

- **Frente P, el panel y la configuración del equipo (puntos 1 a 4).** Cómo tratan la configuración del usuario los sistemas de gestión de equipos (Android Enterprise, iOS, Intune, la consola de Google y las políticas de Chrome) y los instrumentos de relevamiento (ODK, CommCare, KoboToolbox, Survey123). En particular:
  - si el administrador puede ver, sugerir o fijar lo que eligió el usuario;
  - un perfil por equipo frente a uno general con excepciones;
  - el permiso de entrar a la pantalla de configuración;
  - la vista «qué se configuró en este equipo»: configuración efectiva, origen de cada ajuste y si el equipo la aplicó.
- **Frente E, los eventos y el diagnóstico remoto (punto 5).** Cómo lo resuelven los servicios de reporte de fallas y los registros del sistema:
  - servicios: Crashlytics y Sentry, incluido el SDK para .NET MAUI;
  - registros de Android: `ApplicationExitInfo`, y la versión del WebView del sistema, que importa en una app híbrida;
  - registros de iOS: MetricKit;
  - instrumentos: los registros de equipo de CommCare y lo que ofrecen ODK y KoboToolbox.
  
  Qué datos del sistema y de la app conviene registrar, cómo se guardan sin señal, cómo suben (dentro del reporte de la primera parte o aparte) y con qué tope. Qué ve el administrador y por cuánto tiempo, y qué nunca entra: lo que cargó la persona, el mensaje crudo de una falla que lo arrastre. El marco legal es la Ley 25.326.

## 6. La mesa

| Rol | Qué hace | Escribe |
|---|---|---|
| Voz P | El frente P, con documentación oficial | `comisiones/voz-P.md` |
| Voz E | El frente E, con documentación oficial y, donde hay código abierto, el código | `comisiones/voz-E.md` |
| Refutador | Busca dónde falla en el campo y propone el mínimo para la primera versión | `comisiones/refutador.md` |
| Jurado de cinco | Vota las opciones del refutador desde cinco lentes: evidencia, impacto, costo y beneficio, coherencia con el framework, y riesgo | `comisiones/jurado-<lente>.md` |
| Relator | Cuenta los votos y escribe el dictamen | `comisiones/dictamen.md` |
| Integrador | Escribe la propuesta de esta parte y suma sus reglas al ADR en borrador | `Propuesta.md`, `../ADR-0005-borrador.md` |

Independencia: las voces trabajan por separado. El refutador y los jurados no escribieron los informes que juzgan.

**Negativos.** Todo «no hay», «no encontré», «no se puede» o descarte se escribe explícito, con lo que se buscó y dónde, para que la presidencia lo pueda revisar antes de aceptarlo.

## 7. Qué se entrega

1. **Propuesta de esta parte** (`Propuesta.md`): cada capacidad como pieza, con problema, qué hace, cómo se activa, qué expone el puente (forma `<área>.<verbo>` del capítulo 02), qué guarda el teléfono, qué espera del servidor, lo mínimo para la primera versión, su costo y qué pasa si se descarta.
2. **Reglas nuevas** en `../ADR-0005-borrador.md`.
3. **Lo que decide el PO:** las K3, como preguntas concretas con la historia que las motiva y una propuesta, sin respuesta por defecto.

## 8. Reglas

- **Fuentes:** cada afirmación lleva su fuente verificada (un enlace que se abrió, o archivo y línea); lo que no se pudo verificar se marca `[SIN VERIFICAR]`.
- **Repositorio público:** sin nombres de personas, equipos o servidores internos, apps internas, sesiones de trabajo, números de tarea o de fase, rutas de gestión ni nombres de modelos de IA. El PO es «el PO».
- **Límites:** no se instala nada, no se usan teléfonos ni emuladores, ningún secreto va al texto.
