# R-0018 · Una acción encolable no declara su dato vigente ni qué hacer si llega tarde

- **Lo abrió:** un panel de gestión, consumidor que no es un ejemplo. Lo escribe el framework a partir de la revisión de su maqueta (10/12/2026).
- **Versión:** paquetes 0.1.4, más los tokens de la 0.1.5 (guía de estilo).
- **Estado:** abierto. Es del framework (contrato de acciones del puente y outbox). Se resuelve junto con el pedido de la encuesta de aceptar los envíos tardíos.

## Caso

Dos acciones encolables, las dos sin red:
- **A, cargar una respuesta de encuesta.** Se toca a las 11:58. La definición de la encuesta cambia de versión a las 12:00, y el envío llega a las 12:05.
- **B, aprobar una decisión.** Se toca a las 11:58 sobre la versión 3 del asunto, que a las 12:00 pasa a la versión 4. El envío llega a las 12:05.

## Esperado

Cada acción declara:
- su **dato vigente**: una huella del contenido o del estado sobre el que se tocó;
- su **política de llegada tardía**, que es una de dos:
  - **aceptar con marca:** A entra y queda marcada con la versión que se usó;
  - **rechazar con alternativa:** B no se aplica sobre la versión 4, y vuelve con lo que se puede hacer ahora.

## Observado

- El catálogo de acciones declara la clase según la red (`SoloLocal`, `Encolable`, `EncolableConDatosVigentes`, `SoloEnLinea` y `SoloWiFi`) y los requisitos. No declara la política de llegada tardía.
- La PoC registra la versión usada (`versionDefinicion`), pero no compara ni rechaza por ella.
- Una única política para todas rompe una de las dos acciones. Siempre aceptar aplica B sobre algo que cambió. Siempre rechazar pierde la encuesta de A.

## Propuesta

- Sumar a la declaración de cada acción el dato vigente y la política: `AceptarConMarca` o `RechazarConAlternativa`.
- El servidor compara el dato vigente que llegó con el actual y aplica la política de esa acción.
- Pruebas: el mismo caso con las dos políticas, con red y sin red.
