# R-0004 · Los guiones de la demo publican el receptor y el emisor en todas las interfaces

- **Lo abrió:** la línea de base con E02 (tarea 81, fase 534, T1-4), no un ejemplo.
- **Versión:** repo UICascaron, rama `t1-4/linea-de-base-e02` sobre `daf8b9a`; todavía no hay paquetes.
- **Estado:** abierto en parte. `guion.sh` ya tiene `FC_PUBLICAR_EN` (servir publica en esa IP y en 127.0.0.1, para la espera de salud y `respuestas`) y `FC_TLS_DNS` (nombres en el certificado, regla 10) desde la T1-5 (PR #6 de UICascaron). Faltan `keycloak.sh levantar`, `tunel` y la imagen de Keycloak por etiqueta verificada.

## Caso

Hay que dejar el receptor y Keycloak al alcance de un emulador que corre en otra máquina, y sólo por una IP privada (la de la red interna), sin abrir la máquina a otras redes.

## Esperado

Los guiones dejan elegir la IP en la que se publica cada puerto.

## Observado

1. **El receptor y Keycloak se publican en todas las interfaces.**
   - `guion.sh servir` publica con `-p $PUERTO:8099`.
   - `infra/keycloak/keycloak.sh levantar` publica con `-p $PUERTO:8443`.
   - Las dos formas equivalen a `0.0.0.0`, y ninguna variable deja publicar en una sola IP.
2. **La imagen de Keycloak por digest exige el registro.**
   - `keycloak.sh` fija la imagen por digest (`quay.io/keycloak/keycloak:26.7.5@sha256:37dbaf6f…`).
   - Una imagen que llega con `docker save` y `docker load` no trae su `RepoDigest`, así que `docker run` por digest intenta bajarla del registro.
   - La imagen es la misma: las capas (`RootFS.Layers`) coinciden con las del host de origen.

## Rodeo usado en la fase 534 (declarado)

- El receptor y Keycloak se lanzaron con el mismo `docker run` de los guiones, pero con `-p <ip>:<puerto>:<puerto>`.
- Keycloak se lanzó por la etiqueta, después de comparar las capas.
- Los certificados de demostración se generaron con la IP en el SAN, igual que `guion.sh tls` y `keycloak.sh certificado`.

## Arreglo propuesto

1. **Una variable para la IP de publicación.** `FC_PUBLICAR_EN`, vacía por omisión: publica `-p ${FC_PUBLICAR_EN:+$FC_PUBLICAR_EN:}$PUERTO:…` en `servir`, en `tunel` (que ya usa la red del host) y en `keycloak.sh levantar`. La guía tiene que recomendarla cuando el dispositivo llega por una red privada.
2. **La imagen de Keycloak, por digest o por etiqueta verificada.** `keycloak.sh` acepta la imagen por digest o por etiqueta, y en ese caso verifica las capas contra una lista versionada.
