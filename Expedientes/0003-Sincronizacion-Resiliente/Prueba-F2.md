# Prueba medida de la bandeja · Expediente 0003 · Sincronización resiliente

Este informe mide en un emulador Android cómo entrega la bandeja (outbox) de la demo cuando el DNS tarda, la red es lenta o se corta en medio de una foto. Sigue el diseño de `Informe.md` §7. Las corridas, una por renglón, están en `prueba-f2/corridas.csv`.

## Índice
1. Palabras
2. Banco de prueba
3. Resultados
4. Lectura
5. Lo que no se midió
6. Qué cambia en la Propuesta

## 1. Palabras
| Palabra | Qué quiere decir |
|---|---|
| E1 … E7 | Escenarios de `Informe.md` §7 |
| D | Demora del DNS propio, en segundos, para el nombre del receptor |
| m1 | Claves aceptadas / esperadas |
| m2 | Claves contadas más de una vez. «Envíos extra» son los POST de más que registró el receptor |
| m3 | Filas con todas sus fotos, con la misma huella / filas con fotos |
| m4 | Primera llegada − momento en que el servidor queda alcanzable, en segundos |
| m5 | Última llegada − primera, en segundos |
| PUT sin 201 | Subidas de foto que el receptor empezó y no terminó |
| Chequeo de salud | `GET /salud` del monitor de red, con un tope de 3 s |
| Mediana / máx | De las corridas válidas del escenario |

## 2. Banco de prueba
- **Emulador:** Android 14 (API 34) con WebView 113, dentro de un contenedor con 1,2 CPU. Por esa CPU, los tiempos pueden salir algo más largos que en un teléfono.
- **App:** la demo en Debug de la versión 0.6.1, con el receptor por un nombre propio.
- **Receptor:** el de la demo, en la misma red interna.
- **DNS propio:** contesta el nombre del receptor con TTL de 30 s y la demora D. Deja una bitácora por consulta.
- **Carga:** las filas se encolan por el puente (`encuestas.enqueueRespuesta`), como lo hace el contenido. Las fotos son JPEG válidos de 300 KB, 1 MB y 3 MB.
- **Escenarios:** la red se cambia con la consola del emulador (`network speed`, `network delay`) y con `svc wifi`.
- **Conteo y relojes:** se cuenta en el receptor, por clave y por huella. Todos los relojes son del mismo equipo.

## 3. Resultados
| Escenario | Corridas (válidas) | m1 | m2 · envíos extra | m3 | m4 (s) | m5 (s) | PUT sin 201 |
|---|---|---|---|---|---|---|---|
| E1 · red estable, 15 filas + 5 con fotos | 5 (5) | 1,0 | 0 · 0 | 1,0 | 0,24 / 0,26 | 2,32 / 2,37 | 0 |
| E3 · D = 0 s | 5 (5) | 1,0 | 0 · 0 | 1,0 | 5,98 / 6,15 | 1,19 / 1,45 | 0 |
| E3 · D = 2 s | 5 (5) | 1,0 | 0 · 0 | 1,0 | 5,90 / 5,97 | 1,40 / 1,56 | 0 |
| E3 · D = 5 s | 5 (5) | **0** | 0 · 0 | 0 | — | — | 0 |
| E3 · D = 15 s | 5 (5) | **0** | 0 · 0 | 0 | — | — | 0 |
| E3 · D = 30 s | 5 (5) | **0** | 0 · 0 | 0 | — | — | 0 |
| E5 · `speed edge`, 3 filas con una foto cada una | 3 (3) | 1,0 | 1 / 3 · 57 / 200 | 1,0 | 544,85 / 615,2 | 40,2 / 65,5 | 1 / 18 |
| E5 · `speed umts`, ídem | 3 (3) | 1,0 | 3 / 3 · 18 / 18 | **0,33** / 0,67 | 0,2 / 20,3 | 40,3 / 60,2 | 17 / 18 |
| E5 · `delay gprs`, ídem | 3 (3) | 1,0 | 0 · 0 / 1 | 1,0 | 0,2 / 0,5 | 0,45 / 0,52 | 0 |
| E6 · `umts`, 1 fila con 3 fotos de 1 MB, 3 cortes de 5 s | 5 (5) | 1,0 | 1 · 9 / 10 | **0** | — | — | 5 / 6 |
| E2 · de wifi a datos a los 3 s y a los 10 s | 10 (0) | — | — | — | — | — | — |

