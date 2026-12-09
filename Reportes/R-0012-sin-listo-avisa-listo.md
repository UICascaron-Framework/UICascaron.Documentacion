# R-0012 · «publicar sin-listo» avisa «Listo»: la vuelta atrás no se dispara

- **Lo abrió:** Activo-Viales, guía 7, ejemplo EJ-N13.7, con una app hecha con la plantilla 0.1.3. Su detalle está en `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Notas/EJ-N13.7.emulador.md`, en el repo de guías.
- **Versión:** paquetes 0.1.0 a 0.1.3, desde la T1-7 (commit `22fd634`). También afecta a la PoC del framework.
- **Estado:** abierto. Arreglo planificado para la próxima versión de los paquetes.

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

## Arreglo previsto

- Que «sin Listo» sea un dato del contenido y no una constante de la librería. El proyecto de contenido lo deja como `AssemblyMetadata` cuando `ContenidoSinListo=true`, y `BridgeSession` lo lee en tiempo de ejecución por `ContentInfo`, que ya lee el ensamblado de la app (0.1.2).
- Una prueba que falle antes y pase después.

## Rodeo mientras tanto

La guía rodea el problema en `src/<App>.Content/Layout/MainLayout.razor`: pone `#if !CONTENIDO_SIN_LISTO` … `#endif` alrededor de `AvisarListoAsync()`, en el proyecto de la app, donde la constante sí está definida. Es un rodeo declarado: se quita cuando la guía suba a la versión que cierre este reporte.
