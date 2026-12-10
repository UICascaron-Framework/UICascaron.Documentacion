# R-0015 · No hay componente de hilo ni de mensaje

- **Lo abrió:** un panel de gestión, consumidor que no es un ejemplo. Lo escribe el framework a partir de la revisión de su maqueta (10/12/2026).
- **Versión:** paquetes 0.1.4, más los tokens de la 0.1.5 (guía de estilo).
- **Estado:** abierto. Entra con la hoja de paneles, en el tramo 2. El caso mínimo es público y está hecho de cero.

## Caso

Un panel muestra una conversación sobre un asunto: tres mensajes, cada uno con autor, hora, un vencimiento opcional y su estado de envío.

## Esperado

Un componente genérico de hilo:
- `ol.hilo` con `.mensaje`, `.mensaje__autor`, `.mensaje__hora` y `.mensaje__vence`;
- el estado de envío con **cinco valores genéricos**: pendiente de enviar, enviado, entregado, leído y rechazado (`.mensaje--pendiente` … `.mensaje--rechazado`).

## Observado

- La hoja no trae ningún componente de mensaje ni de hilo: cero clases.
- Un consumidor que los necesita escribe CSS propio y fija colores, contra la regla de la guía de estilo («ningún color literal»).

## Propuesta

- El componente, en la hoja de paneles, con el estado de envío como insignia de tono (R-0017) y la palabra a la vista (WCAG 1.4.1).
- El marcado queda escrito como contrato: `ol`, insignia, autor y hora.
- Los estados propios del dominio (por ejemplo, «guardado y todavía no leído por quien lo recibe») los asigna el consumidor a un tono. La hoja no los conoce.
