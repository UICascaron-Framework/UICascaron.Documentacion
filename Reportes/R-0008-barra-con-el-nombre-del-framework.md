# R-0008 · La barra del cascarón dice «UICascaron» en vez del nombre de la app

- **Lo abrió:** Activo-Viales, guía 7, ejemplos EJ-N13.7 y EJ-N13.9 (repo de guías, commit `f70e657`), H2. Visto en el emulador.
- **Versión:** paquetes 0.1.2. También 0.1.1: viene del cascarón de la PoC.
- **Estado:** cerrado. Arreglado en UICascaron PR #14 (merge `c7b7ff4`) y publicado en los paquetes 0.1.3 (etiqueta `v0.1.3`, corrida 48242556074).

## Caso

Una app creada con la plantilla, abierta en el emulador hasta «Listo».

## Esperado

La barra muestra el nombre de la app.

## Observado

«UICascaron · contenido 1.1.0+local»; en pantalla, «UICasc…».

## Causa

El texto está fijo en el cascarón:
- `Pages/ContenidoPage.xaml.cs`: `Title = $"UICascaron · contenido {contenido.Version}"`;
- `Pages/ArranquePage.xaml`: `Title="UICascaron"` y la etiqueta grande «UICascaron».

La plantilla copia el código del cascarón sin procesar (`copyOnly`, para no romper los `#if ANDROID`), así que el texto llega igual a la app.

## Arreglo

Se toma el nombre de `AppInfo.Current.Name`, que es el `ApplicationTitle` del `.csproj`. La PoC sigue mostrando «UICascaron» porque ese es su `ApplicationTitle`. La composición del título está en `TitulosDelCascaron` (Core), con sus pruebas. `verificar-plantilla.sh` comprueba que el cascarón de la app no traiga «UICascaron» fijo.

## Prueba

En el emulador (Android 13), la app `guia-movil` hecha con 0.1.3 muestra la barra «guia-movil · contenido 1.0.0+local» y llega a «Listo» y a «En línea» ([captura](R-0008-barra-con-el-nombre-del-framework/captura-guia-movil-013.png)).

El primer intento de arreglo no compilaba en el cascarón: la versión del contenido es una `VersionSemantica`, no un texto. Lo encontró el APK de la app de prueba, no la CI. Ver R-0011.
