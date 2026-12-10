# R-0012 · «publicar sin-listo» avisa «Listo»: la vuelta atrás no se dispara

- **Lo abrió:** Activo-Viales, guía 7, ejemplo EJ-N13.7, con una app hecha con la plantilla 0.1.3. Su detalle está en `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Notas/EJ-N13.7.emulador.md`, en el repo de guías.
- **Versión:** paquetes 0.1.0 a 0.1.3, desde la T1-7 (commit `22fd634`). También afecta a la PoC del framework.
- **Estado:** cerrado. Arreglado en UICascaron PR #16 (merge `8f42c96`) y publicado en los paquetes 0.1.4 (etiqueta `v0.1.4`, corrida 48535968314).

## Caso

```bash
scripts/guion.sh publicar sin-listo && scripts/guion.sh firmar
# en el teléfono: dos arranques en frío
```

## Esperado

El contenido 1.2.0 se dibuja pero no avisa «Listo». Después de dos arranques queda fallido y el teléfono vuelve a la 1.1.0. Es la demostración de la vuelta atrás (P2).

## Observado

La 1.2.0 llega a «puente Listo(1.2.0+local)» y a «AlDia»: la vuelta atrás no se dispara.

## Causa

- El `#if !CONTENIDO_SIN_LISTO`, alrededor de `ReadyAsync`, está en `UICascaron.Content.Kit/Bridge/BridgeSession.cs` desde la T1-7.
- La constante la define sólo `UICascaron.Content.csproj` (`-p:ContenidoSinListo=true`), y la directiva se evalúa al compilar la librería, donde nunca está definida.
  - En la app de la plantilla, Content.Kit es un paquete ya compilado.
  - En la PoC del framework, Content.Kit es un proyecto aparte que no mapea la propiedad a la constante.
- Ninguna prueba cubre la variante `sin-listo`: ni la compuerta, ni el recorrido en navegador, ni la verificación de la plantilla.

## Arreglo (0.1.4)

- «Sin Listo» es un dato del contenido. Con `-p:ContenidoSinListo=true`, el ensamblado de la app lleva el `AssemblyMetadata` «ContenidoSinListo». `ContentInfo.SinListo` lo lee en tiempo de ejecución y `BridgeSession` no avisa «Listo»; el primer render se sigue marcando. El `#if` se sacó.
- El metadato lo agrega `UICascaron.Content.Kit.targets`, que viaja en `build/` y `buildTransitive/` del paquete. Una app hecha con una plantilla anterior lo recibe al subir a 0.1.4, sin tocar su `.csproj`. La PoC importa el mismo archivo.
- **Pruebas que fallan antes y pasan después:**
  - `verificar-plantilla.sh` publica `sin-listo` en la app generada y busca el metadato. Con 0.1.3 falla y con 0.1.4 pasa.
  - El recorrido en navegador (CI «Navegador») publica la variante 1.2.0 y comprueba que se dibuja, que marca el primer render y que no avisa «Listo».
- **Vuelta atrás comprobada en un emulador** con una app de la plantilla 0.1.4: la 1.2.0 se activa sin «Listo», se reintenta y, al cuarto arranque, queda fallida y vuelve a la 1.1.0.

## Cómo pasar a la 0.1.4

1. Subir `VersionUICascaron` a 0.1.4 en `Directory.Build.props` y la herramienta en `.config/dotnet-tools.json`.
2. Subir también `VersionAspNetCore` a 10.0.16. Desde el 8/12, la 10.0.11 tiene un aviso de vulnerabilidad alta (NU1903, GHSA-rqwp-67g9-2w53, en `Microsoft.Extensions.Validation`), y con avisos como error no compila.
3. Quitar el rodeo de abajo.

## Rodeo (hasta la 0.1.3)

La guía rodea el problema en `src/<App>.Content/Layout/MainLayout.razor`: pone `#if !CONTENIDO_SIN_LISTO` … `#endif` alrededor de `AvisarListoAsync()`, en el proyecto de la app, donde la constante sí está definida. Es un rodeo declarado: se quita al subir a la 0.1.4. Si queda puesto, la variante sin Listo tampoco marca el primer render.
