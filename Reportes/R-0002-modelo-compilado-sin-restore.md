# R-0002 · `modelo-compilado.sh` falla en un clon limpio porque no restaura el proyecto de diseño

- **Lo abrió:** el renombre del framework (tarea 81, fase 533, T1-3), no un ejemplo.
- **Versión:** repo UICascaron, rama `t1-3/renombre-uicascaron` (`6a515d3`); todavía no hay paquetes.
- **Estado:** abierto.

## Caso

En un clon recién hecho, sin `bin/` ni `obj/`, se corre `scripts/modelo-compilado.sh` antes de cualquier build.

## Esperado

Regenera `src/UICascaron.Shell/Data/Compilado/`.

## Observado

```text
error NETSDK1004: No se encuentra el archivo de recursos '/work/tools/UICascaron.Shell.Diseno/obj/project.assets.json'.
```

El guion borra la carpeta `Compilado/` antes de correr `dotnet ef`, así que, si falla, el cascarón queda sin el modelo compilado hasta restaurarlo desde git.

## Rodeo usado en la fase 533 (declarado)

`dotnet restore tools/UICascaron.Shell.Diseno` antes del guion. Con eso regeneró bien: el resultado coincide línea por línea con el renombre a mano (sólo cambian el orden y el `modelId`).

## Arreglo propuesto

Un `dotnet restore` del proyecto de diseño dentro del guion, antes de `dotnet ef`, y no borrar `Compilado/` hasta que la generación termine bien (generar en una carpeta temporal y mover).
