# Jurado · lente coherencia · expediente 0004

> Pregunta de la lente: ¿la opción encaja con el contenedor, el puente, la bandeja y la configuración que ya existen, y con lo que el PO ya decidió (README §3)? Leí README §1, §3 y §8 y `comisiones/refutador.md`. Para Q5 comprobé qué son los «umbrales de aviso» de C-13: en `../0003-Sincronizacion-Resiliente/Propuesta.md` (líneas 63, 84 y 121) son el espacio libre y el desfase de la hora, y los dos los mide el contenedor.

## 1. Votos

| Q | Voto | Clase | Por qué, desde la coherencia |
|---|---|---|---|
| Q1 | **(b)** del refutador | K2 | Respeta las dos capas de §3 y el orden de C-3 (fijo > usuario > sugerido > por defecto). Para eso, el fijo tiene que ganar en cualquier nivel. El tema sigue fuera del juego porque en el esquema va con `fijable = false` (§3). |
| Q2 | **(b), con una variante** | K2, con la pregunta P1 | La configuración sigue bajando por el mismo camino de la sincronización, que es lo que dice el tramo 1 (§3), y no se abre un canal nuevo. La variante es que no se crean contactos de fondo nuevos por una red que el administrador no permitió: la excepción vale sólo para los pocos KB de configuración y reporte en un contacto que ya ocurre. Sin la variante, choca con «con qué red» de §3. |
| Q3 | **(b)** del refutador | K2 | Encaja con el evento `config.changed` del puente (C-4), que se emite en el punto seguro. En la bandeja, la versión de la configuración entra como un campo más del registro, en el contrato versionado del receptor. «La última que recibió» (§3) se lee como «la última que aplicó». |
| Q4 | **(b), con una variante** | K2 | El par sólo resuelve la copia de respaldo si la identidad del servidor cambia en cada restauración. Por eso tiene que ser una época que el procedimiento de restauración renueva, y no un dato que vuelve con la copia. Además, el índice del contenido ya usa otro orden (SemVer estricto, `Actualizador.cs:436-438`), y tener dos mecanismos para lo mismo no es coherente: o se unifican, o se dice por qué se separan. |
| Q5 | **(c) por etapas, con (a) en la primera versión** | K2 | Respeta la división entre contenedor y contenido: el trabajo de fondo corre sin el contenido. Toda la lista de C-13 (sincronización, envío, umbrales de aviso y tema inicial) es del contenedor, como afirma el refutador. Los ajustes del contenido irían en el paquete firmado del contenido, que ya se verifica (`VerificacionDelIndice.cs`). |
| Q6 | **(b)**, con (c) como pieza apagada por defecto | K2 | Cumple el criterio de §3 (cada capacidad es una pieza que se enciende o se apaga). «Volver a la anterior» como versión nueva respeta el orden de Q4 y el antirretroceso. |
| Q7 | **(b), con una variante** | K2 la regla; K3 el alcance (P2) | La regla «si la pieza está encendida, el receptor exige la credencial sin excepción» es la de la autenticación por piezas (ADR-0002). La variante: §3 pone la credencial en la primera versión sólo con cuenta. Darle credencial al modo sin cuenta exige un alta que hoy no existe (el código de un solo uso por QR, C-10). Por eso, en la primera versión la pieza se enciende sólo con cuenta, y el modo sin cuenta queda como pregunta al PO. |
| Q8 | **(b)** del refutador | K2 la mecánica; la K3-4 sigue | Coincide con §1: el equipo se identifica aparte del usuario, y en el modo sin cuenta no hay una persona autenticada que acepte. Que la salida nunca trabe el trabajo respeta que la captura no se bloquea (tramo 1). |

## 2. Puntaje

**4 de 5.** El conjunto se apoya en lo que ya existe: el camino de la sincronización, el puente versionado, el paquete firmado y la credencial por piezas. Tampoco reabre §3. Le falta el punto porque hay tres costuras sin decir:
- Q2 recorta la red que el PO dejó al administrador.
- Q7 extiende la credencial más allá del alcance «con cuenta» que fijó el PO.
- Q4 deja dos maneras de ordenar versiones y no resuelve la restauración si la identidad vuelve con la copia.

## 3. Preguntas para el PO

- **P1 (sobre §3, el envío con la app cerrada).** Entendí que la red que elige el administrador rige para las respuestas y los adjuntos, y no para los pocos KB de configuración y reporte que viajan en un contacto que ya ocurre. Lo entendí así porque, si no, un «sólo wifi» equivocado deja al equipo sin corrección (caso 4 del refutador). ¿Va? La historia: el encuestador de Trayecto paga sus datos. Propuesta: sí, con un tope medido de KB por día, visible en la pantalla «qué ve la organización».
- **P2 (alcance de la credencial).** ¿En la primera versión, el modo sin cuenta tiene credencial del teléfono, con un alta por código de un solo uso? ¿O sigue subiendo sin token, y entonces sin revocación posible? La historia: un teléfono sin cuenta se pierde con la app instalada, y hoy el receptor acepta sin token (`AutenticacionDelReceptor.cs:15`). Propuesta: en la primera versión, sólo con cuenta, como dijo el PO. En el modo sin cuenta, el panel avisa «este equipo no se puede revocar», y la credencial sin cuenta queda como pieza posterior.
