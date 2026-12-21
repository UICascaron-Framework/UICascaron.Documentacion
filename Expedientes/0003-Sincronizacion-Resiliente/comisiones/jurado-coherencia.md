# Jurado · lente coherencia (contenedor, puente y bandeja que ya existen)

## 1. Votos

| Q | Voto | Clase | Por qué, desde la coherencia |
|---|---|---|---|
| Q1 | (a) en la primera versión, (c) como diseño de la segunda | K3 | Respeta ADR-0002: la renovación vive en el cofre sellado con huella y un worker sin pantalla no puede abrirla. (c) encaja si entra como una pieza más de la autenticación por piezas, no como excepción del cofre. |
| Q2 | (b) | K2 | Comprobado: hoy `AlmacenDeFotos.MarcarEnviada` (Core/Fotos, l. 123-130) escribe la marca `.ok` y borra el archivo en el mismo paso. El cambio sólo separa esos dos pasos y deja la marca como está. Es la condición para que P5 tenga sentido. |
| Q3 | (b), con una variante: sumar a la Propuesta la regla general de §2.7 («el contenedor manda la fila como se guardó, sin pasarla por el contenido nuevo») como K2 propia | K3 (b), K2 (regla) | La fila ya lleva `EncuestaId` y `VersionDefinicion`. La regla protege a la bandeja de los cambios del contenido, que se actualiza sin pasar por la tienda. El refutador la nombra, pero no la pregunta. |
| Q4 | (b) | K2 | Toda la red pasa por el contenedor (B10), así que leer el `Date` de cada respuesta no pide ninguna pieza nueva. Queda incoherente que la sesión siga vencida con la hora del teléfono (§2.8): lo anoto para la Propuesta, no para este voto. |
| Q5 | (c), con cifras medidas | K2 (cifras K1) | Los topes ya viven en los clientes del contenedor (`ClienteDelReceptor`). Separar la conexión de la inactividad no toca ni el puente ni la fila. |
| Q6 | (a) después de E2–E4, con la cancelación del PUT en curso | K2 | B2 cabe en `FabricaHttp`. El doble envío al recrear los clientes lo absorbe la idempotencia en dos niveles que ya existe. |
| Q7 | (b) | K3 | Es lo que ya hace el framework: filas por dueño que no se borran al cerrar sesión. Ojo: el conteo de `SesionDelUsuario` (l. 705) sólo cuenta las filas del dueño actual (`ContarOutboxDeAsync(_dueno)`), así que hace falta una consulta nueva para las filas de los demás dueños, y el comprobante tiene que mostrarlas. |
| Q8 | (b), con una variante: que lo haga el mismo trabajo de fondo que la notificación de Q1(a), que espera la red, no envía y sólo avisa «hay N pendientes: abrí la app» | K2 (b), K3 (c) | Si la app está cerrada y hay cuenta, nadie detecta que volvió la red. Un solo mecanismo sin token sirve para los dos casos y evita tener dos piezas para el mismo aviso. |

## 2. Puntaje: 4 de 5

Casi todo lo que propone el refutador reutiliza piezas que ya existen: las filas por dueño, la marca `.ok`, la versión que viaja en cada fila y la red a cargo del contenedor. Le falta un punto porque Q1 y Q8 duplican el mismo mecanismo de aviso, la regla de §2.7 no quedó como pregunta y el cambio de `aceptadas` (P3) pide una versión del contrato que no aparece entre las preguntas.

## 3. Preguntas para el PO (K3 que el refutador no puso)

1. **Quién encuestó en el modo `Dispositivo`.** Es el modo por defecto, y en él todos los usuarios del teléfono comparten dueño, así que el servidor no sabe quién tomó cada registro (§2.1). ¿Cada fila tiene que llevar quién encuestó aunque no haya cuenta? Propuesta: sí, como dato declarado en la fila, sin que se convierta en dueño ni le dé permisos.