Fuera de la tabla, de la bitácora de la app:
- **E3 con D ≥ 5 s:** el monitor de red anota en cada intento «red: salud falla (sin respuesta en 3 s)» y la app queda sin servidor con la red andando. El DNS propio registró consultas en cada corrida (4 con D = 5 s, 9 con D = 15 s), así que ninguna caché contestó.
- **E6:** al final de cada corrida, a los 420 s, el receptor tenía la fila aceptada y 0 de sus 3 fotos.

## 4. Lectura
**Lo medido:**
- Con la red sana, todo llega una sola vez: m1 = 1, m2 = 0 y m3 = 1.
- Al volver la red, la primera fila tarda unos 6 s (E3 con D = 0 y 2 s).
- Con un DNS de 5 s o más, no llega nada mientras dura la demora.
- Con la subida de `edge` o `umts`, que es de unos 120 kbit/s, la foto de 300 KB llega y las de 1 MB y 3 MB no terminan en 10 minutos.
- En E6, ninguna foto de 1 MB llegó y el receptor muestra la fila como aceptada.

**Lo interpretado:**
- **Los 6 s al volver la red** coinciden con el primer reintento del monitor (5 s, `MonitorDeRed.cs`) más el chequeo de salud.
- **El DNS de 5 s o más** confirma la cuenta de vB 10: el chequeo de salud tiene un tope de 3 s, así que la resolución nunca entra y la causa es (b), la resolución lenta. Por qué el resolvedor vuelve a consultar en cada intento, con un TTL de 30 s, no se miró.
- **Las fotos de 1 MB y 3 MB** confirman vB 8 y vE 18: el tope de 20 s por pedido corta la subida, y se reintenta sin fin.
- **E6 no separa el corte del tope:** las fotos de 1 MB no terminan en `umts` ni sin cortes, así que lo que impidió la entrega fue el tope.
- **La fila aceptada sin sus fotos** confirma vE 13: no hay estado incompleto.
- **Los envíos extra de `edge`** (57 POST de más en la mediana) y su m4 de 545 s salen de respuestas cortadas por el mismo tope. Esa m4 se repite antes de usarla, porque esas corridas siguieron a las de E3 con D = 15 s.

## 5. Lo que no se midió
- **E2 no quedó medido:** con la red completa, las 20 filas llegan en unos 2 s, antes de cualquier corte, así que las 10 corridas son inválidas.
  - **Segundo intento (2026-12-23):** se repitió con la red `umts`, 2 filas sin fotos y 1 con una foto de 300 KB, cortando el wifi 3 s después de la primera llegada. El corte cae a mitad de la subida de la foto (las 3 filas llegaron antes y la foto no), pero el emulador del banco no tiene SIM. Al apagar el wifi, la radio queda fuera de servicio (`dumpsys telephony.registry`: `OUT_OF_SERVICE`; `Active default network: none`; un ping falla) y el teléfono queda sin red, no pasa a datos. La foto no llegó en 300 s. La corrida de prueba prueba el guion, no el paso a datos.
  - **Qué hace falta para medirlo:** un teléfono real con datos móviles, con un receptor alcanzable desde internet (decisión del dueño del producto), o un emulador con el simulador de módem activo y una SIM emulada.
- **E4 y E7:** E4 no se corrió; E7 espera el envío con la app cerrada.
- **Los casos de vE (P11):** matar la app entre el 201 y el `.ok`, y corromper un byte.
- **El teléfono real:** el paso de wifi a datos en un teléfono necesita un receptor alcanzable desde internet. Está pendiente de la decisión del dueño del producto.
- **Las repeticiones:** E5 tuvo 3 corridas por perfil y E1, E3 y E6 tuvieron 5.

## 6. Qué cambia en la Propuesta
- **Orden 2, topes del adjunto:** ya tiene su cifra. Con unos 120 kbit/s de subida, 20 s alcanzan para unos 300 KB. Con un solo tope por pedido, una foto de 1 MB en red lenta no llega nunca, así que hace falta un tope que crezca con el tamaño del adjunto o con la velocidad medida, y un aviso al encuestador.
- **Orden 5, B4:** ya tiene su dato. Con un DNS de 5 s o más, el chequeo de salud de 3 s deja la bandeja sin enviar con la red sana. Conviene separar el tope de la resolución del tope del pedido, o no tratar el tope del chequeo como falta de servidor.
- **Orden 1, paquete completo:** E6 muestra en el receptor el caso que motiva el estado incompleto: una fila aceptada sin sus fotos.
