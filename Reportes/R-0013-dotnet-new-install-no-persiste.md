# R-0013 · Lo que instala «dotnet new install» en el contenedor se pierde en la llamada siguiente

- **Lo abrió:** una guía de estudio que usa la plantilla 0.1.3 (10/12/2026).
- **Versión:** paquetes 0.1.3 y 0.1.4.
- **Estado:** cerrado en los paquetes 0.1.5 (UICascaron PR #18, etiqueta `v0.1.5`).

## Caso

En una máquina sin .NET, se instala la plantilla y se crea la app con el contenedor de compilación, en dos llamadas:

```bash
scripts/contenedor.sh dotnet new install UICascaron.Templates.<versión>.nupkg
scripts/contenedor.sh dotnet new uicascaron-app -n mi-app
```

## Esperado

La segunda llamada encuentra la plantilla que instaló la primera.

## Observado

La segunda llamada sale con el código 103 («no se encontró la plantilla»). `contenedor.sh` corre cada comando con `--rm` y `HOME=/tmp/home`, y `dotnet new install` guarda lo instalado en el HOME, que se borra con el contenedor.

**Rodeo de la guía:** instalar y crear en una sola llamada (`bash -c '… install … && … new …'`, con `-v $PWD:/app -w /app`).

## Arreglo (0.1.5)

- El HOME del contenedor va a un volumen persistente: `fc-home`, o el que diga `FC_HOME`. Se crea con el dueño de quien llama, igual que el de NuGet (R-0001).
- **Prueba:** `scripts/probar-contenedor.sh <plantilla.nupkg>`, con volúmenes nuevos, instala la plantilla en una llamada y la busca con `dotnet new list` en otra. Con el `contenedor.sh` de la 0.1.4 sale con 103; con el de la 0.1.5 la encuentra.

**Cómo pasar a la 0.1.5:** copiar `scripts/contenedor.sh` de la plantilla nueva. Se puede quitar el rodeo de la llamada única.
