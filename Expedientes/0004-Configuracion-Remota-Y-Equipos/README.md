# Expediente 0004 · Configuración remota con bloqueo y gestión de equipos

> Carta de la mesa de investigación sobre cómo el administrador de una app hecha con UICascaron configura los teléfonos desde el panel, fija o sugiere cada ajuste, y ve y agrupa los equipos. Se lee sola. Es el tramo 2 del pedido del PO del 2026-12-20; el tramo 1 (sincronización, red y paquete completo) es el expediente `0003-Sincronizacion-Resiliente`.

## Índice

1. [Palabras](#1-palabras)
2. [Qué pasó](#2-qué-pasó)
3. [Lo que ya decidió el PO](#3-lo-que-ya-decidió-el-po)
4. [Lo que ya tiene el framework](#4-lo-que-ya-tiene-el-framework)
5. [Qué se investiga](#5-qué-se-investiga)
6. [Los casos de las apps](#6-los-casos-de-las-apps)
7. [La mesa](#7-la-mesa)
8. [Qué se entrega](#8-qué-se-entrega)
9. [Reglas](#9-reglas)
10. [Panel y eventos](#10-panel-y-eventos)

## 1. Palabras

| Palabra | Qué quiere decir |
|---|---|
| **Configuración del administrador** | Ajustes que fija el administrador en el panel y que bajan al teléfono con cada sincronización. |
| **Ajuste fijo** | Un ajuste del administrador que el usuario no puede cambiar: lo ve, bloqueado, con el motivo. |
| **Ajuste sugerido** | Un ajuste del administrador que sirve de valor inicial; el usuario lo puede cambiar. |
| **Configuración del usuario** | Lo que elige el usuario en el teléfono, salvo lo que el administrador fijó. |
| **Equipo** | Cada teléfono con la app instalada, con lo que reporta: versión de la app, última sincronización, configuración vigente y errores. Se identifica aparte del usuario. |
| **Etiqueta** | Un nombre que el administrador le pone a un equipo para agruparlo (por ejemplo, «cuadrilla norte» o «prueba»). Un equipo puede tener varias. |
| **Perfil de configuración** | Un conjunto de ajustes que se aplica de una vez a todos los equipos de una etiqueta, o a todos. |
| **Credencial del teléfono** | La que usa el teléfono, sin la persona, para enviar con la app cerrada. Sólo sirve para subir a la bandeja y el administrador la puede revocar. |
| **Contenedor** y **contenido** | La app nativa de UICascaron (.NET MAUI) y la parte web que aloja, que se actualiza desde el servidor sin pasar por la tienda. Se hablan por un puente. |
| **K1, K2, K3** | Las clases de decisión: K1 se comprueba con evidencia; K2 es técnica y la decide la mesa, con aviso al PO y un plazo para objetar; K3 es del producto y la decide el PO. |

## 2. Qué pasó

El 2026-12-20, al trabajar la sincronización de la app de encuestas, el PO propuso «una configuración que se pueda sincronizar desde el panel de control por el admin - y otra configuración propia del usuario - y esa configuración del admin, deberia darte la posibildiad de bloquear esa configuración del usuario», y dio el ejemplo de los routers hogareños, que las empresas de internet configuran en forma remota. Ese mismo día sumó: «el administrador podría ver datos propios del equipo, errores reportados, version de su ultima sincronizacion, configuracion - deberia aplicar una configuracion a un lote - el equipo deberia poder etiquetarse y luego aplicar configuraciones o perfiles de configuraciones segun la etiqueta o a todos - hay que investigar ahi».

En el relevamiento vial contó dos historias más:
- **La salida del equipo sin terminal de retiro.** En una organización, un encargado suele registrar qué teléfono sale y quién se lo lleva. Para no complicarlo, no hay terminal de retiro: el administrador habilita la salida del equipo desde el panel y le da el visto bueno al usuario. «En esto vas a tener que investigar».
- **El plan de trabajo que llega solo.** El agente retiró el teléfono hace cinco días. Hoy se le asignan proyectos nuevos; él está en otra provincia, con internet, y el teléfono se actualiza solo con los proyectos, sus mapas y sus datos. En el lugar no hay señal y trabaja igual. Al volver a tener internet, sincroniza, y la oficina ya tiene los datos.

## 3. Lo que ya decidió el PO

Esto no se vuelve a preguntar; la mesa lo confirma o señala dónde la industria lo contradice.
- **Dos capas** (devolución 0004, pregunta 3, en `Mis-Devoluciones/0004-Informe-Respuesta-Encuesta-Planteo-Idea/`): cada ajuste del administrador es fijo o sugerido, y el teléfono sin señal usa la última configuración que recibió.
- **Un ajuste que el administrador no puede fijar** (devolución 0004, pregunta 5): el tema claro u oscuro es del usuario, por accesibilidad; el administrador elige el tema con el que arrancan, pero no lo bloquea.
- **El envío con la app cerrada** (devolución 0005, pregunta 1, en `Mis-Devoluciones/0005-Informe-Pendientes-UICascaron/`): lo configura el administrador, por app (encendido o apagado, y con qué red). Con cuenta, va en la primera versión con la credencial del teléfono. Por defecto, encendido en RelevamientoVial y apagado en Trayecto.
- **Criterio de diseño** (devolución 0005, §4): las apps de ejemplo muestran cómo se aplica el framework. Cada característica es una pieza que se enciende o se apaga, la configura el administrador y se documenta con qué problema resuelve, cómo se activa, qué cuesta y qué pasa si se descarta.
- **El tramo 1** (expediente 0003, `Propuesta.md`): `sync.setAutomatic` contesta con un error y el motivo si el administrador fijó el ajuste; la configuración baja con la sincronización.

## 4. Lo que ya tiene el framework

En el repositorio `UICascaron`:
- `Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs`: la configuración fijada al compilar (canal, receptor, ingreso). No baja del servidor.
- `Demo/src/UICascaron.Shell/Data/Tablas.cs` y `ContextoDelCascaron.cs`: la tabla local de configuración.
- `Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs`: un identificador del equipo.
- `Demo/src/UICascaron.Core/Fallas/RegistroDeFallas.cs` y `Demo/src/UICascaron.Shell/Bitacora.cs`: el registro local de fallas. También la actualización del contenido sin tienda (`01-Actualizacion-Sin-Tienda.md`), con su índice firmado.
- El puente y sus capacidades (`02-Cascaron-Puente-Y-Capacidades.md`) y la red y la autenticación (`07-Red-Y-Autenticacion.md`).

Cada voz confirma en el código qué hace cada pieza, con archivo y línea, antes de proponer.

## 5. Qué se investiga

**C. La configuración remota con bloqueo.**
- TR-069 (CWMP) y TR-369 (USP), del Broadband Forum, para los routers hogareños.
- Las políticas de Chrome para empresas: obligatorias y recomendadas, y cómo ve el usuario un ajuste bloqueado.
- Las configuraciones gestionadas de Android Enterprise (`RestrictionsManager`) e iOS (AppConfig), y las políticas de configuración de apps de Microsoft Intune.
- Los ajustes protegidos de ODK Collect (la clave de administrador, los ajustes escondidos o bloqueados) y la configuración por código QR desde ODK Central.
- Firebase Remote Config, como contraste: configuración remota sin bloqueo.
- En cada uno: qué se fija, quién lo fija, cómo llega al equipo, cómo se ve bloqueado, qué pasa sin conexión y con qué versión de la app es compatible.

**D. La gestión de equipos desde el panel.**
- Lo que ve el administrador de cada equipo: versión, última sincronización, configuración vigente y errores.
- Etiquetas y lotes: aplicar un perfil a una etiqueta o a todos.
- La salida del equipo sin terminal de retiro y la devolución, con lo pendiente.
- El plan de trabajo que llega solo, el aviso de trabajo nuevo, el «listo para trabajar sin señal» y cómo sabe la oficina que llegó.
- Dónde mirar: Microsoft Intune, Android Enterprise y la consola de Google (grupos, perfiles, inventario y cumplimiento); los servidores de configuración de TR-069 y TR-369; los informes de equipos de CommCare, ODK Central, KoboToolbox y Survey123.

**S. Administración y seguridad.**
- Qué pasa cuando dos etiquetas de un equipo traen ajustes que chocan: cómo resuelven la precedencia Intune, la consola de Google y Chrome.
- Quién puede fijar qué: roles de administrador y su alcance.
- La auditoría: quién cambió qué ajuste y cuándo, y qué ve el usuario de eso.
- Que la configuración que baja sea auténtica (firmada o por canal autenticado), y qué hace el teléfono con una que no lo es.
- La credencial del teléfono: alta, revocación y qué pasa con lo pendiente al revocarla; el equipo perdido o robado.
- Qué datos del equipo se reportan sin invadir a la persona, y con qué aviso.

## 6. Los casos de las apps

- **Trayecto** (encuesta de movilidad urbana, en `UICascaron-Framework/Ejemplos/EncuestaMovilidadUrbana`): el teléfono es del encuestador; sincronización automática configurable; el tema es del usuario; envío con la app cerrada apagado por defecto. Normalizado: `CDD/Intake.md`.
- **RelevamientoVial** (relevamiento de rutas, en `UICascaron-Framework/Ejemplos/RelevamientoVial`): el teléfono es de la organización; la salida del equipo y el plan de trabajo que llega solo; mapas pesados; envío con la app cerrada encendido por defecto. Normalizado: `PROMPTs/00-Fase-Previa/03-Normalizado/Intake.md` de su documentación.
- **La guía 7 de una serie de guías de estudio** (aplicaciones móviles con UICascaron), que enseña la bandeja y la configuración a estudiantes.

## 7. La mesa

| Voz | Qué hace | Escribe |
|---|---|---|
| C. Especialista en configuración remota | El frente C, con documentación oficial y, donde hay código abierto (ODK), el código | `comisiones/voz-C.md` |
| D. Especialista en gestión de equipos | El frente D, con la gestión de dispositivos de empresa y los instrumentos de relevamiento | `comisiones/voz-D.md` |
| S. Especialista en administración y seguridad | El frente S: precedencia, roles, auditoría, autenticidad, credencial y privacidad | `comisiones/voz-S.md` |
| Refutador | Busca dónde falla en el campo: el ajuste fijo que el usuario necesita cambiar, el teléfono sin señal con una configuración vieja, dos etiquetas que chocan, el equipo perdido, el teléfono del encuestador que no es de la organización, el administrador que se equivoca en un lote. Propone el mínimo para la primera versión | `comisiones/refutador.md` |
| Jurado de cinco | Vota las opciones del refutador desde cinco lentes: evidencia, impacto, costo y beneficio, coherencia con el framework, y riesgo | `comisiones/jurado-<lente>.md` |
| Relator | Cuenta los votos y escribe el dictamen | `comisiones/dictamen.md` |
| Integrador | Escribe el informe, la propuesta y el ADR en borrador | `Informe.md`, `Propuesta.md`, `ADR-0005-borrador.md` |

Independencia: las voces trabajan por separado, sin ver los informes de las otras. El refutador y los jurados no escribieron ninguno de los informes que juzgan.

## 8. Qué se entrega

1. **Informe** (`Informe.md`): lo encontrado en C, D y S, cada afirmación con su fuente verificada.
2. **Propuesta para el framework** (`Propuesta.md`): la configuración en dos capas con ajustes fijos y sugeridos, los perfiles por etiqueta, lo que ve el administrador de cada equipo y lo que el teléfono reporta, con el contrato del puente, lo mínimo para la primera versión y su costo. Cada capacidad, como pieza que se enciende o se apaga (§3).
3. **ADR en borrador** (`ADR-0005-borrador.md`), con la forma de `Decisiones/ADR-0002-Autenticacion-Por-Piezas.md` del repositorio `UICascaron`. Pasa a `Decisiones/` cuando sus K3 tengan respuesta del PO y sus K2 hayan cumplido el plazo de aviso.
4. **Impacto en las apps:** qué cambia en Trayecto, RelevamientoVial, la guía 7 y el panel. Se escribe al empezar la implementación de la configuración en dos capas, que parte de esta Propuesta. Escrito el 2026-12-24: [Impacto-En-Las-Apps.md](Impacto-En-Las-Apps.md).
5. **Lo que decide el PO:** las K3, como preguntas concretas con la historia que las motiva y una propuesta, sin respuesta por defecto. Por ejemplo, qué ajustes puede fijar el administrador y cuáles no, y qué datos del equipo se reportan al panel.

Si el frente D necesita una prueba en un teléfono, se diseña acá y se corre después.

## 9. Reglas

- **Fuentes:** cada afirmación lleva su fuente verificada: un enlace que se abrió, o archivo y línea. Lo que no se pudo verificar se marca `[SIN VERIFICAR]`. Nada de memoria sin fuente.
- **Repositorio público:** sin nombres de personas, equipos o servidores internos, sesiones de trabajo, números de tarea o de fase, rutas de gestión ni nombres de modelos de IA. El PO es «el PO».
- **Límites:** no se instala nada; no se usan teléfonos ni emuladores en este tramo; ningún secreto va al texto.

## 10. Panel y eventos

El 2026-12-23 el PO contestó todas las preguntas y confirmaciones de la Propuesta §6 y abrió un tema nuevo: el panel gobierna la configuración del equipo y ve sus eventos (`Mandato-2026-12-23.md`). Se estudió con su propia mesa, en `Panel-Y-Eventos/`, y sus reglas se suman a `ADR-0005-borrador.md`.
