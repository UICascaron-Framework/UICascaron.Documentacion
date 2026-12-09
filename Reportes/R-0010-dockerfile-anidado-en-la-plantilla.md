# R-0010 · El Dockerfile de la app queda anidado y el guion no puede armar su contenedor

- **Lo abrió:** UICascaron, al revisar R-0007 (no lo reportó la guía).
- **Versión:** paquetes 0.1.1 y 0.1.2. La app «Ensayo» de L-0004 (0.1.1) y la app de la guía 7 (0.1.2) lo tienen.
- **Estado:** cerrado. Arreglado en UICascaron PR #14 (merge `c7b7ff4`) y publicado en los paquetes 0.1.3 (etiqueta `v0.1.3`, corrida 48242556074).

## Caso

```bash
dotnet new uicascaron-app -n Ensayo && cd Ensayo && ls -la contenedor
```

## Esperado

`contenedor/Dockerfile` es un archivo: la receta de la imagen de compilación.

## Observado

`contenedor/Dockerfile` es una carpeta, con la receta en `contenedor/Dockerfile/uicascaron-app/contenedor/Dockerfile`. El paquete ya viene así: `UICascaron.Templates.0.1.2.nupkg` contiene `content/uicascaron-app/contenedor/Dockerfile/uicascaron-app/contenedor/Dockerfile`.

`scripts/imagen.sh` hace `sha256sum contenedor/Dockerfile`. Sobre una carpeta falla, y con `set -e` corta, así que `contenedor.sh` y todo comando del guion que use el contenedor no arrancan. Esto se deduce de leer el guion; no se corrió.

L-0004 y la guía 7 no lo vieron porque compilaron dentro de la imagen del framework (`fc-demo-build`), con el guion sin contenedor.

## Causa

`UICascaron.Templates.csproj` empaqueta con `PackagePath="content/%(RecursiveDir)%(Filename)%(Extension)"`. Para un archivo sin extensión, NuGet toma ese `PackagePath` como carpeta y vuelve a poner la ruta relativa adentro. `Dockerfile` es el único archivo de la plantilla sin extensión.

## Arreglo

- `PackagePath="content"`. Un `PackagePath` sin extensión es una carpeta, y NuGet le agrega la ruta del archivo (`RecursiveDir` y nombre).
- El primer intento, `PackagePath="content/%(RecursiveDir)"`, anidó TODOS los archivos, porque NuGet vuelve a agregar `RecursiveDir`. Lo detectó la comprobación nueva.
- `verificar-plantilla.sh` comprueba que en el paquete no haya rutas con `uicascaron-app/` repetido y que `contenedor/Dockerfile` de la app sea un archivo. Con 0.1.2 falla; con 0.1.3 pasa.
