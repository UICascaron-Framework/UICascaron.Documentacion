# R-0010 · El Dockerfile de la app queda anidado y el guion no puede armar su contenedor

- **Lo abrió:** UICascaron, al revisar R-0007 (no lo reportó la guía).
- **Versión:** paquetes 0.1.1 y 0.1.2. La app «Ensayo» de L-0004 (0.1.1) y la app de la guía 7 (0.1.2) lo tienen.
- **Estado:** abierto. El arreglo va en los paquetes 0.1.3.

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

## Arreglo previsto

- `PackagePath="content/%(RecursiveDir)"`: carpeta explícita, a la que NuGet agrega el nombre del archivo.
- `verificar-plantilla.sh` comprueba que `contenedor/Dockerfile` sea un archivo y que en el paquete no haya rutas con `uicascaron-app` repetido.
