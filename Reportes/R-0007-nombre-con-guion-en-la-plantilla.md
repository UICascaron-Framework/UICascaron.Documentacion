# R-0007 · Con guion en el nombre, el guion de la app no encuentra sus proyectos

- **Lo abrió:** Activo-Viales, guía 7, ejemplos EJ-N13.7 y EJ-N13.9 (repo de guías, rama `construccion/escritura`, commit `f70e657`, §5 y §6 «Hallazgos» de los `SALIDA.md`). Allí figura como H1.
- **Versión:** paquetes 0.1.2 (etiqueta `v0.1.2`). Afecta a toda app creada con un nombre que no es un identificador de C#.
- **Estado:** cerrado. Arreglado en UICascaron PR #14 (merge `c7b7ff4`) y publicado en los paquetes 0.1.3 (etiqueta `v0.1.3`, corrida 48242556074).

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

## Arreglo

- Un símbolo generado con el nombre tal cual, para lo que en el texto nombra carpetas (guion y README) y para los nombres visibles (`ApplicationTitle` y nombre del contenido).
- `verificar-plantilla.sh` comprueba que existan las rutas por defecto del guion y corre `guion.sh publicar v1` con la instancia con guion. Esa es la prueba que falla antes del arreglo y pasa después.

## Prueba

- Con los paquetes 0.1.2, las comprobaciones nuevas de `verificar-plantilla.sh` fallan: queda la forma con guion bajo en el README, los dos `.csproj` y el guion, y `FC_CONTENIDO=src/_3d_relevamiento_vial.Content` no existe.
- Con 0.1.3 pasan, también en la CI de GitHub, que ahora corre el guion de la app (`claves`, `publicar v1`, `firmar`, `semilla` y `verificar`) con un nombre con guion.
- Una app `guia-movil` hecha con 0.1.3 se armó sólo con su guion, hasta el APK, y llegó a «Listo» en el emulador (ver R-0008).
- Los caracteres que romperían el XML o el guion (`& < > " ' $ \` \ { }`) pasan a `_`; con un nombre así, el guion avisa que falta la carpeta.

## Rodeo para quien siga en 0.1.2

Un nombre sin guion (la guía usó `GuiaMovil`). Otra salida, sin probar: definir `FC_CONTENIDO` y `FC_CASCARON`. El README y el título seguirían con guion bajo.
