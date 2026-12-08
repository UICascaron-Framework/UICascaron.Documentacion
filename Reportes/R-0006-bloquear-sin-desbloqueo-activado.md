# R-0006 · La puerta de sesión mostraba «Bloquear» sin el desbloqueo activado

- **Lo abrió:** la primera corrida del recorrido en navegador en la CI de GitHub (workflow «Navegador», UICascaron PR #10), no un ejemplo.
- **Versión:** repo UICascaron, `main` en `b5a215a` (paquetes 0.1.0). Venía del login tradicional del 2026-10-30 (`13e6c9a`).
- **Estado:** arreglado en el commit `1ccb818` del PR #10. Se cierra cuando salga la próxima versión de los paquetes que lo incluya.

## Caso

Login tradicional (`?sesion=oidc-sinCuenta&ingreso=formulario`): se ingresa con usuario y clave y todavía no se activa el desbloqueo con la seguridad del teléfono.

## Esperado

Sin el desbloqueo activado no hay «Bloquear»: sólo «Cerrar sesión» y la invitación a activarlo.

## Observado

```text
FALLA Login tradicional: sin desbloqueo activado no hay «Bloquear»
96 comprobaciones OK, 1 fallas
```

La puerta mostraba «Bloquear». Al tocarlo, el cascarón responde `auth.lock` con «Activá la seguridad del teléfono para poder bloquear la app.».

## Causa

`Auth/PuertaDeSesion.razor` mostraba el botón con `DesbloqueoLocal != NoDisponible`, o sea también con «disponible». El cascarón (`SesionDelUsuario.BloquearAsync`) sólo bloquea con el desbloqueo **activado**. La prueba existía desde el 30/10, pero el recorrido en navegador no se corría: le faltaba dónde.

## Arreglo

- La condición pasa a `DesbloqueoLocal == Activado` (ahora en `UICascaron.Content.Kit`).
- La prueba es la del recorrido, que desde este PR corre en cada PR y en cada push a `main`: 97 comprobaciones en verde.

## Lo que queda

Nada del lado del framework. Una app que muestre su propio «Bloquear» tiene que usar la misma condición.
