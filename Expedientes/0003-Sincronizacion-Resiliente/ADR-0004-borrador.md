---
doc_id: FC-ADR-0004
doc_type: proceso
title: ADR-0004 — Sincronización resiliente y paquete completo
description: La bandeja de una app de UICascaron sigue avisando o enviando con la app cerrada, la sincronización sube y baja con un comprobante en la hora del servidor, un registro cuenta sólo cuando el servidor lo tiene completo y los adjuntos grandes suben con topes medidos y, después, por partes.
status: borrador
origin: ia-generated
confidence: media
owner: UICascaron
last_review: 2026-12-21
audience: [humano, agente]
traces: [FC-DECISIONES, FC-ADR-0002, FC-TEM-07]
---

# ADR-0004 — Sincronización resiliente y paquete completo

**Estado:** borrador · **Fecha:** 2026-12-21

> Pasa a `Decisiones/` cuando sus K3 tengan respuesta del PO y sus K2 hayan cumplido el plazo de aviso. Sale del expediente 0003 de la documentación de UICascaron: el detalle está en su `Propuesta.md` y las fuentes en su `Informe.md`.

## Índice

1. [Contexto](#1-contexto)
2. [Decisión](#2-decisión)
3. [Reglas](#3-reglas)
4. [Consecuencias](#4-consecuencias)
5. [Riesgos](#5-riesgos)
6. [Pendiente para pasar a Decisiones](#6-pendiente-para-pasar-a-decisiones)

Palabras: K2 es una decisión técnica de la mesa, con aviso al PO y plazo para objetar; K3 la decide el PO. **Dueño de una fila** es la identidad con que se creó: el usuario de la cuenta o, en el modo `Dispositivo`, el teléfono.

## 1. Contexto

- **La bandeja corre sólo con la app viva** (`Demo/src/UICascaron.Shell/Sync/SincronizadorDelOutbox.cs:92`, `:105-119`). Con cuenta, el token de renovación vive en memoria o sellado con la huella (`Demo/src/UICascaron.Shell/Auth/SesionDelUsuario.cs:17-20`; ADR-0002): un trabajo de fondo sin pantalla no puede enviar.
- **El receptor acepta la respuesta antes que sus fotos** y la lista como aceptada; no hay manifiesto ni estado incompleto (`Demo/tools/UICascaron.Receptor/RecepcionDeRespuestas.cs:96-98`, `:121-129`). El teléfono borra cada foto al ser aceptada (`Demo/src/UICascaron.Core/Fotos/AlmacenDeFotos.cs:124-130`): si el servidor la pierde, no hay con qué reponerla.
- **Una fila de una versión retirada va a carta muerta** con la fecha de llegada (`RecepcionDeRespuestas.cs:157-158`): un dato válido se pierde por llegar tarde.
- **La hora del teléfono decide** el vencimiento de la sesión (`Demo/src/UICascaron.Core/Auth/Oidc.cs:131-135`; `SesionDelUsuario.cs:284`) y el comprobante.
- **Un tope de 20 s igual para JSON y fotos** (`Demo/src/UICascaron.Shell/Sync/ClienteDelReceptor.cs:41`): en red lenta una foto grande puede no terminar nunca.
- El PO pidió sincronización manual siempre y automática configurable, un comprobante «Datos sincronizados» que diga lo que subió y lo que bajó, y que no queden datos de un formulario sin sus imágenes.

## 2. Decisión

| Capacidad | Qué hace | Primera versión | Estado |
|---|---|---|---|
| **Bandeja con la app cerrada** | Un solo trabajo de fondo de WorkManager con condición de red. En `Dispositivo` envía; con cuenta cuenta lo pendiente y avisa; avisa también la sesión vencida | Sí, con aviso y permiso de notificaciones comprobado | K3 1 abierta; K2-6, K2-10 |
| **Sincronización con comprobante** | `sync.run`, `sync.status`, `sync.setAutomatic`, evento `sync.changed`; sube y baja; comprobante en la hora del servidor | Sí | K3 2 y 10 abiertas; K2-3 |
| **Paquete completo** | Manifiesto con id, tipo, bytes y SHA-256; estados del servidor `Incompleto`, `Completo`, `VersionRetirada`, `CartaMuerta`; `Enviada` con el `Completo` | Sí, porque el audio llega en la primera versión | K2-1, K2-8, K2-9 |
| **Subida reanudable** | Por partes, debajo del PUT del adjunto | Antes: topes separados, vigía de «sin avance» y contador de intentos. La reanudable, para el video | K3 8 abierta; K2-4, K2-12 |

El puente pasa de 2.4.0 a 2.5.0, **cambio menor**: métodos nuevos (`sync.*`, `notifications.status`, `notifications.request`), la capacidad `notifications.local` 1.0.0 con `POST_NOTIFICATIONS`, y campos opcionales en `outbox.status`, `outbox.changed` y `EstadoDeEnvio` (`otrosDuenos`, `segundoPlano`, `adjuntos`, el estado `enRevision`). `EstadoDeEnvio` todavía es propuesta del capítulo 02 §2.8; el valor nuevo entra antes de implementarlo.

## 3. Reglas

1. Un registro cuenta sólo cuando el servidor tiene sus datos y todos sus adjuntos con los bytes y la huella del manifiesto. Lo deduce el servidor, nunca una marca del cliente.
2. Un adjunto aceptado se borra del teléfono recién con el `Completo` del servidor; la marca `.ok` sigue evitando la resubida.
3. El contenedor manda cada fila tal como se guardó, sin pasarla por el contenido nuevo, y conserva toda definición con filas pendientes.
4. Una falla de red reintenta sin límite y nunca manda una fila a carta muerta; sólo un rechazo del receptor lo hace.
5. Comprobante, panel y vencimiento de la sesión usan la hora del servidor, con el desfase del encabezado `Date`. El reloj nunca bloquea la captura.
6. Ningún aviso depende sólo de una notificación: sin el permiso, la app y Diagnóstico muestran «sin avisos».
7. La bandeja no usa un servicio `dataSync` ni pide la exención de batería.
8. «Sólo lo `Completo` cuenta» entra como campo nuevo o versión nueva de `GET /respuestas`; `aceptadas` no cambia de sentido.
9. Las cifras de los topes, del desfase y del reintento tras un cambio de red se miden en la prueba del expediente (escenarios E3, E5 y E6, en un teléfono real) antes de fijarlas.

## 4. Consecuencias

- Una foto o un audio que el servidor perdió se repone desde el teléfono, a cambio de espacio: la app avisa con un umbral.
- La persona ve «recibida, en revisión» en lugar de perder una encuesta de una versión retirada, y el administrador ve los incompletos con lo que les falta.
- Con cuenta, en la primera versión, la app cerrada no envía: avisa. El trabajo de fondo mejora la entrega pero no la garantiza (Doze, App Standby).
- El receptor didáctico suma estados, manifiesto y `{estado, faltan}`: es API pública y se versiona.

## 5. Riesgos

- **El paso a `Completo` con varias instancias del receptor** no está diseñado ni tiene dueño.
- **Cómo obtiene un trabajo de WorkManager los servicios de MAUI sin pantalla** está `[SIN VERIFICAR]`; iOS no se miró.
- **El protocolo de la subida reanudable** está `[SIN VERIFICAR]`.
- **Una credencial del teléfono** (diseño de la segunda versión, K3 1) dejaría subir con esa cuenta a quien robe el teléfono.

## 6. Pendiente para pasar a Decisiones

- **K3 del PO** (`Propuesta.md` §6): las 14 preguntas, en especial la 1 (envío con la app cerrada con cuenta), la 3 (versión retirada), la 6 (quién tomó el dato en `Dispositivo`), la 7 (teléfono sin espacio) y la 8 (duración máxima del audio).
- **K2 con aviso** (`Propuesta.md` §5): K2-1 a K2-12, con el plazo de aviso cumplido y sin objeción, o con la objeción resuelta.
