# Jurado · lente «riesgo» · Segunda parte · Panel y eventos

Lente: qué puede salir mal y qué tan grave es. Leí README §3 y el refutador §1, §3 a §5. No abrí las voces.

## 1. Votos

- **Q1. Bloqueo: (b), K2, con una variante.** Que el contenedor niegue `config.set` deja un solo punto de control. Con (a) o (c), un contenido mal hecho se saltea el candado. El riesgo grave es otro: dejar trabada a la persona en el lugar y sin señal (K3 2 y 3 del refutador). Variante: la lista de lo que nunca se bloquea la hace cumplir el contenedor desde la primera versión, no el contenido.
- **Q2. Volver a lo sugerido: (b), K3, al PO.** (c) deja el caso de los datos que no suben durante semanas. (a) pisa la elección de la persona en todas las apps. (b), con aviso en la app y con registro, es lo que menos rompe.
- **Q3. Equipo suelto: (b), K2, con una variante.** Riesgo: el alias se reusa en un alta nueva y la excepción pasa a otro equipo. Además, sin vencimiento las excepciones quedan para siempre. Variante: la excepción cae al revocar el equipo o darlo de alta de nuevo, y la lista muestra desde cuándo rige cada una. El vencimiento queda para después.
- **Q4. Estados: (a), K2.** Con (b), el administrador cree que el valor se aplicó cuando el contenido no lo usa. Es una falsa seguridad y es el riesgo mayor del panel.
- **Q5. Falla: (b), K1, con una condición.** La «huella» no puede llevar texto libre ni la pila, porque la respuesta 5 del PO lo prohíbe. Hace falta una prueba que demuestre que ningún texto libre cruza (ver §3).
- **Q6. Acuse y topes: (b), K2, con una condición.** Con el tope por día se pierden eventos en silencio, y hoy no hay contador de descartes (`ColaDeReportes.cs:105-110`). El contador entra en la primera versión junto con el tope, no después. Con (c) se pierden eventos, como dice el propio refutador.
- **Q7. Sincronización: el mínimo, (b) más `instalacion.id`, K2. (c) queda condicionada.** Riesgos que veo:
  - El cruce con el servicio de notificaciones une identidades, y eso tiene que figurar en «qué ve la organización».
  - Los 128 bytes existen sólo desde la API 30 y no tienen par comprobado en iOS.
  - «El silencio como señal» no tiene fuente: en la primera versión, que informe y no que alarme.

## 2. Puntaje

**3 de 5.** Cubre los riesgos graves: el bloqueo de la persona, que el panel muestre un estado falso y la privacidad de la falla. Quedan sin cerrar las excepciones sin vencimiento, el tope sin contador, el silencio sin fuente y el cruce de identidades.

## 3. Preguntas para el PO (K3 que el refutador no puso)

1. **La huella de la falla.** La huella es un resumen de una sola vía calculado a partir de la pila, sin texto. Entendí que no es «la pila» que excluye la respuesta 5, porque desde ella no se puede reconstruir la pila. ¿Va así? Esto toca la respuesta 5.
2. **El cruce con las notificaciones.** Si se adopta Q7 (c), la organización puede unir la instalación con su registro de notificaciones. ¿Se agrega a «qué ve la organización»? Esto toca la respuesta 6. Propuesta: sí; si no se agrega, (c) no entra.
