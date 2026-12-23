# Jurado · lente «impacto» · expediente 0004

> Pregunta de la lente: ¿qué cambia para quien usa la app en el campo y para el administrador? Cada voto se contrasta con las historias del README §2 (salida sin terminal de retiro y plan que llega solo) y con los casos de campo del refutador (§2). Las palabras son las del README §1. No leí ni escribí ninguno de los informes.

## 1. Votos

| Q | Voto | Clase | Por qué, desde el impacto |
|---|---|---|---|
| Q1 | **(b)**, con «fijo de cualquier nivel gana a sugerido» | K2 | El agente no queda congelado en silencio por una etiqueta mal puesta (caso 3). El administrador maneja un orden visible y ve de dónde viene cada valor; es poco trabajo a cambio de no buscar conflictos un viernes. |
| Q2 | **(b)** | K2 | Es la condición para que cualquier arreglo llegue al campo: sin ella, un perfil equivocado deja al agente semanas sin corrección (caso 4). Pocos KB por contacto; en Trayecto ver §3. |
| Q3 | **Variante de (b):** punto seguro y plan viejo conservado, y además el cambio de plan **por proyecto**: lo listo se usa aunque otro proyecto siga bajando; si el equipo sale con algo «no listo», la oficina recibe una alerta, no una columna | K2 | Es la historia del plan que llega solo: el agente en otra provincia tiene que poder trabajar en lo que bajó entero. El cambio por proyecto además baja el pico de espacio de tener dos planes completos a la vez. |
| Q4 | **(b)** | K2 | Evita que todos los teléfonos rechacen en silencio la configuración después de restaurar el servidor (caso 9). El administrador lo ve en la columna «rechazó la configuración» en vez de enterarse por quejas. |
| Q5 | **(c) por etapas**, con el mínimo de (a) y el aviso del panel | K2 | Para el administrador lo que importa es saber, antes de aplicar, cuántos equipos no harán cumplir un ajuste fijo (caso 10). Para el agente no cambia nada hasta que llegue (c). |
| Q6 | **(b)**, y (c) como pieza que se enciende | K2 | La diferencia de la configuración efectiva y «volver a la anterior» en un clic achican el daño. Sólo funcionan si se cumple Q2. La segunda confirmación molesta poco y sólo aparece cuando se elige «todos». |
| Q7 | **Variante de (b):** el receptor exige la credencial si la pieza está encendida. Un equipo sin credencial (reinstalado, por ejemplo, que según la fila 23 es un equipo nuevo) ve «tu equipo espera el alta; lo tuyo queda guardado», y el panel muestra la lista de «equipos esperando alta» | K2 | Exigirla no le hace perder datos al agente, porque lo pendiente queda en el teléfono; sólo se demora. Lo que hay que evitar es una subida que falla sin que el agente ni la oficina entiendan por qué. |
| Q8 | **(b)** | K2 la mecánica; K3-4 sigue en el PO | Es la historia de la salida sin terminal de retiro: el agente nunca queda trabado y el panel refleja lo que el encargado registró, no lo que el teléfono no pudo confirmar sin señal (caso 7). |

## 2. Puntaje

**4 de 5.** Las propuestas cuidan lo que más pesa en el campo: que el arreglo llegue (Q2), que nada cambie a mitad de una encuesta (Q3) y que ni la salida ni la credencial traben el trabajo (Q7, Q8). Al administrador le dan visibilidad: el origen de cada valor, los rechazos y el aviso de versiones. No le pongo 5 porque al mínimo de Q3 le falta el plan por proyecto y la alerta de «salió sin plan listo», que el mismo refutador señala en el caso 8.

## 3. Preguntas para el PO

- **Nueva K3. ¿Se puede habilitar la salida de un equipo cuyo plan no está listo sin señal?**
  - *Historia:* el encargado habilita la salida; el teléfono tiene un proyecto listo y otro sin mapa, y en el lugar no hay señal.
  - *Propuesta:* se habilita igual. El panel y el teléfono muestran qué proyectos están listos, y la oficina recibe una alerta. La salida no se traba.
- **Un agregado a K3-7.** Entendí que en Trayecto el teléfono es del encuestador y que el PO dejó en el usuario lo que toca su persona (el tema, en README §3). Si el encuestador eligió «sólo wifi», la regla de Q2 igual consultaría la configuración por datos móviles, aunque sean pocos KB.
  - *Propuesta:* sí, porque son pocos KB y se dice en la pantalla «qué ve la organización» (fila 29). ¿Va?
