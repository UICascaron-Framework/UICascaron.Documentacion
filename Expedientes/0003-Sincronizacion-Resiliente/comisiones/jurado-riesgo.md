# Jurado · lente «riesgo» · expediente 0003

> Lente: qué puede salir mal y qué tan grave es. Leí `README.md` §1 y §7 y `comisiones/refutador.md`. No escribí ninguno de los informes.

**Riesgo cruzado (Q1 y Q8).** Las dos mitigaciones descansan en una notificación local. Desde Android 13 la notificación pide permiso al usuario: «If the user selects the don't allow option, your app can't send notifications» y «If a user installs your app on a device that runs Android 13 or higher, your app's notifications are off by default» (https://developer.android.com/develop/ui/views/notifications/notification-permission, página abierta). Si el usuario no da el permiso, el aviso no aparece y nadie se entera. Mínimo: pedir el permiso en contexto, verificarlo con `areNotificationsEnabled()` y, si falta, mostrar en la app y en Diagnóstico la marca «sin avisos».

## §1 Votos

| Q | Voto | Clase | Por qué, desde el riesgo |
|---|---|---|---|
| Q1 | (a) en la primera versión, (c) en la segunda, **más** la verificación del permiso de notificaciones | K3 | (b) deja una credencial que se usa sin la persona: si roban el teléfono, se puede subir con esa cuenta. (a) no es una garantía de entrega, sólo un aviso, y el aviso puede faltar sin que nadie lo note (ver el riesgo cruzado). |
| Q2 | (b) **más** un aviso de espacio libre | K2 | Con (a), perder una foto no tiene vuelta atrás; con (b), el riesgo pasa a ser el espacio, que se puede recuperar. Pero un registro que nunca llega a `Completo` acumula archivos sin límite, y el espacio de una jornada nadie lo midió. |
| Q3 | (b), validando contra la versión con la que se tomó y sin contarlo hasta que decida el administrador | K3 | Con (a) se pierde un dato que era válido cuando se tomó, y nadie lo ve. Con (b) el riesgo es que los casos se amontonen sin que nadie los mire, algo visible y que se puede corregir. |
| Q4 | (b), **y** aplicar el mismo desfase al vencimiento de la sesión | K2 | (c) frena el trabajo en el campo por un reloj mal puesto: es lo más grave. Con (b) solo, si el reloj salta hacia adelante, la sesión se sigue dando por vencida (§2.8). |
| Q5 | (c) con cifras medidas, **más** un contador de intentos por adjunto que se vea en Diagnóstico | K2 (cifras K1) | Con (a), un adjunto que no termina nunca reintenta para siempre sin llegar a carta muerta: la falla es silenciosa. Hasta tener las cifras, tiene que verse. |
| Q6 | (a), con B2 cancelando el PUT en curso y B4 sólo si E3 lo justifica; medido en un teléfono real | K2 | Si B2 no cancela el pedido en curso, ese pedido queda colgado del cliente viejo. El doble envío lo cubre la idempotencia (P7). Lo medido en el emulador no vale para el teléfono. |
| Q7 | (b) | K3 | (a) recorta lo que ya existe. (c) deja que un usuario envíe con la identidad de otro. Falta un riesgo: con el modo `Dispositivo` por defecto, el servidor no sabe quién encuestó (ver §3). |
| Q8 | (b) K2; (c) al PO | K2, K3 | El aviso llega con el mismo atraso que la red con App Standby (más o menos una vez por día) y tiene el mismo riesgo de permiso que Q1. Si se alarga la renovación, el teléfono robado queda expuesto más tiempo. |

## §2 Puntaje: 4 de 5

Ataca las pérdidas que no tienen vuelta atrás (Q2 y Q3) y le quita a B5 la promesa de una garantía que no da. Le resto uno porque las mitigaciones dependen de avisos que pueden faltar sin que se note, porque el espacio quedó sin medir y porque el paso atómico de P2 con varias instancias del receptor (§2.5) no tiene pregunta ni dueño.

## §3 Preguntas para el PO (K3 que el refutador no puso)

1. **Autoría en modo `Dispositivo`.** En el modo que viene por defecto, el servidor no sabe qué persona tomó cada registro (§2.1). ¿Se acepta en un instrumento de relevamiento? Entendí que importa para auditar la calidad del dato y para detectar fraude. Propuesta: registrar en cada fila quién la tomó, aunque el dueño de la fila siga siendo el teléfono.
2. **Teléfono lleno.** Cuando el espacio libre baja de un umbral por las fotos pendientes, ¿se bloquea la captura nueva o sólo se avisa? Propuesta: avisar al llegar al umbral y bloquear sólo cuando ya no entre ni un registro completo.
