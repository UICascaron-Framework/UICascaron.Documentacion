# 0002 · Publicación del framework y sus PoC

- **Tarea:** 81 (plan Creacion-UICascaron 1.3). **Fases:** 1039 (barrido, sólo lectura) y 1045 (publicación).
- **Fecha:** 2026-12-06.
- **Estado:** cerrado el 2026-12-06. UICascaron, EncuestaMovilidadUrbana, .github y UICascaron.Documentacion son públicos (§5).

## Índice

1. [Pedido del PO](#1-pedido-del-po)
2. [Barrido de la fase 1039](#2-barrido-de-la-fase-1039)
3. [Respuesta del PO al barrido](#3-respuesta-del-po-al-barrido)
4. [Qué se arregló antes de publicar](#4-qué-se-arregló-antes-de-publicar)
5. [Publicación](#5-publicación)

## 1. Pedido del PO

El PO lo dijo el 6/12 en la consola de Mi-Claudia, y Mi-Claudia lo transmitió. INFRA lo verificó en el transcripto.

| Hora | Palabras del PO | Qué decide |
|---|---|---|
| 15:59 | «ahora me quede pensando que yo quería a UICascaron como framework publico» | UICascaron, público |
| 16:01 | «pero tambien las PoC deberan estar publcias, al menos EncuestaMovilidadUrbana - el EncuestaMovilidadUrbana.Documentacion lo podriamos dejar privado» | las PoC, públicas; sus complementarios, privados |
| 16:10 | «y si vamos a hacerlos publicos incluyendo sus dos PoC, la de la encuesta de movildiad urbana y la de relevamiento vial» | el framework y las dos PoC, públicos |
| 18:19 | UICascaron.Documentacion pasa a un repo público nuevo, sin historia («total no importa el historial») | lo rehízo Mi-Claudia |
| 18:20 | «usar el nombre del host en vez de la ip» | regla 10 |
| 18:29 | «decile a UICascaron que se diseñe una portada y lo anote como tarea , que sea publica» | .github, público; la portada es la fase 1051 |

**Criterio de saneo del PO.** Se quita, también de la historia, sólo lo peligroso:
- secretos;
- cómo llegar a la infraestructura viva (IP, dominios o puertos de producción, usuarios SSH, direcciones de la red interna);
- datos de terceros;
- lo comercial de terceros.

Se conservan las rutas, los enlaces a repos privados, los folios, los expedientes y los nombres de máquinas. No se estiliza nada.

## 2. Barrido de la fase 1039

**Método.** Fue sólo de lectura, y cubrió:
- la historia completa de UICascaron, EncuestaMovilidadUrbana, .github y UICascaron.Documentacion, en espejos con `refs/pull/*`, con un guion propio que revisó todos los blobs, los mensajes y las identidades;
- los metadatos de GitHub: issues y PR con comentarios, logs de Actions, `activity`, releases y artifacts;
- un workflow de tres agentes: un barrido del contenido, otro de la historia y los metadatos, y un refutador.

**Hallazgos.**

| Qué | Dónde | Clasificación del barrido |
|---|---|---|
| Secretos | ninguno: no hay clave privada, token ni cadena de conexión; `publica-demo.pem` es la clave pública de la demo; los usuarios del realm de Keycloak de demostración tienen contraseñas `demo-*` | — |
| IP y dominios | en UICascaron sólo aparecen 203.0.113.x (rango de documentación), loopback y números de versión; en UICascaron.Documentacion estaba la IP del tailnet de i9dev | la de Documentacion, peligrosa |
| Correo personal del PO | autor y committer de 19 commits de UICascaron y de 2 de UICascaron.Documentacion | peligroso, según la lectura literal del criterio |
| Id del archivo de Drive con el instalador de Xcode | `Demo/ci/receta/ios/versiones.env` | peligroso, si el archivo estaba compartido por enlace |
| Repos nombrados | hdcm-dev/Lab-Documentos, hdcm-dev/Lab-Documentos.Documentacion y hdcm-dev/Lab-E2E.WebBlazor | públicos: no hay privados nombrados |
| Personas y clientes | no hay teléfonos, DNI, CUIT, clientes ni contratos; BNA+ y Mercado Libre aparecen como apps de referencia | — |

**Propuesta del conductor.** Por el correo, propuso un repo nuevo con la historia reescrita, porque los `refs/pull/*` de los PR cerrados no se pueden borrar.

## 3. Respuesta del PO al barrido

El 6/12, a las 17:54 y a las 17:56, en la consola de Mi-Claudia:

> «mi correo persona es publico, todo el mundo lo conoce , cual es el problema, hoy una clave ?»
>
> «claro que no representa peligro mi correo personal lo conoce media galaxia , y sobre el id del xcode tampoco importa es publico, se lo puede bajar quien quiera»

Con eso, el correo y el id de Xcode no son peligrosos: no se reescribe la historia ni se crea un repo nuevo para UICascaron. La IP del tailnet de UICascaron.Documentacion pasó a «i9dev» cuando Mi-Claudia rehízo ese repo (§1, 18:19).

## 4. Qué se arregló antes de publicar

- **UICascaron, PR #3:**
  - los textos que llamaban privado al repo del expediente 0001 o a `Framework-APP.md`;
  - los workflows citados, que se atribuyen a `hdcm-dev/Lab-Documentos`;
  - la nota de runners para repos públicos, en la guía 06 y en Developer-Guide;
  - `THIRD-PARTY-NOTICES.md` por la semilla de la demo.
- **.github, PR #1:**
  - el perfil al día: Documentacion ya no figura privado;
  - la primera CI (`Verificar`), con enlaces relativos y ningún enlace con IP.
- **EncuestaMovilidadUrbana:** limpio, sin cambios.

## 5. Publicación

| Paso | Condición de INFRA |
|---|---|
| Antes de cambiar la visibilidad | el grupo de runners de la organización no admite repos públicos (`allows_public_repositories=false`), y ningún workflow usa `pull_request_target` ni `workflow_run` |
| Después | los workflows de PR pasan a runners de GitHub, con `permissions: contents: read` y sin secretos; el runner propio queda para los privados |

**Lectura final.** Antes del cambio:
- se volvió a pasar el guion de barrido sobre los main fusionados;
- leyó todo un agente que no redactó nada, con el criterio del PO;
- no apareció ningún bloqueante: veredicto «publicar».

**Resultado (6/12, 19:37).**

| Repo | Visibilidad | CI |
|---|---|---|
| UICascaron | pública | `Compuerta` en `ubuntu-24.04`, con el SDK de `Demo/global.json`, `contents: read` y sin credenciales persistidas (PR #4 y #5) |
| EncuestaMovilidadUrbana | pública | todavía sin workflows |
| .github | pública | `Verificar` en `ubuntu-24.04` (PR #2) |
| UICascaron.Documentacion | pública, sin historia (la rehízo Mi-Claudia, 18:19) | `Verificar` en `ubuntu-24.04` |
| EncuestaMovilidadUrbana.Documentacion | privada, por decisión del PO (16:01) | runner propio `ci-hdcm` |

**Hallazgo al pasar a runners de GitHub.** En los PR, la compuerta comparaba contra una base vacía desde la fase 1038:
- usaba `FC_BASE_REF=main`, y en el checkout de un PR sólo existe `origin/main`;
- el PR #5 lo corrige con `origin/<base>`.

**Lo que queda.**
- **La portada de la organización:** fase 1051, el lun 7/12.
- **RelevamientoVial:** pública desde que se cree, con su propio pase.
