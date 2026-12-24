---
doc_id: FC-ADR-0005
doc_type: proceso
title: ADR-0005 — Configuración remota con bloqueo y gestión de equipos
description: El administrador configura los teléfonos desde el panel, fija o sugiere cada ajuste por etiqueta o para todos, ve cada equipo, revoca su credencial y registra su salida; el plan de trabajo baja solo, después.
status: borrador
origin: ia-generated
confidence: media
owner: UICascaron
last_review: 2026-12-23
audience: [humano, agente]
traces: [FC-DECISIONES, FC-ADR-0004, FC-ADR-0002]
---

# ADR-0005 — Configuración remota con bloqueo y gestión de equipos

**Estado:** borrador · **Fecha:** 2026-12-23

> Pasa a `Decisiones/` cuando sus K2 hayan cumplido el plazo de aviso: las K3 ya tienen respuesta del PO. Sale del expediente 0004 de la documentación de UICascaron: los contratos están en su `Propuesta.md` §3 y las fuentes en su `Informe.md`. No contradice el ADR-0004: la configuración baja con la sincronización y `sync.setAutomatic` contesta `AjusteFijo` si el ajuste está fijo.

## Índice

1. [Contexto](#1-contexto)
2. [Decisión](#2-decisión)
3. [Reglas](#3-reglas)
4. [Consecuencias](#4-consecuencias)
5. [Riesgos](#5-riesgos)
6. [Pendiente para pasar a Decisiones](#6-pendiente-para-pasar-a-decisiones)

Palabras: K2 es una decisión técnica de la mesa, con aviso al PO y plazo para objetar; K3 la decide el PO. **Fijo** es un valor que impone el administrador y la persona no cambia; **sugerido**, un valor inicial que la persona puede cambiar.

## 1. Contexto

- **La configuración se fija al compilar y no baja** (`ConfiguracionDelCascaron.cs:6-11`); la tabla `configuracion` no sabe quién escribió cada valor (`Tablas.cs:101-106`).
- **El panel no ve los equipos:** hay una cola de reportes que nadie implementa ni recibe (`ColaDeReportes.cs:5-8`).
- **El receptor sin cuenta acepta sin token** (`AutenticacionDelReceptor.cs:15-24`): revocar un equipo perdido no tendría efecto. El PO fijó que el envío con la app cerrada con cuenta va en la primera versión con una credencial propia del teléfono que sólo sube y se revoca (la sesión de la persona sigue el ADR-0002).
- El PO pidió aplicar configuraciones o perfiles por etiqueta o a todos, registrar la salida del equipo sin terminal de retiro y que el agente en otra provincia reciba proyectos nuevos y trabaje sin señal.

## 2. Decisión

Cada fila es una pieza que se enciende por app; los métodos nuevos son un cambio menor del puente.

| Pieza | Qué decide | Clase | Estado |
|---|---|---|---|
| **Configuración en dos capas** (§3.1) | El servidor baja la configuración efectiva; el contenedor resuelve fijo > usuario > sugerido > defecto; el fijo se ve con candado y motivo; sin señal rige la última válida; el tema nunca es fijable. Se enciende con `config.managed` 1.0.0 | K2-3, K2-4, K2-5, K2-13, K2-21, K2-22 | K3 contestadas |
| **Perfiles por etiqueta o para todos** (§3.2) | El servidor resuelve clave por clave; el teléfono nunca resuelve un perfil contra otro | K2-1, K2-6 | K3 contestadas |
| **Reporte del equipo** (§3.3) | Un reporte chico en cada contacto, sin plan ni mapas; vista de equipos con sus avisos; reinstalar es un equipo nuevo | K2-2, K2-5 | K3 contestadas |
| **Credencial y revocación** (§3.4) | Nace en el almacén de claves del teléfono, sólo sube y se revoca desde el panel | K2-7 | K3 contestadas |
| **Salida y devolución** (§3.5) | Manda el registro del administrador. Apagada en Trayecto | K2-8, K2-14 | K3 contestadas |
| **Plan que llega solo** (§3.6) | Referencia igualada sola, con «listo sin señal» por proyecto. Apagada en Trayecto | K2-3 | Después de la primera versión (respuesta 3) |

## 3. Reglas

1. **K2-1.** Precedencia clave por clave con etiquetas ordenadas y «todos» al fondo; un fijo de cualquier nivel le gana a un sugerido; función pura con su prueba.
2. **K2-2.** La consulta y el reporte viajan en cualquier contacto, aun con la sincronización apagada, con tope de tamaño y sin contactos de fondo nuevos.
3. **K2-3.** Lo nuevo se aplica en un punto seguro; el plan viejo se conserva hasta que el nuevo esté completo.
4. **K2-4.** La versión es el par (época, número); la configuración vacía se dice explícita; el servidor marca «rechazó la configuración».
5. **K2-5.** El esquema vive en el contenedor en la primera versión; el acuse dice qué claves no conoce y el panel marca «este ajuste fijo no rige».
6. **K2-6.** Diferencia de la configuración efectiva, segunda confirmación y «volver a la anterior»; los equipos de prueba, como práctica documentada.
7. **K2-7.** Con la pieza de credencial encendida, el receptor la exige; el rechazo no borra lo pendiente; la transición va por fecha de corte.
8. **K2-8.** La salida es el registro del administrador; la aceptación en el teléfono, si existe, sube después y no traba.
9. **K2-9 a K2-12.** Las cuatro de la Propuesta §4.
10. **K2-13.** Un sugerido nuevo no pisa la elección del usuario.
11. **K2-14.** Se puede habilitar la salida con el plan no listo; sólo suma una alerta en el panel y en el teléfono.
12. **K2-15 a K2-20 (Panel y eventos).** Las seis de `Panel-Y-Eventos/Propuesta.md` §3:
    - el acceso a la configuración se abre o se cierra y lo niega el contenedor, sin alcanzar el tema ni lo que nunca se bloquea;
    - la excepción de un equipo es una etiqueta de un solo miembro;
    - el panel muestra cinco estados mínimos de la configuración;
    - el acuse va por número de secuencia, con topes y un contador de descartes;
    - el reporte tiene un camino aparte cuando la sincronización falla;
    - debajo de la API 30 no se construye otro camino de captura.
13. **Respuesta 5 del PO (Panel y eventos).** Ninguna falla sale del equipo con texto libre ni con la pila, salvo un diagnóstico pedido que la persona ve y acepta antes de enviarlo (`Panel-Y-Eventos/Propuesta.md` §2.7). La captura actual, que guarda el mensaje y el detalle crudos (`Demo/src/UICascaron.Core/Fallas/CapturaDeFallas.cs:42-44`), se corrige con la implementación del reporte del equipo.
14. **Respuestas 8 y 9 del PO (Panel y eventos).** La capa «usuario» va por cuenta: otra cuenta en el mismo equipo no ve ni hereda lo que eligió la anterior. Nunca se bloquean el tamaño de letra, «qué ve la organización», la versión de la app, el diagnóstico, el cierre de sesión ni el idioma; el tema, el tamaño de letra y el idioma no son fijables. Dos K2 de la implementación, con aviso:
    - **K2-21.** En el modo sin cuenta, las elecciones son de la instalación: las usa quien tenga el equipo, y reinstalar las borra.
    - **K2-22.** Las elecciones de la cuenta suben al servidor y bajan en otro equipo sólo donde la app muestra las elecciones en el panel (confirmación F: RelevamientoVial sí, Trayecto no). Donde no, quedan en el teléfono, guardadas por cuenta.

## 4. Consecuencias

- Cambiar un ajuste deja de exigir una versión nueva de la app, y el administrador puede destrabar un equipo en el campo, con la acción puntual que permita el administrador (respuesta 1).
- El teléfono suma la tabla `ajustes`, aparte de `configuracion`, y el acuse; el servidor, la resolución por etiquetas, la vista de equipos y una auditoría de sólo agregar.
- El contenido ve todo por `config.get`, `device.report`, `device.status` y `plan.status`.
- Con la credencial encendida, un equipo sin alta queda «esperando alta» con lo suyo guardado.

## 5. Riesgos

- **Un perfil equivocado para todos** puede cortar la red que traería el arreglo: lo frenan K2-2 y K2-6.
- **Un contenedor viejo no conoce una clave fija:** el ajuste no rige; el panel lo marca (K2-5).
- **Datos de la persona en un teléfono propio** (Trayecto): un mensaje de falla puede arrastrar lo que respondió un encuestado; lo acotan las respuestas 5 y 6, y la lectura legal de un abogado es un pedido aparte que decide el PO.
- **El alta sin persona** es lo más caro de la credencial; mientras un equipo no se pueda revocar, el panel lo dice.
- **El plan con mapas** ocupa dos copias hasta el cambio.

## 6. Pendiente para pasar a Decisiones

**K2:** se avisan al PO con 48 horas para objetar desde que recibe el aviso. Ninguna entra al framework antes: el código puede esperar en un PR sin fusionar.

**Preguntas al PO de la primera parte:** las siete preguntas y las cuatro confirmaciones de la Propuesta §6 tienen respuesta, «sí, como propone la mesa», del 2026-12-23 (`Mandato-2026-12-23.md`). La pregunta 2 suma la opción de red «lo maneja el sistema operativo».

**Preguntas al PO de Panel y eventos:** las confirmaciones E a I y las preguntas 8 a 12 de `Panel-Y-Eventos/Propuesta.md` §4 tienen respuesta del 2026-12-23 (`Mandato-2026-12-23.md`, mensaje 3): la 8, por cuenta y no por equipo; la 9 suma el idioma; el resto, como propone la mesa.

**Avisos:** las K2-1 a K2-14 vencen el viernes 2026-12-25 a las 09:30; las K2-15 a K2-20, ese día a las 19:00; las K2-21 y K2-22, el sábado 2026-12-26 a las 09:05 (el PO recibió el aviso el jueves 2026-12-24 a las 09:05).

Pasa a `Decisiones/` cuando venzan los tres avisos sin objeción. Si una K2 recibe objeción, pasa sin ella y la K2 vuelve a la mesa.
