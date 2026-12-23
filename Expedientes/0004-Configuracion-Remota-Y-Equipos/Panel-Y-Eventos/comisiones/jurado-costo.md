# Jurado · lente costo · Segunda parte · Panel y eventos

Esta lente mide el costo y el beneficio para el framework y para la primera versión. Me basé sólo en el README (§3) y en `comisiones/refutador.md`. No abrí las voces.

## 1. Votos

- **Q1, opción (b), K2.** Es la más barata: el contenedor sólo niega `config.set` con su motivo y expone el acceso, sin construir una pantalla. La primera versión lleva `abierta` y `cerrada`. «Sólo lectura» queda para después.
- **Q2, opción (b), K3.** Es una acción del panel que borra la capa «usuario» y avisa en la app, de costo bajo. Como pieza sale casi gratis, porque reusa el criterio de piezas que ya decidió el PO. Va al PO.
- **Q3, opción (b), K2.** Evita un tipo de perfil nuevo y reusa las etiquetas: el alias del alta cuesta sólo un campo. La primera versión lleva la lista de excepciones y el vencimiento va después.
- **Q4, variante de (a), K2.** En la primera versión, el mínimo del refutador: Aplicado, Pendiente, Rechazado, No rige y «sin contacto desde». El estado «el contenido no la usa» obliga a que cada contenido declare sus claves, que es un contrato nuevo. Va después.
- **Q5, opción (b), K1.** Cumple la respuesta 5 del PO. Reescribir `CapturaDeFallas` es un costo acotado. `contenidoNoListo` es un temporizador en el puente y cuesta poco.
- **Q6, opción (b), K2.** Orden por `sec`, acuse por la última `sec` y topes por reporte y por día. Es la opción más simple que no pierde eventos. El acuse por rangos se deja para cuando haga falta la prioridad.
- **Q7, variante de (c), K2.** En la primera versión va (b) más el atributo `instalacion.id` en el registro de notificaciones, que es barato y no se puede agregar hacia atrás. La vista que cruza las dos fuentes en el panel va después, porque depende de lo que guarda el servicio, y eso está [SIN VERIFICAR].

## 2. Puntaje: 4 de 5

Cada pregunta trae su mínimo y reusa lo que existe: las etiquetas, el puente, la cola y el criterio de piezas. Descarta lo caro, como el perfil por equipo y que el contenedor dibuje una pantalla. Le resto un punto por dos razones. No estima el esfuerzo de cada pieza. Y dos opciones agregan contratos que pesan sobre todo contenido futuro: la declaración de claves (Q4) y el cruce con el servicio de notificaciones (Q7 c).

## 3. Preguntas para el PO

1. **Android 7 a 9 en la primera versión.** El cierre anterior y los 128 bytes existen desde la API 30. De la API 24 a la 29 hace falta un camino aparte, y aun así lo que pasa antes de crear la captura se pierde (refutador §2.6). Entendí que el framework soporta Android 7, por ese mismo §2.6. ¿Va que la primera versión acepte esa pérdida debajo de la API 30, lo documente y no construya un segundo camino de captura? Propuesta: sí.
