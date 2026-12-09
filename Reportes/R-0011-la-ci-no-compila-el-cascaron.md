# R-0011 · La CI no compila el cascarón MAUI

- **Lo abrió:** UICascaron, al arreglar R-0008 (paquetes 0.1.3).
- **Versión:** repo UICascaron hasta `c7b7ff4` (paquetes 0.1.3).
- **Estado:** abierto. Planificado como fase propia, sin fecha todavía.

## Caso

Un cambio en `src/UICascaron.Shell` que no compila: en el primer intento de R-0008, `TitulosDelCascaron.DelContenido(…, contenido.Version)` recibía una `VersionSemantica` donde esperaba un texto.

## Esperado

La CI del PR falla.

## Observado

- La compuerta de GitHub (`ci-local.sh --hasta 4`) compila todo menos el cascarón (`UICascaron.Demo.SinMaui.slnf`).
- `verificar-plantilla.sh` compila sólo el contenido de la app.
- El paso 6 de `ci-local.sh` (APK del cascarón) existe, pero sólo se corre a mano.
- El error lo encontró el APK de la app de prueba de la fase, no la CI. Si no, la plantilla se habría publicado con un cascarón que no compila.

## Propuesta

Un paso o un workflow en el runner de GitHub (el repo es público) que instale el workload `maui-android` y compile el cascarón para Android en cada PR. Puede ser el de la PoC, la app de la plantilla o los dos.
