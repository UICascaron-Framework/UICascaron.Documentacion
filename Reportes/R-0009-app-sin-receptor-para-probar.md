# R-0009 · Una app de la plantilla no tiene con qué servir su canal para probar

- **Lo abrió:** una guía de estudio que usa la plantilla (ejemplos EJ-N13.7 y EJ-N13.9, hallazgo H3), por lectura del guion.
- **Versión:** paquetes 0.1.2.
- **Estado:** cerrado en los paquetes 0.1.5 (UICascaron PR #18, etiqueta `v0.1.5`), con la propuesta.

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

## Arreglo (0.1.5)

- **El receptor didáctico es una herramienta de .NET:** paquete `UICascaron.Receptor`, comando `uicascaron-receptor`. La descripción del paquete dice que es de desarrollo y no de producción.
- **La plantilla la declara** en `.config/dotnet-tools.json`, junto a `uicascaron`.
- **`scripts/guion.sh servir` en la app** restaura las herramientas y levanta el receptor en un contenedor, con la misma regla de escucha que en el framework (`FC_PUBLICAR_EN`, R-0004). En el framework sigue usando `tools/UICascaron.Receptor`. `respuestas` también anda en la app.
- **Prueba:** `verificar-plantilla.sh` levanta el receptor de la app con `dotnet tool run uicascaron-receptor` y le pide `/salud`. Con la plantilla 0.1.4 falla («la app no declara la herramienta uicascaron-receptor»); con la 0.1.5 pasa. En una app generada, `bash scripts/guion.sh servir` responde `/salud`.

**Cómo pasar a la 0.1.5:** subir `VersionUICascaron`, sumar la herramienta `uicascaron.receptor` a `.config/dotnet-tools.json` y copiar `scripts/guion.sh` de la plantilla nueva. Se puede quitar el rodeo de levantar el receptor desde el repo del framework.
