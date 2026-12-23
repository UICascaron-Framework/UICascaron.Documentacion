# Propuesta · expediente 0004 · Configuración remota con bloqueo y gestión de equipos

> Qué propone la mesa al framework para que el administrador configure los teléfonos desde el panel, fije o sugiera cada ajuste, y vea y agrupe los equipos. Se lee sola; las fuentes están en `Informe.md` y en `comisiones/`. No contradice el tramo 1 (`../0003-Sincronizacion-Resiliente/Propuesta.md` §3.2): la configuración baja con la sincronización y `sync.setAutomatic` contesta con error si el ajuste está fijo.

## Índice

1. [Palabras](#1-palabras)
2. [Dictamen](#2-dictamen)
3. [Capacidades](#3-capacidades)
4. [Las contradicciones entre voces, resueltas](#4-las-contradicciones-entre-voces-resueltas)
5. [Decisiones técnicas con aviso](#5-decisiones-técnicas-con-aviso)
6. [Para el PO](#6-para-el-po)
7. [Lo que queda afuera](#7-lo-que-queda-afuera)

## 1. Palabras

Valen las de `README.md` §1 (ajuste fijo y sugerido, equipo, etiqueta, perfil, credencial del teléfono, K1-K3). Además:

| Palabra | Qué quiere decir |
|---|---|
| **Configuración efectiva** | La que resulta para un equipo después de juntar «todos» y sus etiquetas. La calcula el servidor y baja entera, con el origen de cada ajuste. |
| **Época** | Identidad del servidor que se renueva al restaurar una copia; la versión de la configuración es el par (época, número). |
| **Punto seguro** | Momento sin una encuesta abierta: al arrancar, al volver al frente sin captura en curso o al cerrar una captura. |
| **Acuse** | Lo que el teléfono informa en la sincronización siguiente: versión aplicada, claves rechazadas y claves que no conoce. |
| **Pieza** | Una característica que se enciende o se apaga y la configura el administrador (devolución 0005, §4). |

## 2. Dictamen

Copiado de `comisiones/dictamen.md` §1; gana la opción con 3 o más votos de 5.

| Q | Tema | Opción ganadora | Votos | Clase |
|---|---|---|---|---|
| Q1 | Dos etiquetas que chocan | Prioridad explícita, con «todos» al fondo. Un fijo de cualquier nivel le gana a un sugerido | 5 de 5 | K2 |
| Q2 | La configuración no corta su propio canal | La consulta y el reporte viajan por cualquier red y en cualquier contacto | 5 de 5 | K2 |
| Q3 | Cuándo se aplica lo nuevo | En un punto seguro; el plan viejo se conserva hasta que el nuevo esté completo | 5 de 5 (2 con disidencia) | K2 |
| Q4 | Con qué se ordena la versión | El par (identidad del servidor, número), con la configuración vacía explícita y la columna «rechazó la configuración» | 5 de 5 | K2 |
| Q5 | Dónde vive el esquema | Dos familias de ajustes, por etapas; en la primera versión, en el contenedor, con el aviso «N equipos con un contenedor menor que X» | 5 de 5 | K2 |
| Q6 | Un perfil equivocado aplicado a todos | Diferencia de la configuración efectiva, segunda confirmación para «todos» y «volver a la anterior»; los equipos de prueba, como pieza | 5 de 5 | K2 |
| Q7 | La revocación en el modo sin cuenta | Con la pieza encendida, el receptor exige la credencial en todos los modos | 5 de 5 (1 con disidencia) | K2 (el modo sin cuenta, K3-12) |
| Q8 | El dato verdadero de la salida | El registro del administrador; la aceptación del teléfono es una confirmación que sube después | 5 de 5 | K2 la mecánica; K3-4 el visto bueno |

Los agregados y las disidencias, en el dictamen. Las dos disidencias de Q3 (plan por proyecto; ajustes de transporte al recibirlos) no se adoptan: cambian la opción ganadora.

## 3. Capacidades

Cada una es una pieza (devolución 0005, §4). Los métodos siguen la forma `<área>.<verbo>` del capítulo 02 (§2.6 y §7): todos son un **cambio menor** del puente (métodos nuevos y campos opcionales).

### 3.1 La configuración en dos capas

- **Problema.** Hoy la configuración se fija al compilar y no baja (Informe §2, `ConfiguracionDelCascaron.cs:6-11`); la tabla `configuracion` no sabe quién escribió cada valor (`Tablas.cs:101-106`, `DbSqlite.cs:281-298`).
- **Qué hace.** El servidor baja la configuración efectiva del equipo. El contenedor resuelve cada clave: fijo > usuario > sugerido > valor por defecto. El fijo se ve con un candado y «Lo definió el administrador: <motivo>» en todo lugar donde aparece. Un sugerido nuevo no pisa una elección del usuario. El tema nunca es fijable (README §3). Sin señal, rige la última configuración válida, sin vencimiento.
- **Cómo se activa.** Con la capacidad `config.managed` 1.0.0 del catálogo y el esquema de ajustes de la app (clave estable, tipo, valor por defecto, `fijable`, versión de alta y de retiro). Apagada, la app usa sólo valores por defecto y del usuario.
- **Puente.**
  - `config.get {claves?: string[]}` → `{ajustes: Ajuste[], version: {epoca, numero}}`. `Ajuste`: `clave`, `valor`, `modo: "fijo" | "sugerido" | "usuario" | "defecto"`, `motivo?`, `fecha?`. Clase SoloLocal.
  - `config.set {clave, valor}` → `{ajuste}`, o el error `AjusteFijo` con `motivo`. Es el mismo error que da `sync.setAutomatic` (tramo 1).
  - Evento `config.changed {claves, version}`, al aplicar en un punto seguro.
- **Teléfono.** Una tabla `ajustes` aparte de `configuracion` (clave, valor, modo, motivo, origen, época, número), la última configuración válida, las elecciones del usuario y el acuse pendiente.
- **Servidor.** `GET referencias/configuracion` por equipo → `{version: {epoca, numero}, vacia: bool, ajustes}`; una configuración vacía tiene que decir `vacia: true`, si no se rechaza (Q4). Recibe el acuse y marca «rechazó la configuración». La época sale del canal autenticado, no de la configuración.
- **Mínimo para la primera versión.** Esquema en el contenedor (Q5), las tres llamadas, la tabla `ajustes`, el acuse, la versión por época y los ajustes de K3-7.
- **Costo:** mediano. La bajada ya existe (`ClienteDelReceptor.cs:102-123`); lo nuevo es la tabla, la resolución, el candado y el acuse. **Si se descarta:** cada cambio de ajuste exige una versión nueva de la app, y el administrador no puede destrabar un equipo en el campo.

### 3.2 Los perfiles por etiqueta o para todos

- **Problema.** El PO pidió «aplicar configuraciones o perfiles de configuraciones según la etiqueta o a todos» (README §2).
- **Qué hace.** El administrador ordena las etiquetas; «todos» queda al fondo. El servidor resuelve clave por clave: para cada clave gana la etiqueta de más prioridad, salvo que un fijo de cualquier nivel le gana a un sugerido (Q1). Baja el resultado con el origen de cada ajuste; el teléfono nunca resuelve un perfil contra otro. Antes de aplicar, el panel muestra la diferencia de la configuración efectiva y cuántos equipos cambian; «todos», quitar una etiqueta, cambiar el orden o tocar la red, la sincronización o el envío piden una segunda confirmación (Q6). «Volver a la anterior» repone la versión previa.
- **Cómo se activa.** Es parte del panel; sin etiquetas, rige sólo «todos».
- **Puente.** Nada nuevo: el contenido ve el resultado por `config.get`.
- **Teléfono.** Nada nuevo. **Servidor.** Etiquetas, orden, perfiles por versión y la función pura de resolución, probada aparte.
- **Mínimo.** «Todos», etiquetas ordenadas, diferencia, segunda confirmación y «volver a la anterior». Los equipos de prueba que reciben primero, sólo como práctica documentada.
- **Costo:** mediano, casi todo en el panel. **Si se descarta:** un solo perfil para todos; no se puede probar un cambio en un grupo chico.

### 3.3 El reporte del equipo y lo que ve el administrador

- **Problema.** Hay una cola de reportes que nadie implementa ni recibe (`ColaDeReportes.cs:5-8`, `App.cs:29-31`); el panel no ve los equipos.
- **Qué hace.** Con cada contacto, por cualquier red (Q2, sujeto a K3-8), el teléfono sube un reporte chico, que nunca arrastra el plan ni los mapas: versión de la app y del contenido, configuración aplicada y claves rechazadas o desconocidas, última sincronización (hora del servidor), pendientes y desde cuándo, y fallas según K3-2. El panel lista los equipos con filtros por etiqueta, marca «este ajuste fijo no rige» donde el contenedor no conoce la clave y «N equipos con un contenedor menor que X». Reinstalar es un equipo nuevo; el panel ofrece «es el mismo equipo que…».
- **Cómo se activa.** Encendido con la pieza 3.1; los campos optativos, por app (K3-2).
- **Puente.** `device.report` → `{campos}`: el reporte tal como se envía, para la pantalla «qué ve la organización» (K3-9). Lectura, clase SoloLocal.
- **Teléfono.** El último reporte enviado. **Servidor.** `POST equipos/reporte`, idempotente, y la vista de equipos.
- **Mínimo.** Los campos de K3-2 con la sincronización; la vista y los dos avisos.
- **Costo:** chico a mediano. **Si se descarta:** el administrador no sabe qué configuración rige en cada teléfono ni cuál está atrasado.

### 3.4 La credencial del teléfono y la revocación

- **Problema.** El envío con la app cerrada con cuenta va en la primera versión con una credencial propia que sólo sube y el administrador puede revocar (devolución 0005, §5, pregunta 1). Hoy el receptor sin cuenta acepta sin token (`AutenticacionDelReceptor.cs:15-24`), y así revocar no tendría efecto.
- **Qué hace.** La credencial nace en el almacén de claves del teléfono, sólo sube a la bandeja y al reporte, y se revoca desde el panel. Con la pieza encendida, el receptor la exige (Q7). El rechazo nunca borra lo pendiente: el teléfono dice «tu equipo espera el alta; lo tuyo queda guardado» y el panel lista los «equipos esperando alta». Lo que sube entre la pérdida y la revocación queda marcado para revisión. Mientras un equipo no se pueda revocar, el panel lo dice.
- **Cómo se activa.** Por app, en el panel; transición con una fecha de corte y la lista de equipos sin credencial.
- **Puente.** `device.status` → `{credencial: "sinAlta" | "esperandoAlta" | "activa" | "revocada", salida?}`; evento `device.changed`.
- **Teléfono.** La clave privada, no exportable, y el estado. **Servidor.** Alta por código de un solo uso, lista de revocadas y auditoría de sólo agregar.
- **Mínimo.** Con cuenta, como fijó el PO; el modo sin cuenta según K3-12.
- **Costo:** mediano a grande (el alta sin persona es lo nuevo). **Si se descarta:** con cuenta no hay envío con la app cerrada, y un equipo perdido sigue subiendo.

### 3.5 La salida y la devolución del equipo

- **Problema.** La salida sin terminal de retiro (README §2).
- **Qué hace.** El dato verdadero es el registro del administrador en el panel: equipo, persona y fecha (Q8). La aceptación en el teléfono, si el PO la quiere (K3-4), se guarda sin señal con la hora local, sube después y nunca traba el trabajo; salta una alerta si quien acepta no es quien registró el administrador. La devolución muestra los pendientes (K3-5).
- **Cómo se activa.** Por app; apagada en Trayecto (el teléfono es del encuestador).
- **Puente.** `device.status` suma `salida?: {persona, desde}`.
- **Mínimo.** Sólo el registro del administrador. **Costo:** chico. **Si se descarta:** la oficina lleva la salida aparte, en papel.

### 3.6 El plan de trabajo que llega solo

- **Problema.** El agente en otra provincia recibe proyectos nuevos y trabaja sin señal (README §2).
- **Qué hace.** El plan baja como referencia, igualada sola al servidor en RelevamientoVial (devolución 0005, §5, pregunta 10). El plan viejo se conserva hasta que el nuevo esté completo y se cambia en un solo paso, en un punto seguro (Q3); el control de espacio cuenta las dos copias. El teléfono calcula «listo sin señal» por proyecto, lo avisa sin push y lo informa en el acuse; la oficina ve «salió sin plan listo» como alerta.
- **Cómo se activa.** Por app; en Trayecto, apagada.
- **Puente.** `plan.status` → `{proyectos: {id, version, listo, faltan?}[]}`; evento `plan.changed`.
- **Mínimo.** Pieza posterior a la primera versión (propuesta de K3-11), con la prueba de `Informe.md` §8.
- **Costo:** grande (mapas pesados, dos copias, cambio en un paso). **Si se descarta:** el plan nuevo se lleva en persona.

## 4. Las contradicciones entre voces, resueltas

Las de `Informe.md` §7, una por una.

| Tema | Cómo se resuelve | Por |
|---|---|---|
| Un valor inválido | El formato y la autenticidad se juzgan sobre el todo: si fallan, rige la última válida (S). Un valor inválido se rechaza sólo en su clave y las demás se aplican (C). El rechazo va en el acuse | K2-9 (refutador, fila 10) |
| Firma de la configuración | Sin firma propia en la primera versión: canal autenticado, par (época, número), equipo destino igual al propio y esquema (S) | K2-10 (refutador, fila 14; Q4) |
| Quién resuelve | Las dos: el servidor resuelve perfil contra perfil; el contenedor, administrador contra usuario | K2-11 (refutador, fila 4) |
| El modelo del teléfono | Va al PO, por app | K3-2 |
| Las fallas que suben | Va al PO; la propuesta es tipo y código, sin el mensaje | K3-2 |
| El reporte con la app cerrada | El reporte es un envío más de la bandeja: sale por el mismo camino y con la misma credencial que las filas | K2-12 |
| El texto de un ajuste fijo | Ya decidido: candado y «lo definió el administrador» (devolución 0004, pregunta 3, aceptada por el PO el 20/12/2026: «sí, va así»), con el motivo de README §1 | Ya decidido |

## 5. Decisiones técnicas con aviso

K2: las decide la mesa y se avisan al PO con un plazo para objetar de 48 horas desde que recibe el aviso. Ninguna se implementa antes de que venza.

| # | Decisión | Sale de |
|---|---|---|
| K2-1 | Precedencia clave por clave con etiquetas ordenadas y «todos» al fondo; un fijo le gana a un sugerido; función pura con su prueba | Q1 |
| K2-2 | La consulta y el reporte viajan en cualquier contacto, también con la sincronización apagada (al arrancar o volver al frente con red); tope de tamaño; sin contactos de fondo nuevos (el alcance de la red, K3-8) | Q2 |
| K2-3 | Lo nuevo se aplica en un punto seguro; el plan viejo se conserva hasta el nuevo completo | Q3 |
| K2-4 | Versión por (época, número), configuración vacía explícita, columna «rechazó la configuración» | Q4 |
| K2-5 | Esquema en el contenedor en la primera versión; el acuse dice qué claves no conoce; el panel marca «este ajuste fijo no rige» | Q5 |
| K2-6 | Diferencia, segunda confirmación y «volver a la anterior»; equipos de prueba como práctica documentada | Q6 |
| K2-7 | Con la pieza 3.4 encendida, el receptor exige la credencial; el rechazo no borra lo pendiente; transición por fecha de corte | Q7 (el modo sin cuenta, K3-12) |
| K2-8 | La salida es el registro del administrador; la aceptación, si existe, sube después y no traba | Q8 |
| K2-9 a K2-12 | Las cuatro de §4 | Informe §7 |
| K2-13 | Un sugerido nuevo no pisa la elección del usuario: se deduce de «sirve de valor inicial» (README §1) | Refutador, fila 15 |
| K2-14 | Se puede habilitar la salida de un equipo con el plan no listo: la salida nunca traba el trabajo (Q8, 5 de 5) y lo único nuevo es una alerta en el panel y en el teléfono. Es reversible y no toca alcance, dinero ni seguridad | K3-10, pasada a K2 con aviso |

## 6. Para el PO

Las 12 K3 del dictamen §3, pasadas por un filtro. **Salida:** «Ya decidido» si una frase del PO la contesta para este caso; «Confirmación» si sólo se infiere; «K2 con aviso» si la evidencia lleva a una sola respuesta reversible que no toca alcance, dinero, seguridad, lo público, equipos ni la experiencia que definió el PO; «Pregunta» en el resto.

**Todas contestadas el 2026-12-23** (`Mandato-2026-12-23.md`).

| K3 | Tema | Salida |
|---|---|---|
| K3-1 | Acción puntual con un ajuste fijo | Pregunta 1 |
| K3-2 | Datos que reporta el equipo | Pregunta 5 |
| K3-3 | Borrar lo confirmado al revocar | Pregunta 7 |
| K3-4 | Visto bueno de la salida | Confirmación C |
| K3-5 | Devuelto con pendientes | Confirmación D |
| K3-6 | Roles | Pregunta 4 |
| K3-7 | Ajustes de la primera versión y cuáles se fijan | Ya decidido en parte; Confirmación A |
| K3-8 | La consulta por los datos del encuestador | Pregunta 2 |
| K3-9 | «Qué ve la organización» y la ley | Pregunta 6 |
| K3-10 | Salida con el plan no listo | K2 con aviso (K2-14) |
| K3-11 | Piezas de la primera versión | Pregunta 3 |
| K3-12 | Credencial en el modo sin cuenta | Confirmación B |

**Ya decidido (K3-7, en parte).** Los ajustes de Trayecto: «la sincronización automática y con qué red, el tema y el tamaño de letra»; el tema no es fijable (devolución 0004, preguntas 3 y 5, aceptadas el 20/12/2026: «sí, va así»). Se suma el envío con la app cerrada (devolución 0005, pregunta 1).

### Confirmaciones

- **A (K3-7).** Creo que ya lo contestaste con «"sólo con wifi" como sugerencia que la persona puede cambiar» (respuesta delegada del 21/12/2026, sobre el valor por defecto del envío automático en Trayecto). ¿Vale para esto: que en Trayecto el administrador no pueda **fijar** la red del envío con la app cerrada, y en RelevamientoVial sí? Difiere en que aquello era el valor inicial, no si se puede bloquear. Para RelevamientoVial la mesa propone la lista de C-13 (voz C).
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
- **B (K3-12).** Creo que ya lo contestaste con «con la credencial propia del teléfono que sólo sube y el administrador puede revocar» (21/12/2026, sobre el envío con la app cerrada con cuenta). ¿Vale también para el modo sin cuenta, con un alta por código de un solo uso? Difiere en que hoy ese modo sube sin token y exigirla obliga a un alta y a una fecha de corte; si no, el panel dice «este equipo no se puede revocar» (disidencia de coherencia).
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
- **C (K3-4).** Creo que ya lo contestaste al contar que «el administrador habilita la salida del equipo desde el panel y le da el visto bueno al usuario» (relevamiento vial, sobre la salida sin terminal de retiro). ¿Vale para esto: alcanza con el panel y la aceptación en el teléfono es optativa? Difiere en que tu relato no dice si el usuario tiene que aceptar en el teléfono, y sin señal esa aceptación llega tarde.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
- **D (K3-5).** Creo que ya lo contestaste con «Sí, con motivo y firma, distinto de un completo» (respuesta delegada del 21/12/2026, sobre dar por cerrado un registro incompleto). ¿Vale para esto: un equipo devuelto con pendientes queda «devuelto con pendientes», con alerta, hasta que suban o el administrador los dé por perdidos con un motivo? Difiere en que aquello era un registro con una foto perdida, y esto es el equipo entero.
  - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.

### Preguntas

Ordenadas por lo que frenan: las dos primeras traban la configuración en dos capas. Ninguna tiene respuesta por defecto.

1. **¿El ajuste fijo bloquea también una acción puntual? (K3-1)**
   - *Historia:* el administrador fijó «sólo con wifi». El agente está en un hotel sin wifi, con datos móviles, y le falta un mapa de 800 MB; la oficina no puede destrabarlo porque el cambio llega con la próxima sincronización, que el mismo ajuste impide.
   - *Propuesta de la mesa:* el administrador elige, por ajuste, si permite «bajar esto ahora por datos» una vez. Se registra y se reporta.
   - *Da por sentado* que «fijo» bloquea cambiar el ajuste; *falta entender* si bloquea también hacer una excepción de una sola vez.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
2. **¿La consulta de configuración y el reporte pueden usar los datos móviles del encuestador? (K3-8)**
   - *Historia:* en Trayecto el teléfono y el abono son del encuestador, que eligió «sólo wifi» o apagó la sincronización; un perfil equivocado que corta la red deja a los equipos sin el arreglo por semanas.
   - *Propuesta de la mesa:* sí, con un tope de KB (por consulta o por día; los jurados difieren) y la pantalla «qué ve la organización» lo dice.
   - *Da por sentado* que la consulta es chica y nunca arrastra el plan; *falta entender* si gastar datos del encuestador, aunque sean pocos, es aceptable.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`. Suma la opción de red «lo maneja el sistema operativo», sin restricción propia de la app, que elige el administrador junto a «sólo con wifi» y las excepciones.
3. **¿Qué piezas de la gestión de equipos entran en la primera versión? (K3-11)**
   - *Historia:* la salida y el plan con mapas son las piezas más caras, y el dictamen no costea cada una.
   - *Propuesta de la mesa:* las dos capas, «todos» y las etiquetas ordenadas, el reporte, la revocación y el lote con Q6; la salida (sólo el registro) y el plan con mapas, después.
   - *Da por sentado* que las dos capas entran (capacidad del framework); *falta entender* cuánto de RelevamientoVial tiene que mostrar la primera versión.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
4. **¿Qué roles hay y qué puede cada uno? (K3-6)**
   - *Historia:* un equipo se pierde un domingo y el administrador no está.
   - *Propuesta de la mesa:* administrador, encargado y lector. El encargado de una etiqueta revoca y aplica perfiles sólo a su etiqueta, y queda en la auditoría; «todos» y el orden de las etiquetas, sólo el administrador.
   - *Da por sentado* que hay más de un administrador posible; *falta entender* cuánto se le delega al encargado.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
5. **¿Qué datos del equipo se reportan, por app? (K3-2)**
   - *Historia:* el teléfono de Trayecto es del encuestador, y el mensaje de una falla puede arrastrar lo que respondió un encuestado.
   - *Propuesta de la mesa:* la lista «Sí» de S 2.6; el modelo, encendido en RelevamientoVial y apagado en Trayecto; las fallas con tipo y código, sin el mensaje ni la pila, salvo un diagnóstico pedido que la persona ve.
   - *Da por sentado* que versión, sincronización y configuración se reportan; *falta entender* dónde está el límite con la persona en un teléfono propio.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.
6. **¿Va la pantalla «qué ve la organización» con la lectura del art. 5 de la Ley 25.326? (K3-9)**
   - *Historia:* el encuestador usa su teléfono y la organización recibe datos de él.
   - *Propuesta de la mesa:* la pantalla y la lectura de S 2.6, con la confirmación de un abogado como pedido aparte.
   - *Da por sentado* que hace falta un aviso; *falta entender* si la lectura legal la confirma un abogado antes de publicar.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`. La confirmación de un abogado es un pedido aparte, con su costo, que decide el PO.
7. **¿Se borra lo que el receptor ya confirmó cuando se revoca la credencial? (K3-3)**
   - *Historia:* un encuestador deja la organización, o le roban el teléfono, y quedan respuestas de terceros.
   - *Propuesta de la mesa:* sí, como un retiro selectivo («Retire» de Intune); lo pendiente no se borra.
   - *Da por sentado* que lo pendiente se conserva; *falta entender* si borrar en el teléfono lo ya confirmado es lo que querés, porque no se puede deshacer.
   - **Respuesta del PO (2026-12-23):** sí, como propone la mesa. Ver `Mandato-2026-12-23.md`.

## 7. Lo que queda afuera

- La firma propia de la configuración (segunda versión, si el canal autenticado no alcanza).
- El esquema declarado por el contenido (segunda familia de Q5).
- La ubicación y el borrado remoto del equipo perdido, fuera de K3-3.
- La prueba en un teléfono (`Informe.md` §8): se diseñó y se corre después.
