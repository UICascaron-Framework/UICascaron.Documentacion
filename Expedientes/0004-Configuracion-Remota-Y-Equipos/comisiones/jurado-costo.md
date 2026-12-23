# Jurado · lente costo · expediente 0004

Lente: costo y beneficio para el framework y para la primera versión. Leí README §1, §3 y §8 y `comisiones/refutador.md`. De las voces comprobé tres cosas puntuales: la estimación de costo de C (C §2: «mediano. La bajada ya existe»), el alta de la credencial en S (S 2.5: «con un código de alta de un solo uso que da el panel») y las opciones del receptor (`AutenticacionDelReceptor.cs`: «sin ninguna, el receptor acepta sin token»).

## 1. Votos

| Q | Voto | Clase | Por qué, desde el costo |
|---|---|---|---|
| Q1 | **(b)**, como propone el refutador | K2 | Es más barata que (a): una lista ordenada y una función pura de resolución, sin el estado «en conflicto», sin su alerta y sin la pantalla para destrabarlo. La regla «fijo de cualquier nivel gana a sugerido» es una línea más en la misma función. El origen por ajuste sale de esa misma función (fila 5). |
| Q2 | **(b)**, con una precisión: la consulta se hace en cada sincronización y también al arrancar o volver al frente con red | K2 | Cuesta casi nada: una regla del esquema y unos pocos KB. Evita la falla más cara del expediente, equipos que no se pueden corregir a distancia durante semanas (caso 4). Sin la precisión, con «sincronización apagada» no hay ningún contacto en el que viaje la consulta. |
| Q3 | **(b)**, partida en dos | K2 | Aplicar la configuración en un punto seguro y guardar la versión en cada respuesta cuesta poco: un momento elegido y una columna. El cambio del plan en un solo paso, con las dos copias contadas en el espacio, tiene un costo mediano. Va dentro del costo de la pieza del plan, como condición para encenderla, y no se suma al mínimo de la configuración. |
| Q4 | **(b)** | K2 | Cuesta un campo más y una comparación. La configuración vacía explícita es una bandera. Evita un rechazo masivo y silencioso después de restaurar un respaldo, que se arregla con soporte equipo por equipo. Condición para que no sea gratis abrir un hueco: la identidad del servidor sale del canal autenticado y no del contenido que baja. |
| Q5 | **(c) por etapas, con el mínimo (a)** | K2 | Es la opción más barata para la primera versión, porque los ajustes de K3-7 son todos del contenedor. (c) obliga a que el panel conozca un esquema por versión del contenido: es una pieza aparte y queda para después. El aviso de «N equipos con un contenedor menor que X» sale de la versión que ya trae el reporte (fila 18). |
| Q6 | **(b)**; (c) en la primera versión sólo como práctica documentada, sin código | K2 | La diferencia de la configuración efectiva reusa la función de resolución de Q1: se resuelve antes y después en cada equipo. «Volver a la anterior» publica una versión nueva con el contenido viejo, sobre conjuntos que ya tienen versión. Hacer cumplir el paso por «prueba» desde el panel cuesta más y aporta poco una vez que rigen Q2 y «volver a la anterior». |
| Q7 | **(b)**, con el alta incluida en el costo | K2 | Exigir la credencial es la misma verificación que ya hace falta en el modo con cuenta. Lo que sí cuesta es el alta sin persona, con el código de un solo uso de S 2.5, y el refutador no lo cuenta. Si el alta no entra en la primera versión, la pieza queda apagada en el modo sin cuenta y el panel lo dice («revocar no tiene efecto en este modo»). Una revocación sin efecto no tiene que aparentar que lo tiene. |
| Q8 | **(b)**; en la primera versión, sólo el registro del administrador | K2 la mecánica; K3 el visto bueno (K3-4) | El registro en el panel cuesta poco. La máquina de estados de (a), con «sigue en la oficina» a la espera del teléfono, cuesta más y además da un dato falso. La confirmación desde el teléfono, que se guarda sin señal, se suma después si el PO la quiere en K3-4. |

## 2. Puntaje

**4 de 5.** Las propuestas casi siempre eligen la opción más barata (sacan el estado de conflicto, la espera de la salida y el esquema en el contenido) y suman guardas baratas que evitan fallas caras (Q2 y Q4). Le falta un punto por dos razones:
- la columna «mínimo» no dice cuánto cuesta cada pieza, que README §3 y §8 piden («qué cuesta», «lo mínimo para la primera versión y su costo»);
- deja fuera del costo el alta sin persona (Q7) y el cambio atómico del plan (Q3).

## 3. Preguntas para el PO

- **K3-8. ¿Qué piezas de la gestión de equipos entran en la primera versión?**
  - *Historia:* el PO pidió etiquetas, lotes, la salida del equipo y el plan que llega solo. Ya decidió que en la primera versión van las dos capas y la credencial (README §3), pero no dijo nada del resto. K3-7 decide qué ajustes entran, no qué piezas.
  - *Propuesta:* en la primera versión, las dos capas con «todos» y etiquetas ordenadas (Q1), el reporte, la revocación y el lote con lo de Q6. La salida (sólo el registro del administrador) y el plan con mapas van como piezas posteriores, cada una con su costo.
- **K3-9. ¿La consulta de configuración puede usar los datos móviles del encuestador cuando él apagó la sincronización?**
  - *Historia:* en Trayecto el teléfono y el abono son del encuestador. Q2 hace viajar unos pocos KB por cualquier red.
  - *Propuesta:* sí, con un tope de tamaño fijo. Se muestra en «qué ve la organización» (fila 29).
