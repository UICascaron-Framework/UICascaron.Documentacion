# R-0001 · El volumen de caché NuGet nace de root y el contenedor no puede escribirlo

- **Lo abrió:** el renombre del framework (tarea 81, fase 533, T1-3), no un ejemplo.
- **Versión:** repo UICascaron, rama `t1-3/renombre-uicascaron` (`6a515d3`); todavía no hay paquetes.
- **Estado:** abierto.

## Caso

En un host que nunca corrió la demo, `scripts/contenedor.sh` crea el volumen `fc-nuget` con `docker volume create` si falta, y después lanza el contenedor con `-u "$(id -u):$(id -g)"`. El volumen nuevo queda con dueño root, y la imagen no trae `/nuget` con permisos para otro usuario.

## Esperado

El primer `dotnet build` o `dotnet restore` dentro del contenedor escribe la caché en `/nuget/packages`.

## Observado

```text
NuGet.targets(198,5): error : Access to the path '/nuget/packages' is denied.
```

## Rodeo usado en la fase 533 (declarado)

Una carpeta del usuario montada como `/nuget` (`UICascaron.Media/nuget`) en lugar del volumen. El guion `apk` ya resuelve el mismo problema para `fc-demo-keystore` con un `chown` como root; la caché NuGet no tiene ese paso.

## Arreglo propuesto

Que `contenedor.sh` haga para `fc-nuget` lo mismo que `guion.sh apk` hace para el keystore (chown al crear), o que la imagen cree `/nuget` con permisos abiertos para que el volumen nuevo los copie. Con una prueba que corra el guion contra un volumen recién creado.
