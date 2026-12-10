# R-0020 · «dotnet new» deja los guiones de la app sin permiso de ejecución

- **Lo abrió:** el framework, al probar `guion.sh servir` en una app recién generada (10/12/2026).
- **Versión:** plantilla 0.1.0 a 0.1.4.
- **Estado:** cerrado en los paquetes 0.1.5 (UICascaron PR #18, etiqueta `v0.1.5`).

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
