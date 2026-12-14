# R-0011 · La CI no compila el cascarón MAUI

- **Lo abrió:** UICascaron, al arreglar R-0008 (paquetes 0.1.3).
- **Versión:** repo UICascaron hasta `c7b7ff4` (paquetes 0.1.3).
- **Estado:** cerrado en UICascaron PR #21 (workflow «Cascarón»). No cambia los paquetes: es de la CI.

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

## Arreglo

- Workflow «Cascarón» (`.github/workflows/cascaron.yml`) en el runner de GitHub, en cada PR y en `main`. Compila el cascarón de la PoC para Android con el mismo comando del paso 6 de `ci-local.sh` (APK `android-arm64`, avisos como error).
- Usa las mismas versiones que la receta del contenedor: SDK de `global.json`, workload set 10.0.400.1 con `maui-android`, JDK 17 y el SDK de Android con las plataformas 35 y 36.
- **Prueba:** en el PR, un commit que repetía el error de R-0008 hizo fallar la corrida (corrida 49281944553, `error CS1503` en el paso del APK). Sin ese commit pasó (corrida 49281365462). La compilación tarda unos 2 minutos.
- **Qué no cubre:** el cascarón de una app hecha con la plantilla, que usa paquetes en vez de proyectos y tiene otros nombres. Su código fuente es el de `src/UICascaron.Shell`, y ese sí se compila.

