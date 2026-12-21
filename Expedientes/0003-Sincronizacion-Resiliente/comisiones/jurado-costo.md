# Jurado · lente costo (costo y beneficio para el framework y la primera versión)

> Leí `README.md` §1 y §7 y `comisiones/refutador.md`. No escribí ninguno de los informes. «Costo» es el trabajo que agrega una opción y lo que gasta en el teléfono (espacio, batería, datos); «beneficio» es lo que deja de perderse en el campo.

## 1. Votos

| Q | Voto | Clase | Por qué, desde el costo |
|---|---|---|---|
| Q1 | (a) en la primera versión; (c) queda como candidata, sin diseñarla hasta medir cuántas filas quedan con cuenta y app cerrada | K3 | (a) usa lo que ya hay: el trabajo en segundo plano en `Dispositivo` y una notificación. (c) agrega una credencial nueva en el servidor y en el teléfono: es la pieza más cara de la lista. |
| Q2 | (b) | K2 | Es una condición en el borrado, y evita la única pérdida que no tiene arreglo (P5). Lo que cuesta es espacio en el teléfono, que nadie midió: ver §3. |
| Q3 | (b), con una variante: la fila marcada va a la misma vista de incompletos de P10, con otra marca | K3 | Así no hace falta una pantalla nueva en el servidor. Recuperar un dato válido vale más que ese cambio. |
| Q4 | (b) | K2 | Leer el encabezado `Date` y guardar el desfase cuesta poco, y arregla el comprobante, el panel y el umbral de A7 a la vez. |
| Q5 | (c), con las cifras medidas; (b) si el cliente de Android no permite cortar por inactividad `[SIN VERIFICAR]` | K2 (cifras K1) | Medir primero es barato. Elegir el tope sin medir puede dejar fotos que no terminan nunca y gastan datos y batería. |
| Q6 | (a) como propone: B2 ya, B4 sólo si E3 lo justifica | K2 | B2 es barato (más la cancelación del PUT en curso). B4 sin medir es trabajo que puede no adelantar nada (§2.6). |
| Q7 | (b) | K3 | Es la opción más barata: el conteo ya existe (`SesionDelUsuario.cs:705`). (a) quita algo que ya funciona, y (c) obliga a compartir credenciales entre usuarios. |
| Q8 | (b), hecha con la misma pieza que la notificación de Q1 (a): un trabajo con condición de red que cuenta lo pendiente y avisa sin usar el token. (c) va al PO | K2 (b), K3 (c) | Con una sola pieza se cubren dos casos. |

## 2. Puntaje: 4 de 5

Los mínimos son chicos y se apoyan en lo que ya existe: las filas por dueño, el conteo, el encabezado `Date` y la vista de incompletos. Además, ordenar «medir antes» evita gastar en B4, P8 y los topes sin saber si hacen falta. No le pongo 5 porque no estima el trabajo del servidor, que es el más caro de la primera versión: el paso atómico de P2 con varias instancias, la versión del contrato de P3 y la verificación del audio de P6. Tampoco dice si la subida reanudable (P8) entra en la primera versión.

## 3. Preguntas para el PO (K3 que el refutador no puso)

1. **Espacio en el teléfono sin señal (sale de Q2).** Si la persona pasa semanas sin señal y se llena el lugar reservado para la bandeja, ¿la app deja de tomar fotos y audios nuevos, o sigue y avisa? Propuesta: avisar al llegar a un umbral y no bloquear la captura. Antes, medir cuánto ocupa una jornada.
2. **Largo máximo del audio en la primera versión.** De eso depende si hace falta la subida reanudable, que es lo más caro y tiene el protocolo `[SIN VERIFICAR]`. Propuesta: un tope de duración que permita subir el audio entero, y la reanudable para el video de la segunda versión.
