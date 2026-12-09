# L-0004 · Una app externa hecha con la plantilla llega a «Listo»

- **Qué:** el paso 4 del plan de creación (T1-7): una app creada con la plantilla `dotnet new`, fuera del repo, llega a «Listo».
- **Fecha:** 2026-12-08, de 20:55 a 21:20 (hora de Argentina).
- **Código:**
  - repo UICascaron, PR #9 (paquetes 0.1.0), PR #10 (CI de navegador) y PR #11 (plantilla y paquetes 0.1.1);
  - etiquetas `v0.1.0` y `v0.1.1`, publicadas en GitHub Packages por el workflow «Paquetes».
- **Resultado:** **la app «Ensayo», creada con `dotnet new uicascaron-app`, compila sólo con los paquetes, publica su contenido con la herramienta del paquete y en el emulador llega a «Listo» y a «En línea».**

## Entorno

| | L-0004 |
|---|---|
| Paquetes | `UICascaron.Core`, `UICascaron.Content.Kit`, `UICascaron.Tools` y `UICascaron.Templates` 0.1.1, desde un feed local armado con `scripts/paquetes.sh` (los mismos que publica la CI) |
| App | «Ensayo» (`com.uicascaron.ensayo`), creada fuera del repo; ningún `ProjectReference` |
| Compilación | En el contenedor de compilación de la receta del framework (`fc-demo-build`), en i9dev |
| Emulador | `fc-android-emu-hpdev`, Android 13 API 33 x86_64 |
| Servidor | El receptor didáctico del framework, sirviendo el canal de Ensayo en i9dev, puerto 8099. El emulador entra con el nombre completo del tailnet |

## Recorrido

| Paso | Qué se hizo | Qué se vio |
|---|---|---|
| 1 | `dotnet new install` del paquete de plantillas y `dotnet new uicascaron-app -n Ensayo` | La app con `src/Ensayo.Shell`, `src/Ensayo.Content`, `scripts/guion.sh` y la receta; sin restos del nombre de la plantilla |
| 2 | `guion.sh claves`, `publicar v1`, `firmar`, `semilla`, `verificar` | La herramienta del paquete (`dotnet tool run uicascaron`) publica, firma y arma la semilla |
| 3 | `guion.sh tls` y la compilación del APK android-x64 | APK de 53 MB |
| 4 | Instalación y arranque en el emulador | «activada la semilla 1.0.0+local», «Listo», «En línea» y la consulta al canal «al día» ([captura](L-0004-app-externa/captura-ensayo-en-linea.png)) |

## Lo que apareció en el camino

- **`dotnet new` borraba el código de Android.** El motor de plantillas toma los `#if ANDROID` / `#if IOS` de los `.cs` como condiciones de la plantilla y, como no son símbolos suyos, los daba por falsos. La primera app arrancaba sin leer la versión del WebView («incompatible: motor») y sin confiar en la CA de demostración. Arreglo: el código fuente va como `copyOnly` en `template.json`.
- **El empaquetador tenía rutas de la PoC por defecto** (`--csproj`, `--declaracion`). El guion ahora se las pasa.
- **El emulador se quedó sin DNS** después de un arranque (`net.dns1` vacío; ni `google.com` resolvía). Prender y apagar el modo avión lo arregló. Es del emulador, no de la app.

## Sin verificar

- **La app externa contra GitHub Packages con token.** Se usó el feed local, armado con el mismo guion que usa la CI, porque instalar desde GitHub Packages pide un token con `read:packages`.
- **iOS.**
