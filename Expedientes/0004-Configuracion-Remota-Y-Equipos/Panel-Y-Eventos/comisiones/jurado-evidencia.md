# Jurado · lente evidencia · Segunda parte · Panel y eventos

Pregunta de la lente: ¿la fuente sostiene la opción? Leí el README (§3) y `refutador.md`. No abrí las voces.

## §1. Votos

- **Q1. Bloqueo: (b), K2.** La refutación §2.2 sale del reparto de responsabilidades: la pantalla la dibuja el contenido. La fuente de P3a ([W8] de la primera parte) quedó refutada en la forma. (b) no tiene fuente externa, pero se deduce del diseño y se puede comprobar en el código del puente.
- **Q2. Volver a lo sugerido: (b), K3.** P1b no tiene fuente («propia»). Lo único que la sostiene es la Confirmación A del README §3, y esa confirmación obliga a apagarla en Trayecto. Va al PO.
- **Q3. Equipo suelto: (b), K2.** El riesgo del id que cambia se apoya en código citado (`IdentidadDelDispositivo.cs:14-24`). P2 se apoya en Intune [P1], que figura como «no comprobada». Variante: (b) y una prueba de reinstalación antes de cerrarla. Hoy está [SIN VERIFICAR].
- **Q4. Estados: (a) en su mínimo, K2.** Los estados «al estilo de Intune» [P1][P2] no tienen cita literal. El estado «el contenido no la usa» es propio. Los nombres de Intune quedan [SIN VERIFICAR] hasta citar la página.
- **Q5. Qué viaja: (b), K1 para E2.1 y K2 para `contenidoNoListo`.** Es la mejor sostenida: el mensaje crudo viaja hoy (`CapturaDeFallas.cs:42-44` y `70-73`) y la respuesta 5 del PO pide lo contrario. `contenidoNoListo` se deduce del caso del WebView, sin fuente.
- **Q6. Acuse y topes: (b), K2, con las cifras marcadas.** El defecto de E2.4 (orden por prioridad y acuse por la última `sec`) se puede deducir y comprobar. En cambio, los 16 KB, los 64 KB, el tope por día y los 2 × 64 KiB son [SUPUESTO]: hay que medirlos antes de fijarlos.
- **Q7. Sincronización caída: (b) ahora, K2; el cruce de (c), condicionado.** Los 128 bytes de la API 30 tienen cita literal y URL oficial. El silencio como señal no tiene fuente. El cruce depende de que el servicio guarde la versión, y eso está [SIN VERIFICAR]. Entra cuando se compruebe en ese servicio.

## §2. Puntaje: 3/5

Hay refutaciones con archivo y línea, y dos citas oficiales literales (WCAG 1.4.4 y ActivityManager). Pero 9 de las 21 filas están «no comprobadas» o «sin fuente», las referencias a Intune nunca se abren, y ninguna cifra (topes, rotación, 90 días) viene de una medida.

## §3. Preguntas para el PO

1. **El cruce con el servicio de notificaciones (Q7 c).** Mandar `instalacion.id` como atributo del registro de notificaciones crea un dato vinculable nuevo, que no figura en la lista «Sí» de la pregunta 5. El README §3 dice que lo que va más allá vuelve al PO. ¿Se agrega, y se dice en «qué ve la organización»? Propuesta: sí, si el servicio es propio. Si el dato pasa a un proveedor externo, no.
