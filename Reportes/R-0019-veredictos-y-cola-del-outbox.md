# R-0019 · El outbox no distingue veredictos, no ofrece alternativa ni muestra el reloj y la sesión

- **Lo abrió:** un panel de gestión, consumidor que no es un ejemplo. Lo escribe el framework a partir de la revisión de su maqueta (10/12/2026).
- **Versión:** paquetes 0.1.4, más los tokens de la 0.1.5 (guía de estilo).
- **Estado:** abierto. Es del framework (contrato de acciones del puente y outbox). Se resuelve junto con el pedido de la encuesta de aceptar los envíos tardíos.

## Caso

Sin red, se tocan dos actos sobre el mismo asunto. Después se cambia uno de los dos. La red vuelve con la sesión vencida, y la hora del teléfono va 7 minutos adelantada.

## Esperado

1. **Tres veredictos distinguibles en la interfaz:** aceptada, aceptada con observación y rechazada.
2. **La clave de idempotencia es por toque y va dentro del texto firmado.** El veredicto queda guardado, y un reenvío recibe el mismo veredicto.
3. **Una carta muerta trae la alternativa que calcula el servidor,** si existe. Esa alternativa es un acto nuevo, con su firma y su clave.
4. **En la cola hay una fila por asunto y acto,** que se puede cambiar o descartar mientras está pendiente.
5. **En cada sincronización se guarda la diferencia del reloj con el servidor.** Sin ella, se muestra la hora del teléfono «sin confirmar» y sin cuenta regresiva. Las filas pendientes avisan si la sesión venció: «no sale hasta que ingreses».

## Observado

Leído en el código de la 0.1.4, no medido en ejecución:
- **Veredictos:** no hay un «aceptada con observación». No aparece ningún tipo de veredicto en `UICascaron.Core` ni en `UICascaron.Content.Kit`.
- **Idempotencia:** hay clave (`acciones.ejecutar`): la pasa el contenido o la genera el cascarón, y se reusa en los reintentos. Lo que falta es un texto firmado del acto que la incluya, porque la firma por toque todavía no existe.
- **Carta muerta:** no trae alternativa.
- **Cola:** no hay una operación para cambiar o descartar una fila pendiente, ni agrupación por asunto y acto.
- **Reloj y sesión:** no se guarda la diferencia con el servidor. Las filas pendientes no avisan de la sesión vencida; el sincronizador sólo la tiene en cuenta al elegir la fila.

## Propuesta

Los cinco puntos de «Esperado», cada uno con su prueba en `UICascaron.Core.Tests`. En la demo se muestran con la red cortada, el reloj corrido y la sesión vencida.
