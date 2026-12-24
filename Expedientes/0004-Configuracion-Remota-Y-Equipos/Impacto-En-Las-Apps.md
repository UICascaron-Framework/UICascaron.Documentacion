# Impacto en las apps · expediente 0004

> Qué cambia en Trayecto, RelevamientoVial, la guía 7 de la serie de guías de estudio y el panel con lo que decidieron la mesa y el PO (entrega 4 del README). Se lee sin la Propuesta.

## Índice

0. Palabras · 1. Trayecto · 2. RelevamientoVial · 3. La guía 7 · 4. El panel · 5. Orden · 6. Tabla

## 0. Palabras

| Palabra | Qué quiere decir |
|---|---|
| **Fijo** | Ajuste del administrador que el usuario ve con candado y el motivo, y no puede cambiar. |
| **Sugerido** | Ajuste del administrador que sirve de valor inicial; el usuario lo cambia. |
| **Capa** | Administrador o usuario. Rige fijo > usuario > sugerido > valor por defecto. La del usuario va **por cuenta**, no por equipo (respuesta 8 del PO). |
| **Pieza** | Característica que se enciende o se apaga por app. |
| **K2 / K3** | Decisión técnica de la mesa con aviso al PO / decisión de producto del PO. |

Para las dos apps rige: el tema, el tamaño de letra, «qué ve la organización», la versión, el diagnóstico, el cierre de sesión y el idioma nunca se bloquean, y lo hace cumplir el contenedor (respuesta 9). Un equipo cerrado se destraba sólo desde el panel, sin contraseña en el QR (respuesta 10). Sin señal rige la última configuración válida. La red del envío ofrece «sólo con wifi», «con cualquier red» y «lo maneja el sistema operativo» (Mandato §2), y el administrador puede permitir una excepción de una sola vez por datos (respuesta 1).

## 1. Trayecto

**Se encienden:** las dos capas; el envío con la app cerrada, **apagado por defecto** y con la red **sólo sugerida**, no fijable (README §3; confirmación A); el reporte del equipo **sin el modelo** (respuesta 5); la pantalla «qué ve la organización», que dice que la consulta y el reporte usan los datos móviles del encuestador con un tope de KB (respuestas 2 y 6); la revocación con retiro selectivo, que no borra lo pendiente (respuesta 7).
**No se encienden:** «volver a lo sugerido» (confirmación E); mostrar en el panel lo que eligió la persona (F); la salida y el plan (README §6 los da sólo a RelevamientoVial).

**Qué cambia.** En la maqueta de ajustes (VIEW-09, `maqueta/app-ajustes.html`) faltan el envío con la app cerrada con sus tres opciones de red, el idioma y la entrada a «qué ve la organización»; «Letra grande» queda sugerida y nunca puede pasar a fija. En `CDD/Intake.md` §4.1, D12 (dos capas) y D16 (tema) siguen; falta una regla para el envío con la app cerrada y otra para lo que nunca se bloquea.
**Qué no cambia.** El tema lo elige el usuario; el período y los datos personales siguen fijos; el alta por código de un solo uso (D18).
**Falta.** Si Trayecto usa el modo sin cuenta, la credencial le exige un alta (confirmación B) `[SIN VERIFICAR]`: su Intake no lo dice.

## 2. RelevamientoVial

**Se encienden:** las dos capas; el envío con la app cerrada, **encendido por defecto** y con la red **fijable** (README §3; A); «volver a lo sugerido» (E); las elecciones de la persona en el panel (F); el modelo en el reporte (respuesta 5); la credencial y la revocación; después de la primera versión, la salida y el plan que llega solo (respuesta 3).
**Salida:** el dato verdadero es el registro del administrador; la aceptación en el teléfono es optativa (C); un equipo devuelto con pendientes queda «devuelto con pendientes», con alerta (D).

**Qué cambia.** El Intake normalizado (glosario y §4: custodia del equipo, plan de trabajo) no nombra el idioma ni «qué ve la organización». Su «tema claro de alto contraste» del uso en el campo pasa a ser el tema con el que arranca, no un bloqueo. Que la capa del usuario vaya por cuenta resuelve el equipo que pasa a otra persona.
**Qué no cambia.** La custodia sin terminal de retiro y «sin configuración en el campo»: se logra con ajustes fijos y la configuración cerrada.
**Falta.** Qué equipos van con la configuración cerrada `[SIN VERIFICAR]`: ninguna fuente fija un valor por app.

## 3. La guía 7

Hoy enseña la bandeja de salida (T-N13.6.2), las clases de acción y los estados de red (T-N13.6.4) y la sesión (T-N13.6.5). No enseña la configuración en dos capas, el candado con su motivo, el `config.set` negado con el motivo, lo que nunca se bloquea ni el envío con la app cerrada. **Propuesta a su dueño:** un tema en la unidad «Sin red y con cuenta» con las dos capas y el orden de resolución, la red del envío con sus tres opciones y Trayecto y RelevamientoVial como casos opuestos. Lo demás de la guía no cambia.

## 4. El panel

**Entra:** perfil «todos» y etiquetas ordenadas, con la diferencia de la configuración efectiva, una segunda confirmación para «todos» y «volver a la anterior»; el acceso `abierta` y `cerrada` (`solo_lectura`, después); «volver a lo sugerido», una clave por vez, con aviso y registro, como pieza por app; la lista de excepciones de un equipo (el vencimiento, después); los estados Aplicado, Pendiente, Rechazado, No rige y «sin contacto desde»; los eventos con catálogo, orden, topes, contador de descartes y 90 días de retención (respuesta 12); `instalacion.id` en el registro de notificaciones (11); los roles administrador, encargado y lector, con el encargado limitado a su etiqueta (respuesta 4; I); «equipos esperando alta».
**Después:** el diagnóstico pedido desde el panel (hoy, envío a mano); la vista que cruza las dos fuentes cuando falla la sincronización; «el contenido no la usa».
`[SIN VERIFICAR]`: los nombres de estados tomados de Intune, la reinstalación con excepciones, qué guarda el servicio de notificaciones; los topes de 16 y 64 KB son supuestos que se miden antes de fijarlos.

## 5. Orden

1. La configuración en dos capas: esquema en el contenedor, `config.set` negado con el motivo, lo que nunca se bloquea, el envío con la app cerrada por app y el acceso abierta o cerrada.
2. En la misma primera versión (respuesta 3): perfiles por etiqueta o para todos, el reporte y sus eventos, la credencial con la revocación y el lote con su confirmación.
3. Después: la salida (sólo el registro) y el plan que llega solo, en RelevamientoVial.

No hay plazos fijados.

## 6. Tabla

| Pieza | Trayecto | RelevamientoVial | Guía 7 | Panel |
|---|---|---|---|---|
| Dos capas | Sí | Sí | Tema nuevo (propuesta) | Fijo o sugerido con motivo |
| Envío con la app cerrada | Apagado; red sugerida | Encendido; red fijable | Tema nuevo (propuesta) | Por app |
| Volver a lo sugerido | No | Sí | — | Clave por vez, con registro |
| Elecciones de la persona en el panel | No | Sí | — | Según la app |
| Modelo en el reporte | No | Sí | — | Columna por app |
| Lo que nunca se bloquea | Sí | Sí | Tema nuevo (propuesta) | No ofrece fijarlo |
| Perfiles por etiqueta o todos | Sí | Sí | — | Primera versión |
| Credencial y revocación | Sí (modo sin cuenta `[SIN VERIFICAR]`) | Sí | — | Esperando alta, revocar |
| Salida y devolución | No | Después | — | Registro, después |
| Plan que llega solo | No | Después | — | — |
