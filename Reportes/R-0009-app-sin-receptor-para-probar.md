# R-0009 · Una app de la plantilla no tiene con qué servir su canal para probar

- **Lo abrió:** Activo-Viales, guía 7, ejemplos EJ-N13.7 y EJ-N13.9 (repo de guías, commit `f70e657`), H3, por lectura del guion.
- **Versión:** paquetes 0.1.2.
- **Estado:** abierto. Es una decisión de diseño, avisada a Mi-Claudia con vencimiento (regla 9).

## Caso

Quien sigue la guía crea la app con la plantilla y quiere ver V1 → V2 por el canal sin tener un servidor propio.

## Esperado

La app trae algo para servir su canal localmente mientras se desarrolla.

## Observado

- `scripts/guion.sh servir` corta enseguida con «servir es del repo del framework (UICascaron): ahí está el receptor didáctico…». Eso es así desde 0.1.2, por `solo_en_el_framework`.
- No intenta compilar `tools/`. El hallazgo H3 lo leyó en la línea siguiente, que en una app no se alcanza.
- La guía levantó el receptor desde el repo del framework, compilado con su propio contenedor.

## Causa

El receptor didáctico (`tools/UICascaron.Receptor`) no está en ningún paquete. Las apps de la plantilla sólo reciben `UICascaron.Tools`, que publica, firma y arma la semilla, pero no sirve.

## Propuesta

- Publicar el receptor didáctico como herramienta de .NET (paquete `UICascaron.Receptor`), declarada en `.config/dotnet-tools.json` de la app.
- Que `guion.sh servir` lo use en la app, con la misma regla de escucha que en el framework (R-0004).
- Queda marcado como receptor de desarrollo, no de producción.

**Alternativa:** dejar el receptor sólo en el framework y documentar el rodeo en el README de la plantilla, como hizo la guía.
