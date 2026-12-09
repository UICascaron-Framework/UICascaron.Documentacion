# R-0007 · Con guion en el nombre, el guion de la app no encuentra sus proyectos

- **Lo abrió:** Activo-Viales, guía 7, ejemplos EJ-N13.7 y EJ-N13.9 (repo de guías, rama `construccion/escritura`, commit `f70e657`, §5 y §6 «Hallazgos» de los `SALIDA.md`). Allí figura como H1.
- **Versión:** paquetes 0.1.2 (etiqueta `v0.1.2`). Afecta a toda app creada con un nombre que no es un identificador de C#.
- **Estado:** abierto. El arreglo va en los paquetes 0.1.3.

## Caso

```bash
dotnet new uicascaron-app -n guia-movil --prefijo com.ejemplo
cd guia-movil && scripts/guion.sh publicar v1
```

## Esperado

El guion encuentra `src/guia-movil.Content` y publica el contenido.

## Observado

```text
== publicar v1: contenido 1.0.0+local, sin AOT (P1), archivos planos (C-4)
MSBUILD : error MSB1009: El archivo de proyecto no existe.
Modificador: src/guia_movil.Content
```

En la app generada conviven dos formas del nombre:

| Dónde | Queda |
|---|---|
| Carpetas y `.csproj` (`src/guia-movil.Content`, `src/guia-movil.Shell`) | `guia-movil` |
| `scripts/guion.sh` (`FC_CONTENIDO`, `FC_CASCARON` por defecto) | `guia_movil` |
| `README.md` (título y tabla de proyectos) | `guia_movil` |
| `ApplicationTitle` del cascarón y nombre del contenido (`_Parameter2`) | `guia_movil` |
| `ApplicationId` | `com.ejemplo.guiamovil` (bien saneado) |

## Causa

`dotnet new` renombra carpetas y archivos con el nombre tal cual, pero en el texto reemplaza `MiApp` (el `sourceName`) por su forma de identificador, con guion bajo. `scripts/plantilla.sh` escribe `src/MiApp.Content` y `src/MiApp.Shell` como texto del guion y del README, así que el texto y las carpetas no coinciden.

La CI no lo vio porque `verificar-plantilla.sh` instancia «3d-relevamiento-vial» (con guion) pero:
- compila con `src/*.Content` y no corre el guion;
- busca `MiApp` sin reemplazar, no la forma con guion bajo.

## Arreglo previsto

- Un símbolo generado con el nombre tal cual, para lo que en el texto nombra carpetas (guion y README) y para los nombres visibles (`ApplicationTitle` y nombre del contenido).
- `verificar-plantilla.sh` comprueba que existan las rutas por defecto del guion y corre `guion.sh publicar v1` con la instancia con guion. Esa es la prueba que falla antes del arreglo y pasa después.

## Rodeo mientras tanto

Un nombre sin guion (la guía usó `GuiaMovil`). Otra salida, sin probar: definir `FC_CONTENIDO` y `FC_CASCARON`. El README y el título seguirían con guion bajo.
