# Jurado · lente «impacto»: qué cambia para quien usa la app en el campo

> Leí `README.md` §1, §5 y §7 y `comisiones/refutador.md`. No escribí ni leí los informes de las voces.

## 1. Votos

| Q | Voto | Clase | Por qué, desde el campo |
|---|---|---|---|
| Q1 | (a) en la primera versión y (c) para la segunda, **con una variante**: con cuenta, el trabajo en segundo plano no envía pero **cuenta los pendientes y publica él la notificación**, porque no necesita token | K3 | Si no, la notificación sólo sale con la app viva, que es justo cuando no hace falta. |
| Q2 | (b) | K2 | El encuestador no pierde una foto que el servidor extravió. Lo que cuesta es espacio en el teléfono (ver §3). |
| Q3 | (b), y **el comprobante dice «recibida, en revisión»**, no «enviada» ni «error» | K3 | Hoy un dato bien tomado se pierde por llegar tarde, y la persona nunca se entera. |
| Q4 | (b), y **el aviso por desfase también se le muestra a la persona**, no sólo en Diagnóstico, con «revisá la hora del teléfono». Descarto (c) | K2 | El desfase le impide ingresar (§2.8). Bloquear la captura deja a la cuadrilla sin trabajar. |
| Q5 | (c), con las cifras medidas | K2 (cifras K1) | Es lo único que hace terminar una foto grande con poca señal. Sin eso, la fila reintenta para siempre. |
| Q6 | (a) después de E2 a E4 | K2 | Mientras se recupera, la persona tiene que ver «reconectando» y no «sin servidor». |
| Q7 | (b) | K3 | El comprobante «todo enviado» con filas de otro dueño es la mentira que más daña la confianza en la bandeja. El aviso al cerrar sesión tiene que ofrecer «enviar ahora». |
| Q8 | (b), y **un aviso previo** («tu sesión vence en N días: conectate antes de salir») porque el vencimiento ya se conoce en el teléfono. (c) va al PO | K2 (b), K3 (c) | Avisar después del vencimiento llega tarde para quien ya está sin señal. |

Riesgo común a Q1, Q7 y Q8: todo descansa en notificaciones. Si la persona las niega (en Android 13 y posteriores es un permiso que se pide en tiempo de ejecución, `[SIN VERIFICAR]`), hace falta un respaldo: un aviso fijo dentro de la app.

## 2. Puntaje: 4 de 5

El conjunto corrige las tres fallas que la persona sufre en el campo sin enterarse: el dato que se pierde (Q2, Q3), el «todo enviado» falso (Q7) y la hora que miente (Q4). Le resto un punto porque, con cuenta y la app cerrada, el único canal hacia la persona es una notificación que no tiene quién publicarla ni respaldo si se niega el permiso.

## 3. Preguntas para el PO (K3 que el refutador no puso)

1. **Autoría o envío con la app cerrada.** En el modo por defecto (`Dispositivo`), el servidor no sabe quién encuestó (refutador §2.1); con cuenta, no se envía con la app cerrada (§2.3). ¿Qué pesa más en cada app, saber quién tomó el dato o que salga solo? Propuesta: Trayecto en `Dispositivo` con el encuestador como campo del formulario; RelevamientoVial con cuenta.
2. **Teléfono sin espacio con pendientes.** Q2 retiene los archivos más tiempo, y RelevamientoVial toma «capturas periódicas del asfalto, que pesan» (README §5). Nadie midió cuánto ocupa una jornada (refutador §2.2). ¿Qué hace la app cuando el espacio baja: avisa, frena la captura de fotos o deja seguir? Propuesta: avisar al llegar a un umbral, no borrar nunca lo pendiente y frenar sólo las capturas periódicas, nunca las manuales.
