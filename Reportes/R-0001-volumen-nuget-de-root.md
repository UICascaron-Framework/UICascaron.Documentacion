# R-0001 · El volumen de caché NuGet nace de root y el contenedor no puede escribirlo

- **Lo abrió:** el renombre del framework (T1-3), no un ejemplo. Una guía de estudio lo confirmó el 10/12 en una app de la plantilla 0.1.3.
- **Versión:** repo UICascaron, rama `t1-3/renombre-uicascaron` (`6a515d3`); todavía no hay paquetes.
- **Estado:** cerrado en los paquetes 0.1.5 (UICascaron PR #18, etiqueta `v0.1.5`).

## Caso

En un host que nunca corrió la demo, `scripts/contenedor.sh` crea el volumen `fc-nuget` con `docker volume create` si falta, y después lanza el contenedor con `-u "$(id -u):$(id -g)"`. El volumen nuevo queda con dueño root, y la imagen no trae `/nuget` con permisos para otro usuario.

## Esperado

El primer `dotnet build` o `dotnet restore` dentro del contenedor escribe la caché en `/nuget/packages`.

## Observado

```text
NuGet.targets(198,5): error : Access to the path '/nuget/packages' is denied.
```

## Rodeo usado en el renombre (declarado)

Una carpeta del usuario montada como `/nuget` (`UICascaron.Media/nuget`) en lugar del volumen. El guion `apk` ya resuelve el mismo problema para `fc-demo-keystore` con un `chown` como root; la caché NuGet no tiene ese paso.

## Arreglo propuesto

Que `contenedor.sh` haga para `fc-nuget` lo mismo que `guion.sh apk` hace para el keystore (chown al crear), o que la imagen cree `/nuget` con permisos abiertos para que el volumen nuevo los copie. Con una prueba que corra el guion contra un volumen recién creado.

## Arreglo (0.1.5)

- `scripts/contenedor.sh` crea sus volúmenes (`fc-nuget` y el nuevo `fc-home`) con la etiqueta `uicascaron.dueno=<uid>:<gid>`, y en el mismo momento les da ese dueño con un contenedor corto como root.
- Un volumen sin esa etiqueta, de una versión anterior, se revisa en cada llamada y se corrige si hace falta, también los archivos ocultos. `docker volume rm fc-nuget` lo recrea etiquetado.
- Un volumen con la etiqueta de otro usuario no se toca: `contenedor.sh` termina y pide uno propio (`FC_NUGET`, `FC_HOME`).
- El volumen del keystore de `guion.sh apk` (`fc-demo-keystore`) pasa por la misma función (`FC_VOLUMENES_PROPIOS`).
- El contenedor corto lleva las etiquetas de `FC_DOCKER`, para quien reparte la máquina por etiquetas.
- **Prueba:** `scripts/probar-contenedor.sh <plantilla.nupkg>`, manual, con volúmenes de prueba que borra al terminar.
  - **Volumen nuevo:** con el `contenedor.sh` de la 0.1.4 da «mkdir: cannot create directory '/nuget/packages': Permission denied»; con el de la 0.1.5 escribe con el uid de quien llama.
  - **Volumen viejo, sin etiqueta y con archivos ocultos de root:** queda escribible.
  - **Volumen etiquetado para otro usuario:** no se toca, y se pide uno propio.

**Cómo pasar a la 0.1.5:** subir `VersionUICascaron` y copiar `scripts/contenedor.sh` de la plantilla nueva. Se puede quitar el rodeo de crear el volumen a mano con dueño.
