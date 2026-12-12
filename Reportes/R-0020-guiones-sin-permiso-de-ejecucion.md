# R-0020 · «dotnet new» deja los guiones de la app sin permiso de ejecución

- **Lo abrió:** el framework, al probar `guion.sh servir` en una app recién generada (10/12/2026).
- **Lo reabrió:** una guía de estudio que usa la plantilla 0.1.5 (10/12/2026).
- **Versión:** plantilla 0.1.0 a 0.1.5.
- **Estado:** cerrado en los paquetes 0.1.6 (UICascaron PR #19, etiqueta `v0.1.6`). El arreglo de la 0.1.5 era parcial.

## Caso

```bash
dotnet new uicascaron-app -n mi-app -o mi-app && cd mi-app
bash scripts/guion.sh publicar v1
```

## Esperado

El guion corre el comando en el contenedor de compilación.

## Observado

- `dotnet new` crea `scripts/guion.sh`, `scripts/contenedor.sh` y `scripts/imagen.sh` con permisos `-rw-r--r--`, sin la `x` que tienen en el paquete.
- `guion.sh` llama a `contenedor.sh` como ejecutable y sale con el código 126 («Permiso denegado»).
- `scripts/guion.sh …`, como decía el README de la plantilla, tampoco arranca.
- `verificar-plantilla.sh` no lo veía, porque corre el guion con el .NET de la máquina (`FC_CONTENEDOR=env`), sin `contenedor.sh`.

## Arreglo (0.1.5)

- `guion.sh` les devuelve el permiso a `contenedor.sh` y a `imagen.sh` al arrancar.
- El README de la plantilla usa `bash scripts/guion.sh …`.
- **Prueba:** en una app generada, con los tres guiones sin `x`, `bash scripts/guion.sh servir` salía con 126 y ahora levanta el receptor.

**Cómo pasar a la 0.1.5:** copiar `scripts/guion.sh` de la plantilla nueva, o correr `chmod +x scripts/*.sh` una vez.

## Observado con la 0.1.5

```bash
dotnet new uicascaron-app -n mi-app -o mi-app && cd mi-app
bash scripts/contenedor.sh dotnet --version     # sale con 126
```

- `contenedor.sh` ejecuta `imagen.sh` como programa, y `imagen.sh` sigue sin la `x`.
- El arreglo de la 0.1.5 sólo servía a quien entra por `guion.sh`, que es el que devolvía el permiso.

## Arreglo (0.1.6)

- La plantilla trae una acción posterior de `dotnet new` (chmod) que da el permiso de ejecución a `scripts/*.sh`. Corre sin `--allow-scripts` y sin preguntar.
- Los guiones se llaman entre sí con `bash`: `contenedor.sh` llama así a `imagen.sh`, y `guion.sh` a `contenedor.sh` (salvo con `FC_CONTENEDOR`). Corren aunque falte el permiso, por ejemplo en una app creada desde un IDE que no ejecuta acciones posteriores. `guion.sh` ya no cambia permisos.
- **Prueba:** `verificar-plantilla.sh` genera la app sin `--allow-scripts` y con la entrada cerrada, y mira que los `.sh` tengan la `x`. Después les quita la `x` y corre `bash scripts/contenedor.sh dotnet --version` y `bash scripts/guion.sh claves` con un docker de mentira, que anota la llamada. Con la plantilla 0.1.5 falla (126 y guiones sin `x`); con la 0.1.6 pasa.

**Cómo pasar a la 0.1.6:** en una app que ya existe alcanza con `chmod +x scripts/*.sh` una vez. Para tener el arreglo en la app, copiar `scripts/contenedor.sh` y `scripts/guion.sh` de una app nueva hecha con la 0.1.6 y el mismo nombre.
