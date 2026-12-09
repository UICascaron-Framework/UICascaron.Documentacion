# R-0008 · La barra del cascarón dice «UICascaron» en vez del nombre de la app

- **Lo abrió:** Activo-Viales, guía 7, ejemplos EJ-N13.7 y EJ-N13.9 (repo de guías, commit `f70e657`), H2. Visto en el emulador.
- **Versión:** paquetes 0.1.2. También 0.1.1: viene del cascarón de la PoC.
- **Estado:** abierto. El arreglo va en los paquetes 0.1.3.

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

## Arreglo previsto

Tomar el nombre de `AppInfo.Current.Name`, que es el `ApplicationTitle` del `.csproj`. La PoC sigue mostrando «UICascaron» porque ese es su `ApplicationTitle`. La composición del título queda en una función de Core, con su prueba.
