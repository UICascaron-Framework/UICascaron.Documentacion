# Devolución: la historia de la encuesta y las preguntas de la maqueta de Trayecto

> La redactó Mi-Claudia con el PO, desde el sábado 19/12/2026 a las 22:05 hasta el domingo 20/12/2026 a las 11:49, cuando el PO decidió la última pregunta de §5. Es para UICascaron.
> Responde las preguntas que la mesa de experiencia de usuario dejó sobre la maqueta de Trayecto (fila #735). Antes de responderlas, cierra la historia de la encuesta, que el pedido inicial dejó abierta.
> Se lee solo, sin otros documentos. Las fuentes están al final.

## Índice

1. [Para qué es este documento](#1-para-qué-es-este-documento)
2. [Palabras](#2-palabras)
3. [La historia de la encuesta](#3-la-historia-de-la-encuesta)
   - 3.1 [De punta a punta](#31-de-punta-a-punta)
   - 3.2 [Los encuestadores: plantilla y asignación](#32-los-encuestadores-plantilla-y-asignación)
   - 3.3 [Las dos variantes del cierre](#33-las-dos-variantes-del-cierre)
   - 3.4 [Qué decide si una encuesta cuenta](#34-qué-decide-si-una-encuesta-cuenta)
   - 3.5 [Qué cambia en el pedido inicial y en la idea inicial](#35-qué-cambia-en-el-pedido-inicial-y-en-la-idea-inicial)
4. [Por qué la historia no estaba cerrada](#4-por-qué-la-historia-no-estaba-cerrada)
5. [Las preguntas de la maqueta, una por una](#5-las-preguntas-de-la-maqueta-una-por-una)
6. [Fuentes](#6-fuentes)

## 1. Para qué es este documento

Trayecto es la app de ejemplo de UICascaron para encuestas de movilidad. Antes se llamaba EncuestaMovilidadUrbana. La mesa de experiencia de usuario, con un experto en encuestas de movilidad, revisó dos veces la primera maqueta y dejó once preguntas de contenido y una de proceso.

Varias de esas preguntas nacen de un mismo hueco: nunca se escribió la historia completa de una encuesta, desde que se abre hasta que se cierra y se procesa. Por eso este documento:

1. cierra primero esa historia (§3);
2. cuenta por qué quedó abierta (§4);
3. responde las preguntas una por una (§5).

## 2. Palabras

| Palabra | Qué quiere decir |
|---|---|
| **Encuesta** | Un relevamiento con su formulario, su período de vigencia y sus encuestadores asignados. Por ejemplo, «movilidad de marzo». |
| **Formulario** o **cuestionario** | Las preguntas que el encuestador le hace a la persona, en pasos. La app lo baja del servidor. |
| **Administrador** | El único usuario del panel de control. Hace todo lo de la encuesta: plantilla, alta, asignación, seguimiento, rechazo de entregas y publicación. |
| **Encuestador** | Usa sólo la app. No accede a ninguna función del administrador. |
| **Plantilla** | Los encuestadores dados de alta en el panel de control. Existen aunque no haya ninguna encuesta abierta. |
| **Asignación** | El vínculo entre un encuestador de la plantilla y una encuesta. Habilita al encuestador a trabajar en esa encuesta mientras dura su período. |
| **Edición** | Cada versión del cuestionario. Una edición ya lanzada admite sólo correcciones que no cambian el sentido de las preguntas. |
| **Período activo** | El tiempo entre la apertura y el cierre de la encuesta. Lo que se toma o llega dentro del período entra en la estadística, según la regla de §3.4. |
| **Cierre** | El fin del período, en la fecha que se fija al abrir la encuesta. El administrador la puede extender (§3.3). |
| **Fuera de período** | La marca de una respuesta que no cumple la regla del período. Queda a la espera de lo que decida el administrador: si acepta el paquete, entra en la estadística; si no, se guarda para auditoría y puede figurar en el informe, pero no entra en ningún cálculo ni en lo publicado (§3.3). |
| **Paquete** | Las entregas de un encuestador que llegan juntas en una sincronización. |
| **Procesar** | Calcular los resultados con las respuestas válidas. Lo ejecuta el administrador, y lo procesado ya no cambia. |
| **Reprocesar** | Volver a calcular una encuesta ya procesada, por ejemplo para sumar un paquete tardío aceptado. Lo ejecuta sólo el administrador, a pedido, y queda registrado (§3.4). |
| **Mesa UX** | La mesa de experiencia de usuario de relevamiento de campo. El PO le delegó la firma de la primera maqueta, con un experto en encuestas de movilidad sumado. |

## 3. La historia de la encuesta

### 3.1 De punta a punta

Lo que sigue es la historia que contó el PO, ordenada en pasos. Las palabras del PO están en §6.

1. **Armar la plantilla.** En el panel de control, el administrador da de alta a los encuestadores.
2. **Abrir.** En el panel se da de alta la encuesta: su formulario, su período de vigencia y los encuestadores de la plantilla que trabajan en ella (§3.2).
3. **Bajar.** El encuestador entra la primera vez, con señal, con el código de alta de un solo uso o con la cuenta de su teléfono (pregunta 7). Después abre la app con el bloqueo del teléfono. La app baja el formulario de la encuesta a la que está asignado. Ese formulario vale para el período, desde que abre hasta que cierra.
4. **Encuestar.** El encuestador toma encuestas en la calle, con o sin señal, durante meses si hace falta.
5. **Sincronizar.** Con señal, la app sube lo pendiente y baja lo que cambió: el formulario corregido, el período y la asignación. Lo hace sola, según la configuración, o cuando el encuestador toca «Sincronizar». Al terminar, muestra el comprobante «Datos sincronizados» (pregunta 3).
6. **Cerrar.** El período cierra en la fecha fijada, que el administrador puede extender. El encuestador sin señal sigue tomando encuestas hasta que sincroniza (§3.3).
7. **Procesar.** El administrador procesa la encuesta. Son válidas las respuestas tomadas dentro del período (§3.4). Las demás quedan marcadas «fuera de período», y el administrador decide si acepta cada paquete. Lo que no acepta no entra en los cálculos, pero puede figurar en el informe. Una vez procesada, la encuesta ya no cambia, salvo que el administrador la reprocese.
8. **Publicar.** Los resultados salen por cortes, sin que se pueda reconocer a nadie.

**Consecuencia para el cuestionario.** Como el formulario vale para su período, no cambia en medio de la encuesta. Se admiten sólo correcciones que no cambian el sentido. Un cuestionario nuevo es una encuesta nueva, con su propio período. Si el encuestador tiene una encuesta a medio hacer cuando llega una corrección, la termina con lo que tenía. Así se cumple el criterio de éxito «una encuesta empezada con la v1 termina con la v1».

### 3.2 Los encuestadores: plantilla y asignación

La pregunta es si los encuestadores se dan de alta por cada encuesta o una sola vez.

Hay dos casos reales, y el sistema tiene que servir para los dos:

- **Un censo nacional.** Los encuestadores se contratan para ese relevamiento y valen sólo mientras dura.
- **Una empresa de opinión pública.** Tiene encuestadores fijos que trabajan en una encuesta tras otra.

**Decisión del PO:** los encuestadores se dan de alta una vez, en la plantilla. Cuando se da de alta una encuesta, se le asignan encuestadores de la plantilla.

**Lectura de Mi-Claudia, para que sirva a los dos casos:**
- **La vigencia está en la asignación, no en el usuario.** El encuestador existe en la plantilla. Lo que vence con el período es su asignación a esa encuesta. Cuando la encuesta cierra, ningún asignado puede seguir tomándola.
- **El censo** se arma con una plantilla nueva, asignada entera a su encuesta. Al terminar, el administrador da de baja o inhabilita a esos encuestadores, con lo que el panel ya tiene.
- **La empresa** reutiliza la misma plantilla y asigna a cada encuesta los que trabajan en ella.
- **La app** baja sólo los formularios de las encuestas a las que el encuestador está asignado y que están vigentes. En esta versión hay una sola encuesta abierta a la vez, porque «varias encuestas para tomar a la vez» quedó afuera. El modelo ya permite más para una versión siguiente.

**Preguntas que surgen**, a tratar de a una:

| N.º | Pregunta | Propuesta de Mi-Claudia | Estado |
|---|---|---|---|
| H-1 | ¿Se puede sumar o sacar un encuestador con la encuesta en curso? | Sí, las dos cosas. Al sacarlo, lo que ya tomó cuenta según la regla del período y lo pendiente se puede seguir enviando, pero no puede tomar encuestas nuevas. El teléfono se entera en la próxima sincronización. | **Decidida por el PO** (19/12, 23:21): va la propuesta |
| H-2 | ¿Quién maneja el panel? El pedido inicial nombra a «coordinación» y a un «administrador» como si fueran dos roles del panel. | Hay dos clases de usuario. El **administrador** es el único que entra al panel y hace todo: la plantilla, la encuesta, la asignación, el seguimiento, el rechazo de entregas y la publicación. Los **encuestadores** usan sólo la app y no acceden a ninguna función del administrador. «Coordinación» deja de ser un rol aparte. | **Decidida por el PO** (19/12, 23:28) |
| H-3 | ¿Qué pasa si un encuestador hizo mal el procedimiento? | Ver abajo. | **Decidida por el PO** (19/12, 23:21); el detalle, aceptado sin cambios (23:28) |

**H-3: ver y rechazar las entregas de un encuestador.**

**Decisión del PO:** el administrador ve las entregas de cada encuestador y las puede rechazar, todo desde el panel. El caso típico es un encuestador que hizo mal el procedimiento.

**Propuesta de Mi-Claudia para el detalle:**
- **Ver:** el seguimiento se puede filtrar por encuestador. Muestra cuántas entregas tiene, de qué días y en qué estado está cada una.
- **Rechazar:** se puede rechazar una entrega suelta o todas las de un encuestador entre dos fechas. El administrador escribe el motivo.
- **Qué pasa con lo rechazado:** no se borra. Queda marcado «rechazada por el administrador», con el motivo y quién lo hizo. No entra en los cálculos, igual que lo que queda fuera de período, pero se ve en la auditoría y puede figurar en el informe.
- **Se puede deshacer:** si fue un error, el administrador la vuelve a aceptar.
- **Lo ya publicado no cambia:** un corte publicado queda como salió. El rechazo cuenta desde el corte siguiente, y ese corte dice cuántas entregas se rechazaron.
- **Nombre:** hoy la maqueta llama «Rechazada» a lo que rechaza el servidor. Con esto hay dos rechazos distintos, y se nombran en la pregunta 3 de §5.

### 3.3 Las dos variantes del cierre

El PO planteó dos variantes. Lo que cambia entre ellas es qué hace el teléfono cuando el período cierra.

| | **Variante A: el formulario sabe cuándo termina** | **Variante B: se toma sin límite y el cierre es manual** |
|---|---|---|
| Cómo cierra | Por fecha. El formulario baja con la fecha de cierre. | El administrador lo cierra a mano, cuando decide. |
| Qué hace la app al cerrar | Deja de ofrecer «Encuestar», aunque no tenga señal, y muestra «La encuesta cerró: sólo enviar». Lo pendiente se sigue enviando. | Nada. El encuestador sigue tomando y, cuando sincroniza, manda todo. Con señal, sigue mandando aunque el período ya esté cerrado. |
| Qué ve el encuestador | «La encuesta cierra el 31/03» desde el primer día. | No sabe que cerró hasta que sincroniza. |
| Qué pasa con lo tomado después del cierre | No se puede tomar. | Llega y queda «fuera de período». |
| A favor | El encuestador no pierde trabajo en encuestas que no van a contar, y no se piden datos personales que no se van a usar (la ley pide no juntar datos de más). | Es la más simple de construir. El administrador cierra cuando quiere, sin fijar fecha antes. |
| En contra | La fecha la controla el reloj del teléfono, que se puede cambiar. Si el administrador quiere cerrar antes, el teléfono se entera recién al sincronizar. | Un encuestador sin señal puede pasar semanas tomando encuestas que no cuentan, con datos personales de gente que respondió para nada. |

**Qué había tomado el pedido inicial.** La B, sin decirlo. El pedido dice que lo que llega con el período cerrado se guarda para auditoría y no entra en los cálculos, pero no dice qué hace la app al cerrar. Tampoco dice si el cierre es por fecha o manual: sólo que el período es «el ciclo que se define al lanzarla».

Mi-Claudia había propuesto la A, con el cierre manual como excepción, para no tomar encuestas que no fueran a contar.

**Decisión del PO (19/12, 23:36): ni A ni B, una tercera. El encuestador sigue tomando hasta que sincroniza, y el administrador decide.** El caso que la explica: un encuestador en una isla, moviéndose en una situación difícil, sigue tomando encuestas después del cierre porque no tiene cómo enterarse. Puede tener una causa justificada. En un censo de población, por ejemplo, hay una fecha de cierre, pero en la práctica las entregas se extienden.

- **Antes de sincronizar:** la app no frena al encuestador por la fecha. Sigue tomando encuestas.
- **Al sincronizar:** el paquete llega al servidor. Lo que cumple la regla del período (§3.4) entra solo. Lo que no la cumple queda «fuera de período», a la espera del administrador.
- **El administrador decide** si acepta el paquete, porque puede tener una causa justificada. Si lo acepta, entra en la estadística. Si no, queda para auditoría y para el informe.
- **El período se puede extender:** el administrador puede correr la fecha de cierre, y los teléfonos se enteran en la próxima sincronización.
- **Después de sincronizar con el período cerrado,** el teléfono ya sabe que la encuesta cerró: deja de ofrecer «Encuestar» y sólo envía.

**Propuesta de Mi-Claudia para el detalle** (aceptada: el PO no la corrigió):
- **Aviso sin freno:** si pasó la fecha de cierre que el teléfono conoce y no hay señal, la app sigue dejando encuestar, pero muestra «El período terminó el 31/03. Lo que tomes queda para que el administrador decida». El encuestador sabe que esas encuestas pueden no contar.
- **Aceptar el paquete:** funciona igual que el rechazo de la H-3, pero al revés. El administrador ve el paquete fuera de período por encuestador y fechas, lo acepta entero o en parte y escribe el motivo. Todo queda registrado, y lo aceptado entra desde el corte siguiente.

### 3.4 Qué decide si una encuesta cuenta

Hay dos relojes posibles:

- **La hora en que se tomó.** La anota el teléfono al guardar la encuesta.
- **La hora en que llegó.** La anota el servidor al recibirla.

Hoy el pedido inicial dice que decide la hora de llegada. Es un supuesto de Mi-Claudia del 9/12, porque el reloj del teléfono no prueba cuándo se tomó la encuesta. Ese supuesto tiene un costo: una encuesta tomada dentro del período pero enviada después del cierre, por ejemplo por un encuestador que estuvo semanas sin señal, queda fuera de la estadística. Eso choca con la meta principal del producto, que es que toda encuesta tomada sin señal, aunque pasen meses, llegue al servidor sin perderse.

**Propuesta de Mi-Claudia: decide la hora en que se tomó.**
- Lo que se tomó dentro del período cuenta solo, llegue cuando llegue.
- Lo que se tomó después del cierre queda «fuera de período», y el administrador decide si acepta el paquete (§3.3).
- Si la hora de toma que trae una encuesta es posterior a la de llegada, el reloj del teléfono estaba mal: el servidor la marca para que el administrador la revise.
- Se retira el supuesto [MC] de la hora de llegada.

Con la decisión de §3.3, el riesgo de que alguien cambie el reloj del teléfono queda acotado: lo dudoso no se descarta solo, lo revisa el administrador.

**El caso que lo decidió:** el encuestador de la isla toma 10 encuestas antes del cierre y 5 después, y sincroniza un mes más tarde. Con la hora de llegada, las 15 quedan fuera de período y el administrador tiene que revisar también las 10 que estaban bien. Con la hora de toma, las 10 entran solas y al administrador le llegan sólo las 5 tardías.

**Decisión del PO (20/12, 00:15): cuenta la hora en que se tomó. El teléfono fiscaliza.** Y la encuesta se cierra del todo al procesarla:
- **Procesar es un acto del administrador, y lo procesado no vuelve atrás.** Si un paquete llega dos años después, ya no tiene sentido sumarlo: queda para auditoría y para el informe.
- **Reprocesar** es la única forma de cambiar una encuesta procesada, y lo ejecuta el administrador.

**Lectura de Mi-Claudia, para que la historia cierre:**
- **Antes de procesar,** el administrador acepta o no los paquetes fuera de período (§3.3) y rechaza entregas mal tomadas (§3.2, H-3).
- **Después de procesar,** todo lo que llega queda marcado «llegó después de procesar». Se ve en el seguimiento y en la auditoría, pero no cambia nada.
- **Al reprocesar,** el administrador elige qué suma y escribe el motivo. El resultado anterior se conserva: lo ya publicado queda como salió, y el reproceso sale como un corte nuevo que dice qué cambió.
- **El control del reloj** sigue: si la hora de toma es posterior a la de llegada, el servidor la marca para revisar.
- Se retira el supuesto [MC] de la hora de llegada.

### 3.5 Qué cambia en el pedido inicial y en la idea inicial

Con la historia cerrada (§3.1 a §3.4), se corrigen dos documentos.

**El pedido inicial de Trayecto** pasa a una versión nueva, que vuelve al PO para un «sí» explícito, porque cambia una regla del problema:
- §2: se saca «el cuestionario puede cambiar en curso, y el encuestador tiene que pasar a la versión nueva sin dejar de encuestar». Se reemplaza por la historia de §3.1.
- §3 y §4: se suman la plantilla de encuestadores y su asignación a cada encuesta (§3.2).
- §4: la regla del período pasa a decir cómo cierra, qué hace la app al cerrar (§3.3) y qué reloj decide (§3.4).
- §10: sale el riesgo «[MC] la hora de llegada decide el período», porque el PO eligió la hora de toma.
- §4: se suman procesar y reprocesar como actos del administrador.

Además, el pedido inicial suma lo que el PO decidió en §5:
- el cuestionario: qué mide, qué va en cada paso y la pregunta filtro (preguntas 4, 10 y 11);
- los datos personales: entra el email y sale el DNI, y la dirección se anota con calle y altura si la persona no da datos personales. Esto cambia la decisión del 9/12;
- los nombres de cada situación, la sincronización con su comprobante y la configuración en dos capas (pregunta 3);
- el tema (5), el desbloqueo sin perder lo cargado (6), las dos formas de entrar y el reseteo (7), la anulación (8), la versión a la vista (9) y la regla del parche chico de la mesa (P).

**La idea inicial reutilizable** (la del laboratorio de ideas iniciales) suma la plantilla y la asignación, los pasos «Abrir» y «Cerrar», la regla del período y el cuestionario de la calle, con la edad calculada a partir del año de nacimiento. El PO pidió el 9/12 que la regla del período quedara ahí «para que sea reutilizado por otros», y no se hizo (§4). La escribe Mi-Claudia como idea V2, para que sirva también a otros proyectos.

## 4. Por qué la historia no estaba cerrada

El PO preguntó por qué no se cerró la historia al redactar la idea inicial, con lo que ya se sabía. Esto es lo que falló, en orden.

1. **La idea inicial no tenía principio ni fin.** La escribió una sesión de agente el 3/12, a partir del ejemplo base del laboratorio. Sus pasos son Preparar, Recibir, Encuestar, Enviar, Seguir, Actualizar y Publicar. No hay «Abrir» ni «Cerrar». Dice «mientras dura la encuesta», pero nunca dice cuándo empieza ni cuándo termina.
2. **Se tomó una necesidad del framework como si fuera del producto.** La propuesta de creación de UICascaron le pidió a este ejemplo que mostrara «la encuesta tomada con una versión del cuestionario cuando llega otra», porque eso prueba la actualización sin tienda. La idea inicial lo puso como un rasgo del cuestionario («puede cambiar durante la encuesta»), sin una historia que lo explicara.
3. **Un agente en rol de PO lo convirtió en problema.** En la ronda 01, un agente que hacía de PO propuso agregar al problema «el cuestionario puede cambiar mientras dura la encuesta, y cada encuestador tiene que pasar a la versión nueva sin dejar de encuestar». Quedó en §2 del pedido inicial como si fuera palabra del PO, y no lo es.
4. **Cuando el PO contó el período, se agregó como regla, no como historia.** El 9/12 el PO explicó el período activo y pidió que quedara en la idea inicial. Se hicieron tres cosas a medias:
   - la regla entró al pedido inicial como una regla del servidor, pero los pasos del proceso no se reescribieron;
   - no se preguntó qué hace la app cuando el período cierra, que es la diferencia entre las dos variantes de §3.3;
   - la idea inicial reutilizable no se tocó: hoy sigue sin la palabra «período».
5. **Mi-Claudia completó con un supuesto en vez de preguntar.** Agregó el supuesto de que decide la hora de llegada, y no verificó que el pedido del PO sobre la idea inicial se hubiera cumplido. Ese supuesto, además, choca con la meta principal del producto (§3.4).
6. **Nadie revisó que la historia cerrara, y cuando el hueco apareció, se descartó.** Las mesas que firmaron el pedido inicial revisaron que cada frase tuviera su cita, pero no que la historia tuviera principio y fin. La mesa T1-11, que dictaminó antes del pedido inicial, llegó a ver el hueco: una de sus comisiones propuso observar lo tomado después del cierre. La mesa lo descartó con este argumento: «La PoC no tiene “cierre de la edición”: la idea no lo tiene, y un encuestador sin señal no podría enterarse del cierre». Tomó la falta de la idea como una decisión, y el caso del encuestador sin señal como un motivo para no cerrar, cuando era el caso que había que resolver. La primera maqueta lo hizo visible: al dibujar las pantallas aparecieron preguntas que la historia tendría que haber respondido.

**Cómo tejió la idea el PO en esta devolución, y por qué los agentes no lo hicieron así.**
- **El PO parte de la historia de las personas,** no de las piezas del sistema: el administrador da de alta a los encuestadores, abre la encuesta, los encuestadores salen a la calle, el período cierra. Los agentes partieron de documentos: el ejemplo base del laboratorio y lo que el framework necesitaba demostrar. Describieron qué tiene el sistema (piezas, entidades, pasos sueltos), no qué le pasa a quién y cuándo.
- **Cada regla del PO nace de un caso concreto que la justifica:** el censo frente a la empresa de opinión pública (la plantilla con asignación), el encuestador que hizo mal el procedimiento (el rechazo de entregas), el encuestador en una isla (el cierre que decide el administrador). Los agentes no recorrieron casos: verificaron que cada frase tuviera su cita, y cuando apareció un hueco lo taparon con un supuesto.
- **Las excepciones tienen dueño humano.** El PO no busca una regla automática que resuelva todo: deja que el administrador decida lo dudoso (rechazar, aceptar un paquete tardío, extender el período). Los agentes tendieron a cerrar cada caso con una regla del servidor, aceptar o descartar, como el supuesto de la hora de llegada.
- **Las respuestas se vuelven a poner en la historia.** Las rondas de preguntas de la Fase Previa llegaron como listas sueltas, y cada respuesta del PO se guardó como una regla aislada. Su respuesta del 9/12 era un pedazo de historia y se archivó como una regla del servidor.

**Qué se corrige para adelante (propuesta):** que la revisión del pedido inicial en IA.CDD incluya una prueba de historia cerrada. La prueba consiste en contar el ciclo completo del objeto principal (abrir, usar, cerrar, procesar), con sus personas, y ver que cada paso tenga dueño y regla. Además, cada regla lleva el caso que la justifica, y cada excepción, la persona que la decide. Va como la parte E3 del caso «tejer la idea» (fila #744), que conduce CDD.

Las preguntas que un agente tendría que hacerse para tejer una idea así, escritas en general para usarlas en otros contextos, están en el [anexo de preguntas](Anexo-Preguntas-Para-Tejer-Una-Idea.md).

## 5. Las preguntas de la maqueta, una por una

Estado de cada pregunta. El PO las decidió todas, de a una, entre el sábado 19/12 a la noche y el domingo 20/12 a las 11:49. Las que necesitan detalle tienen su sección debajo de la tabla.

| N.º | Pregunta | Estado | Respuesta o propuesta |
|---|---|---|---|
| 1 | Cambio de versión del cuestionario con una encuesta empezada: ¿se muestra o se saca? | Respondida por la historia | No hay cambio de cuestionario en medio de una encuesta (§3.1). Una corrección que llega con una encuesta a medio hacer se aplica a la siguiente. La maqueta no necesita una pantalla de «versión nueva» en medio del recorrido. Sí necesita, por el cierre (§3.3), el aviso «El período terminó: lo que tomes queda para que el administrador decida» y la pantalla «La encuesta cerró: sólo enviar». |
| 2 | Consentimiento: ¿cubre también la participación? ¿Se registra el rechazo o el abandono a mitad? | **Decidida por el PO** (20/12, 00:24): va la propuesta | El consentimiento tiene dos partes: participar, obligatoria para empezar, y los datos personales, opcionales (nombre, teléfono y email; la pregunta 4 reemplazó el DNI del 9/12 por el email). Si la persona no acepta, se registra sólo eso, con encuestador, fecha y hora, sin ningún dato suyo: sirve para la tasa de respuesta. Si abandona, se registra «abandonada en el paso N», sin las respuestas, y no entra en la estadística. |
| 3 | Nombres: «fuera de rango» para un dato inválido y «fuera de regla» sólo para lo que llega con el período cerrado; botón «Por enviar: 3» | **Decidida por el PO** (20/12, de 10:02 a 10:19) | Un nombre por situación, la sincronización que sube y baja con su comprobante, el dato no válido marcado en su control y la configuración en dos capas. Ver abajo. |
| 4 | Qué mide el cuestionario: hábitos de movilidad o viajes con origen y destino | **Decidida por el PO** (20/12, de 10:24 a 10:38) | Hábitos, con el viaje habitual de dónde a dónde. Ver abajo. |
| 5 | Tema oscuro, o sólo claro por ahora | **Decidida por el PO** (20/12, 10:58) | El tema es un ajuste del usuario, por accesibilidad. El administrador elige el tema base con el que arrancan todas, pero no lo puede fijar. El oscuro entra en esta versión. Ver abajo. |
| 6 | Después del desbloqueo, ¿vuelve a donde estaba o al inicio? | **Decidida por el PO** (20/12, 10:58) | Vuelve a donde estaba, con todo lo cargado. El borrador se guarda con cada dato. Ver abajo. |
| 7 | ¿Cómo le llega la clave provisoria al encuestador nuevo? | **Decidida por el PO** (20/12, de 11:06 a 11:13) | No hay clave provisoria. Hay dos formas de entrar la primera vez, y el administrador habilita una o las dos: el código de alta de un solo uso con su QR, o la cuenta del teléfono propio. Si alguien pierde el acceso, el administrador le resetea la cuenta. Ver abajo. |
| 8 | En el resumen, ¿se corrige dato por dato o se vuelve al paso? | **Decidida por el PO** (20/12, de 11:38 a 11:41) | Antes de guardar, el dato que se toca en el resumen lleva a su página y después vuelve al resumen. Una vez guardada, la encuesta no se edita: el encuestador la anula y hace una nueva. Ver abajo. |
| 9 | ¿La versión del cuestionario se ve durante los pasos o sólo al guardar? | **Decidida por el PO** (20/12, 10:58) | Siempre, en un pie chico de cada pantalla, para que salga en las capturas. Ver abajo. |
| 10 | ¿Qué preguntas van en cada uno de los tres pasos? | **Decidida por el PO** (20/12, de 10:24 a 10:38) | La persona, el viaje habitual y cómo viaja, con el contacto opcional al final. Ver abajo. |
| 11 | ¿Cuál es el texto de la pregunta filtro del inicio? | **Decidida por el PO** (20/12, 10:43) | «Buen día. Antes de empezar: ¿ya le hicieron esta encuesta sobre cómo viaja en la ciudad?», antes del consentimiento. Ver abajo. |
| P | Proceso: si la mesa encuentra sólo un parche chico, ¿puede aprobar con el parche aplicado sin volver a mostrarlo? | **Decidida por el PO** (20/12, 11:49) | Sí, si el parche no toca nada de lo que decidió el PO. Queda en el acta de la firma con el antes y el después, y le llega al PO como aviso de regla 9. Si toca algo que decidió el PO, vuelve a él. Ver abajo. |

### Pregunta 3, decidida por el PO

El PO la cerró el domingo 20/12/2026, de 10:02 a 10:19: aceptó la tabla y los dos ajustes («lo demás puede ser»), cambió el momento de enviar por el de sincronizar y pidió que un dato no válido diga cuál es. Al final dijo «sí, va así».

**Un nombre por situación, que diga qué pasó y quién actuó.**
- «Rechazada» queda sólo para lo que decide una persona, el administrador. Lo que clasifica el servidor solo lleva una marca.
- «Fuera de regla» pasa a ser «fuera de período», como en la historia (§3.3).
- Lo dudoso no se descarta solo: queda guardado y lo decide el administrador.

| Situación | En el teléfono | En el panel | ¿Cuenta? |
|---|---|---|---|
| Esperando señal | Botón «Sincronizar · 3 por enviar» | — | — |
| Sincronizó bien | «Datos sincronizados», con el comprobante; cada encuesta queda «Enviada» | Aceptada | Sí |
| Dato no válido al cargarlo | El control del dato se marca y dice cuál y por qué | — (no sale hasta corregirlo o confirmarlo) | — |
| Dato que no cumple una regla y llegó igual | Enviada | Observada, con la pregunta y el valor | Lo decide el administrador |
| Ilegible o de otro usuario | Con error, visible en Diagnóstico | Guardada aparte, «con error», para que el administrador la vea | No |
| Tomada después del cierre | Enviada | Fuera de período, hasta que el administrador la acepte o no | Lo decide el administrador |
| Hora de toma imposible | Enviada | Fecha dudosa, para revisar | Lo revisa el administrador |
| Persona que ya respondió | Enviada | Posible repetida | Una sola vez; cuál, lo decide el administrador |
| El administrador la rechaza | — | Rechazada por el administrador, con el motivo | No |
| Llegó después de procesar | Enviada | Llegó después de procesar | No |
| La persona no aceptó | No aceptó | No aceptó | No (sirve para la tasa de respuesta) |
| La persona dejó a la mitad | Abandonada en el paso N | Abandonada | No |
| La persona ya había respondido (pregunta 11) | Ya había respondido | Ya había respondido | No (sirve para la tasa de respuesta) |
| El encuestador la anuló (pregunta 8) | Anulada, con el motivo | Anulada por el encuestador, con el motivo y la que la reemplaza | No |

En esta versión, el teléfono muestra lo que sabe al sincronizar. Las decisiones del administrador se ven en el panel.

**La sincronización.** El encuestador encuesta sin señal y sabe que tiene que conectarse para mandar su paquete. Para él, el momento importante no es cada encuesta: es sincronizar. Y sincronizar no es sólo subir: también baja lo que cambió para él.
- **Sube** el paquete de encuestas.
- **Baja** el formulario corregido (se usa desde la próxima encuesta, pregunta 1), los cambios del período (extendido o cerrado, §3.3), los cambios de su asignación (§3.2) y las encuestas nuevas que le asignaron.
- **Termina con un comprobante:**

  > **Datos sincronizados · hoy 18:42**
  > 12 encuestas enviadas · ninguna por enviar
  > Formulario actualizado a la versión 3: se usa desde la próxima encuesta
  > La encuesta se extendió hasta el 30/12

- **Si se corta a mitad:** «Sincronización incompleta: se enviaron 8 de 12. Las 4 que faltan se envían cuando vuelva la señal». No se pierde nada, y la próxima vez sigue desde donde quedó.
- **Siempre a la vista:** «Última sincronización: hoy 18:42», en el teléfono y en el panel. En el caso de la isla, el administrador sabe hace cuánto que no sincroniza cada encuestador.
- **Manual siempre,** con «Sincronizar ahora», porque a veces el usuario tiene que insistir.
- **Automática y configurable:** apagada, sólo con wifi, o con wifi y datos.
- **Cada encuesta lleva una clave única.** Con la red inestable, el servidor puede recibir una encuesta y cortarse antes de confirmarla. El teléfono la vuelve a mandar, y el servidor la cuenta una sola vez.
- **Lo que define la investigación (fila #750):** cómo se sincroniza sola con la app cerrada o el teléfono bloqueado, cómo se aguantan los cambios de red, y cómo sube un archivo grande. El PO lo pidió así: «la sincronización es un tema: habría que investigar qué se hace en este tipo de aplicaciones». UICascaron ya tiene la bandeja de salida en SQLite, con clave única y reintentos (`UICascaron/07-Red-Y-Autenticacion.md` §2.6 y §2.7).

**El dato no válido.** Se controla al cargarlo, con la persona enfrente.
- **El control lo dice en su lugar.** El campo se marca y dice qué dato y por qué, por ejemplo «Fecha no válida: el 31/02 no existe».
- **La edad no tiene tope.** Se calcula con la fecha de nacimiento. De la fecha se valida sólo que exista y no sea posterior a hoy. El PO: «te tocó Drácula y tenés que incluirlo; si no, me demanda por discriminación. Mientras tenga un DNI que acredite su identidad, estamos bien».
- **Un dato real que una regla deja afuera.** El encuestador lo confirma, y la encuesta llega «Observada: confirmado por el encuestador»; lo decide el administrador. Mi-Claudia lo propuso con el ejemplo de la edad, y el PO aceptó la idea y corrigió el ejemplo: «se entiende el punto, pero ¿con la edad?».

**La configuración, en dos capas** (propuesta del PO, 10:14).
- **La del administrador** se fija en el panel y baja con cada sincronización. Cada ajuste es:
  - **fijo**, que bloquea al usuario: lo ve con un candado y «lo definió el administrador»;
  - **sugerido**, que es el valor inicial y el usuario puede cambiar.
- **La del usuario** es lo que el administrador no fijó.
- **Sin señal,** el teléfono usa la última configuración que recibió.
- **Ajustes de Trayecto:** la sincronización automática y con qué red, el tema y el tamaño de letra. El tema es de accesibilidad: el administrador elige el tema base, pero no lo puede fijar (pregunta 5).
- **Precedentes que verifica la investigación (#750):**
  - los routers de las empresas de internet, que se configuran en forma remota (el ejemplo del PO);
  - las políticas obligatorias y recomendadas de Chrome;
  - las configuraciones gestionadas de Android e iOS;
  - los ajustes protegidos de ODK Collect.
- **Es una capacidad del framework,** no sólo de Trayecto.

### Preguntas 4 y 10, decididas por el PO

El PO las cerró el domingo 20/12/2026, de 10:24 a 10:38, contando la encuesta en la calle: «el encuestador para a una persona en la calle: poco tiempo, poca paciencia. El encuestado dará datos generales; no te va a rendir cuentas de qué hizo cada día». Al final dijo «es breve, rápido y no hay más».

**Qué mide.** Hábitos de movilidad, no el diario de todos los viajes del día anterior. Ese diario es lo que usan las encuestas de origen y destino que se hacen en la casa, y en la calle no da el tiempo. El origen y el destino entran con el viaje habitual.

**El cuestionario, en el orden en que pasa en la calle:**

0. **Antes de empezar:** la pregunta filtro (pregunta 11) y el consentimiento en dos partes (pregunta 2).
1. **La persona:** el año de nacimiento («nació en 1983, ya está: que el sistema después calcule la edad»). Se valida sólo que el año exista y que la persona tenga la edad mínima para participar.
2. **El viaje habitual:**
   - de dónde a dónde, con calle y número, por ejemplo «de Luis Pasteur 128 a Almafuerte 1033»;
   - para qué: trabajo, estudio u otro. Para quien no trabaja, por ejemplo un jubilado o un estudiante, la pregunta es «¿cuál es el viaje que más hace?»;
   - cuántos días por semana, con un atajo para «todos los días», que son 5. Si es menos, se pone el número, como en «dos días a la semana, porque doy clases».
3. **Cómo viaja:**
   - los medios, el principal primero, por ejemplo «mayormente en bicicleta y a veces en auto»;
   - la frecuencia de cada medio (mucho, poco o casual), sólo si la encuesta la pide. Por defecto no se pide;
   - una foto, sólo si la encuesta la pide, por ejemplo de un transporte no convencional.
4. **Contacto, opcional:** nombre, teléfono y email. Va al final a propósito: si la persona se cansa y se va, lo principal ya está.

**Lo que calcula el sistema después:** la edad, a partir del año de nacimiento; la distancia y la ruta entre las dos direcciones, y la zona en que se mueve la persona. El PO: «tenemos la edad, que es súper importante en lo social; tenemos la ruta y la zona en que se mueve».

**Los datos personales.**
- **Entra el email y sale el DNI.** Cambia la decisión del 9/12, que era teléfono, nombre y DNI, sin email.
- **La dirección exacta también identifica a la persona** y dice dónde vive. Si la persona no acepta dar datos personales, el viaje se anota sólo con calle y altura, por ejemplo «Luis Pasteur al 100». Alcanza para la zona y la distancia.
- **El control de repetidos** usa el teléfono o el email de quien los da (pregunta 3, «Posible repetida»).

**Lo que sale respecto de la idea V1:**
- las preguntas de distancia por día y de tiempo de viaje, porque el sistema las calcula o no hacen falta;
- la frecuencia obligatoria, que pasa a ser opcional por encuesta;
- la edad como número con un rango «de 16 a 110 años». Para la idea V2, la propuesta es que el 16 quede como edad mínima para participar y que salga el 110. El PO: «te tocó Drácula y tenés que incluirlo».

### Pregunta 11, decidida por el PO

El PO la aprobó el domingo 20/12/2026 a las 10:43: «sí, va».

**Para qué sirve.** Es la pregunta filtro que el PO decidió el 9/12: que no se cuente dos veces a la misma persona. Puede pasar que ayer otro encuestador la haya parado en otra esquina. Como la pregunta va primero, el encuestador se entera enseguida y nadie pierde tiempo. Va antes del consentimiento porque todavía no pide ningún dato personal.

**El texto:** «Buen día. Antes de empezar: ¿ya le hicieron esta encuesta sobre cómo viaja en la ciudad?». Usa «usted», como en el «¡señor! o ¡señorita!» del PO.

**Las respuestas:**
- **Sí:** «Gracias, su respuesta ya está contada». La encuesta termina y queda registrada como «ya había respondido», sin ningún dato. Igual que «no aceptó», sirve para la tasa de respuesta.
- **No:** sigue con el consentimiento.
- **No me acuerdo:** sigue igual. Si resulta repetida, el control de repetidos la marca después por el teléfono o el email, y el administrador decide cuál cuenta (pregunta 3).

**El texto lo puede ajustar el administrador** en cada encuesta, por ejemplo para nombrar la ciudad o el período.

La situación «Ya había respondido» figura en la tabla de la pregunta 3.

### Preguntas 5, 6 y 9, decididas por el PO

El PO las contestó el domingo 20/12/2026 a las 10:51, y a las 10:58 aceptó los detalles de Mi-Claudia: «sí, van así».

**Pregunta 5: el tema es del usuario.**
- **El usuario elige claro u oscuro.** El PO: «tal vez el usuario tenga problemas visuales y le vaya mejor el tema oscuro, o a la inversa. Eso al admin no le importa».
- **El administrador elige el tema base,** que es con el que arrancan todas las apps. Después cada usuario lo cambia a su gusto.
- **El administrador no lo puede fijar.** Como es accesibilidad, el usuario siempre lo puede cambiar. Así figura también en la configuración de la pregunta 3.
- **El tema oscuro entra en esta versión.** Hoy UICascaron sólo tiene el claro (`UICascaron/Decisiones/ADR-0003-Estilo-Por-Defecto-Y-Reemplazable.md`; el lugar para el oscuro, `html[data-theme="dark"]`, está reservado). El oscuro se construye en el framework, para todas las apps.

**Pregunta 6: al desbloquear, vuelve a donde estaba.**
- **El caso del PO:** «el tipo estaba […] encuestando […] con su formulario y se puso a hablar de la vida; el móvil se bloqueó y la aplicación se bloqueó. Terminan de hablar de la vida y siguen para cerrar la encuesta, y al desbloquear perdieron el formulario. Este es chiquito, pero podría ser uno más extenso». Eso no puede pasar.
- **El borrador se guarda solo con cada dato que se carga.** Al desbloquear, vuelve al mismo paso y al mismo campo, con todo lo cargado.
- **Si Android cerró la app mientras estaba bloqueada,** por ejemplo porque faltaba memoria, al volver a abrirla retoma el borrador y avisa: «Recuperamos la encuesta en el paso 2».
- **El framework ya lo está construyendo:** la fase 1967 de UICascaron guarda el borrador y lo recupera después del desbloqueo.
- **Si la persona se fue durante la charla,** el encuestador la marca «abandonada en el paso N» (pregunta 2).

**Pregunta 9: la versión, siempre a la vista.**
- **Un pie chico en cada pantalla de la encuesta,** por ejemplo «Formulario v3 · a1b2c3 · App 1.2.0». El PO: «con un identificador de alguna clase se debería ver, principalmente para cuando un usuario haga capturas de pantalla reportando problemas».
- **El detalle completo,** en Diagnóstico.

### Pregunta 7, decidida por el PO

El PO la cerró el domingo 20/12/2026, de 11:06 a 11:13: «me gustó lo del código de un solo uso, me gustó lo del QR», «me gustaría tener las dos opciones y que sean configurables desde el panel del administrador» y, sobre la propuesta de Mi-Claudia, «sí».

**No hay clave provisoria.** Hay dos formas de entrar la primera vez, y el administrador habilita una o las dos desde el panel.

**A. El código de alta de un solo uso, con su QR.**
- **Cómo se entrega:** el administrador genera el código en el panel y lo entrega como le convenga: en mano, por email o por carta certificada a quien está en otro lugar. La persona escanea el QR con la app y entra la primera vez. Para quien no puede escanearlo, el código también va en letras y números. El PO lo compara con WhatsApp, que hace algo parecido al revés: la app, con la sesión ya iniciada, lee el QR que muestra el navegador de la computadora.
- **Sirve una sola vez.** Al entrar, el encuestador elige su propia clave, que el administrador nunca conoce.
- **El vencimiento es configurable,** con un valor por defecto. El PO: «ponés un valor por defecto, y luego el administrador sabrá si la carta va a los elfos de Papá Noel».
- **Si se pierde o vence,** el administrador genera otro y el anterior deja de servir.
- **Es lo más práctico con teléfonos de la empresa,** como en RelevamientoVial, donde el teléfono le puede tocar a cualquiera.

**B. La cuenta del teléfono propio.**
- **Para cuando la encuesta se hace con el teléfono del encuestador.** El PO pone el ejemplo de un organismo que exija que sus encuestadores usen el teléfono personal, como podría ser el INDEC.
- **Cómo entra:** el administrador carga el email del encuestador en la plantilla. El encuestador toca «Entrar con la cuenta del teléfono» y elige esa cuenta en el manejador de cuentas del sistema. Si el email coincide, entra sin ninguna clave.
- **Cuándo no sirve:** si su email no es una cuenta que el teléfono maneje, o si el teléfono es compartido. En esos casos va la A.

**Cada organización elige.** No todas trabajan igual, y por eso el administrador elige qué formas habilita.

**Si alguien pierde el acceso o se olvida la clave.**
- El sistema no manda correos ni SMS. El encuestador se comunica personalmente con el administrador, y el administrador le resetea la cuenta desde el panel. El PO: «propongo que el admin pueda resetear la cuenta: que el usuario se comunique personalmente con el admin y este le resetee la cuenta».
- **Detalles de Mi-Claudia, presentados al PO a las 11:1x:**
  - resetear genera un código de alta nuevo, como en la A, y deja sin efecto la clave y las sesiones anteriores;
  - si el teléfono tenía encuestas sin enviar, salen cuando el encuestador vuelve a entrar en ese mismo teléfono, así que nada de lo relevado se pierde por un reseteo;
  - con la B no hay clave que resetear: si cambia de teléfono, entra con su cuenta en el nuevo, y el administrador puede revocar el anterior.

**En el panel,** para cada encuestador se ve con qué forma entró, cuándo y desde qué equipo, y se puede revocar.

**Lo que implica para el framework:**
- La B figura en UICascaron como idea, sin construir: es la pieza C del `UICascaron/Decisiones/ADR-0002-Autenticacion-Por-Piezas.md` (Credential Manager en Android y AuthenticationServices en iOS). En iOS todavía no se puede probar.
- Hoy las piezas de ingreso se eligen al compilar la app. Para que el administrador las habilite desde el panel, la app tiene que traer las dos y la configuración en dos capas decide cuál se ofrece.
- Se suma a la investigación de sincronización y configuración (fila #750).

### Pregunta 8, decidida por el PO

El PO la decidió el domingo 20/12/2026, de 11:38 a 11:41.

**Antes de guardar, todo se puede corregir.**
- **Por qué:** el encuestado, al escuchar el resumen, puede sugerir una corrección. El PO: «¿no le vas a hacer cargar todo de vuelta?».
- **Cómo:** el dato que se toca en el resumen lleva a la página donde se cargó, con el foco en ese dato. Al terminar, vuelve al resumen, sin recorrer de nuevo los pasos.
- **Por qué no se corrige en el mismo resumen:** el PO lo explicó así: «si es algo georreferenciado, con mapas, volverlo a programar en el resumen es complejo». Cada dato se corrige con el mismo control con que se cargó, que avisa si el dato no es válido (pregunta 3).

**Una vez guardada, no se edita: se anula y se hace una nueva.**
- **El modelo:** el PO lo compara con un acta de infracción: «como se hace con las multas: una vez llenado el formulario, si está mal, se anula. Pasaba lo mismo con los factureros de papel».
- **La anulada no se borra.** Queda registrada con su motivo, como el talón anulado del facturero, y no cuenta. En el panel aparece «Anulada por el encuestador», con el motivo y un enlace a la que la reemplaza (tabla de la pregunta 3). Este detalle lo propuso Mi-Claudia y el PO no lo objetó.
- **Anular no obliga a hacer una nueva.** El PO dio el caso a las 11:42: «podría ser porque el usuario, al final, le dice que ya fue encuestado por otro encuestador, después de crear la encuesta». La persona pudo haber contestado «no» o «no me acuerdo» a la pregunta filtro (pregunta 11). El encuestador anula con el motivo «ya había respondido», y no hace una nueva. En el panel, esa anulación cuenta como «Ya había respondido» para la tasa de respuesta.
- **Si la anula porque algo estaba mal cargado,** la app puede abrir la nueva con los datos de la anulada ya cargados, para no empezar de cero.
- **El sistema no controla si la persona sigue presente: no tiene cómo saberlo.** Mi-Claudia había propuesto permitir la nueva sólo con la persona presente, y el PO lo corrigió: «¡eso de la persona presente no lo sabés! Por eso, cuando se reclutan los encuestadores, tomás personal calificado y con responsabilidades: no tenés un sensor de presencia». La responsabilidad es del encuestador. El sistema deja la traza (quién anuló, cuándo, con qué motivo y qué la reemplazó) para que el administrador la pueda revisar.

### Pregunta P, decidida por el PO

El PO la aprobó el domingo 20/12/2026 a las 11:49: «sí, va».

**De qué se trata.** El PO delegó la firma de la maqueta en la mesa de experiencia de usuario de campo. Si la mesa encuentra sólo un detalle chico, como un texto cortado o un color con poco contraste, se pregunta si puede corregirlo y aprobar sin otra vuelta.

**La regla:**
- **La mesa puede corregir y aprobar** si el parche no toca nada de lo que decidió el PO: la historia, las reglas, los nombres de la pregunta 3, los textos de la 11 y lo demás de esta devolución.
- **El parche queda en el acta de la firma,** con el antes y el después, y le llega al PO como aviso de regla 9. Si no le gusta, lo revierte.
- **Si toca algo que decidió el PO, vuelve a él,** aunque sea chico.

**Por qué.** Otra vuelta completa por un botón con poco contraste demora un día sin cambiar nada de lo decidido. Pero un «parche chico» que cambie un texto decidido por el PO no puede pasar sin él.

## 6. Fuentes

Las palabras del PO van acá textuales, sin corregir, para poder cotejarlas con el registro de la consola. En el cuerpo del documento, las mismas citas van con la ortografía corregida.

**Palabra del PO**
- Domingo 20/12/2026, 11:49, en la consola de Mi-Claudia (mensaje `332a9d34`), sobre la propuesta de la pregunta P: «sí, va, seguí con las de RelevamientoVial».
- Domingo 20/12/2026, 11:42, en la consola de Mi-Claudia (mensaje `9825b5ca`): «no se puede porque podría anular - podría ser porque el usaurio al final le dice que ya fue encuestado por otro encuestador despues de crar la encuesta, ese es el caso que se meocurre ahora».
- Domingo 20/12/2026, 11:41, en la consola de Mi-Claudia (mensaje `1dc0351e`): «desde el resumen, o se vuelve para atras a la pagina donde esta ese dato - si esalgo georefernecial con mapas , volverlo a programar en el resumen es complejo. - eso de la persona presente no lo sabes!, por eso cuando se reclutan a los encuestadores tomas personal calificado y con responsabilidades, no tenes un sensor de presencia».
- Domingo 20/12/2026, 11:38, en la consola de Mi-Claudia (mensaje `506e28d4`): «lo de una vez guadarada no se edita esta muy bien - puede ser un acta de infracción, lo que podría hacer el encuestador es anularla y crear una nueva - como se hacen con las multas, una vez llenado el formulario, si esta mal se anula - pasaba lo mismo con los factureros a papel - lo de poder editar mientras no se confirmo el formulario del encuestado seria lo ideal , en especial luego haces un resumen de los datos y el encuestado sugiere una corrección, no le vas a hacer cargar todo de vuelta?».
- Domingo 20/12/2026, 11:13, en la consola de Mi-Claudia (mensaje `c891035a`): «si, pone un tiempo de vencimiento configurable - pones default, y luego el administrador sabrá si la carta va a los elfos de papa noel. no se. la opción b, seria para el caso de que la encuesta se haga con el telefono del encuestador hay que considerar la experiencia de usuario en que necesite que le reseteen la clave o quiera recuperar la clave - como no tenemos posibilidad de enviar correo, o mandar sms, propongo que el admin pueda resetear la cuenta , que el usuario se comunique personalmente con el admin y este le resetea la cuenta creo que la aplicación de trazas viales , como es el telefono de la empresa puede que el mecanismo del qr sea lo mas practico,  ahora la encuesta, podría ser, no quiere decir que sea para todas las organizaciones - por ejemplo el indec, tal vez ellos, exijan que sus encuestadores usen los moviles personales, el email seria lo mas practico».
- Domingo 20/12/2026, 11:06, en la consola de Mi-Claudia (mensaje `3a48928b`): «me gusto lo del codigo de solo uso, me gusto lo del qr, -ahi el adminitrador manda el email con el qr, o manda una carta certificada con el qr a la persona en otro lugar, esta abra y con el qr entra la primera vez - me gusto lo del qr porque whatasapp hace algo parecido, es al reves, porque apuntas con la app ya logueada, y el navegador te muestra el qr y cuando la app lo lee te autoriza a loguearse en el navegador del escritorio - tu propuesta me gusto - y  te digo - y que pasa si el administadores registran a los encuestadores , tiene su correo, cada administrador tiene su telefono, y ese telefono se puede loguearse con la cuenta de su correo, usando el manejador de cuentas del sistema nativo del telefono - me gustaria tener las dos opciones y que sean configurables desde el panel del administrador».
- Domingo 20/12/2026, 10:58, en la consola de Mi-Claudia (mensaje `8f894d9e`), sobre los detalles de las preguntas 5, 6 y 9: «sí, van así, seguí con la 7».
- Domingo 20/12/2026, 10:51, en la consola de Mi-Claudia (mensaje `f38e969a`): «sobre  5. el tema oscuro, configurable, podría ser una configuración para el usuario - tal vez el usuario tenga problemas visuales y le vaya mejor el tema oscuro, o a la inversa. Eso al admin no le importa,  Pero estaria bien que el admin configure un tema base para que todas las aplicaciones inicien con esa configuración, luego el usuario personaliza para su configuracion personal - sobre la 6. que buena pregunta esa. imaginate que el tipo estaba relevando o encuetando en este caso - con su formulario, y se puso hablar de la vida, el movil se bloqueo, la aplicación se bloqueo, terminan de hablar de la vida y siguen para cerrar la encuesta, - al desbloquear perdieron el formulario - este es chiquito pero podría ser uno mas extenso. l - sobre la 7. a version del formulario, con un identificador de alguna clase se deberia ver , principalmente para cuando unn usuario haga capturas de apntallas reportando problemas». La que llamó «7» es la pregunta 9.
- Domingo 20/12/2026, 10:43, en la consola de Mi-Claudia (mensaje `948417f9`), sobre la propuesta de la pregunta 11: «sí, va, seguí con la 5».
- Domingo 20/12/2026, 10:38, en la consola de Mi-Claudia (mensaje `d866441f`): «sí, van las tres, seguí con la 11».
- Domingo 20/12/2026, 10:31, en la consola de Mi-Claudia (mensaje `e25d42db`): «me gusto, el encuestador para una persona en la calle!, poco tiempo , poca paciencia - el encuestado dara datos generales, no te va rendir cuentas que hizo cada dia, te dice, viajo al trabajo de luis pasteur 128 a almafuerte 1033 todos los dias . es obvio que lo hace 5 dia a la semana - a no ser que diga. Voy a ese lugar de trabajo dos dias a las semanas porque doy clases de Programación. […] nacio en 1983 - ya esta, que el sistema despues calcule la edad. nombre, telefono y email - y luego, señor! o señorita! - en que va al trabajo? te dice, mayor mente en bicicleta y a veces en auto. y termina la encuesta. […] tenemos la edad , es super importante de lo social. tenemos la ruta y la zona en que se mueve. la encuesta no quiere la frecuencia de uso del transporte, la puede requerir, si es así, tendria que tener por cada medio una valoración de frecuencia, si es poco, mucho, casual. es breve , rapido y no hay mas - puede pedir algo mas, podría pedir una foto, no se de que pero puede pedir, - podria ser del transporte para el caso si fuera un transporte no convesional».
- Domingo 20/12/2026, 10:24, en la consola de Mi-Claudia (mensaje `d1ca483f`): «la edad sale de la fecha de nacimiento - es de muy mal gusto para una mujer preguntarle la edad».
- Domingo 20/12/2026, 10:19, en la consola de Mi-Claudia (mensaje `7eb392a8`): «sí, va así, armá el caso de la investigación».
- Domingo 20/12/2026, 10:18, en la consola de Mi-Claudia (mensaje `1983c8ac`): «y que es mejor una cola o una tabla local que luego vuelca los datos o envia los datos, tipo bandeja ? - como eso se hace con sqlite».
- Domingo 20/12/2026, 10:14, en la consola de Mi-Claudia (mensaje `fba3d722`): «se entiende el punto, pero con la edad? se calcula con la fecha - te toco dracula, y tenes que incluirlo, sino me demanda por discriminación , mientras tenga un dni que acredite su identidad, estamos bien - el tema es que no meta una fecha negativa, o no valida - che bueno, - sicronización es un tema - habria que investigar que se hace en este tipo de aplicaciones […] pero deberia poder autosincronizarse, al menos e deberia poder configurar en la app, para el caso de que la red este disponible , y tenga conflictos - es mas te voy a proponer algo? - me gustaria tener una configuración que se pueda sincronizar desde el panel de control por el admin - y  otra configuración propia del usuario - y esa configuración del admin, deberia darte la posibildiad de bloquear esa configuración del usuario. […] porque por ejemplo los routers hogareños de las empresas de internet la configuración se hace remota».
- Domingo 20/12/2026, 10:02, en la consola de Mi-Claudia (mensaje `62c6c8d6`): «vos sabes ese `llego bien`, porque no algo mas significativo, me imagino que el encuestador esta cargando encuesta sin conexión y sabe que tiene que conectar el equipo a internet para poder enviar su paquete de información, el mensaje deberia ser algo como datos sincronizados! - no solamente es subir datos sino bajar formlarios o actualizaciones me imagino […] datos fuera de regla, con el `Dato No Valido. Fuera de rango` esta bien, que dato? - a no ser que eso lo marques en el control o caja de texto que se carga el dato. lo demas puede ser».
- Domingo 20/12/2026, 00:15, en la consola de Mi-Claudia (mensaje `b9628a2e`): «la hora en que se tomo es la cuenta - el telefono fiscaliza - eso lo logico! - claro si pasaron dos años , que sentido tiene? - la cuenta se procesa y una procesa ya no se vuelve atras a no ser que se reprocese - y eso deberia ejecutarlo el administrador, que te parece?».
- Sábado 19/12/2026, 23:36, en la consola de Mi-Claudia (mensaje `d50b969a`): «imaginate que el encuetador esta en un isla moviendose en una situación dificil, - va tomando las encuestas - el periodo cerro, hasta que no sincronice diria que siga tomando - que sucede? - llega a sincronizar y al administrador le parece que esta fuera periodo esa entrega, el administrador decide si acepta ese paquete de entregas - puede tener una causa justificada, - puede ser porque sea un senso poblacional, tenes un periodo de cierre, - pero en la practica se puede extender las entregas».
- Sábado 19/12/2026, 23:28, en la consola de Mi-Claudia (mensaje `6aad949a`): «me gusta tu propuesta, me confundis porq ue dos reoles, tenemos el administrador raiz y luego los encuestadores, obviamente los encuestadores no va acceder a las funciones del administrador».
- Sábado 19/12/2026, 23:21, en la consola de Mi-Claudia (mensaje `57f87821`): «sí, va tu propuesta, sabes lo que el administrador pueda ver las entregas por usuario y las pueda rechazar - que pasa un encuetador resultó que hizo mal el procedimiento , todo desde el adminsitador? seguí con la H-2».
- Sábado 19/12/2026, 22:19, en la consola de Mi-Claudia (mensaje `a1495f9e`): «hay panel de control, se da de alta por un admin usuarios que son encuestadores, se da de alta una encuesta , tiene un periodo de vigencia, y dudrante ese periodo de vigencia los encuestadores trabajan con el formulario que se descargan - pero ahi la historia, en el panel de control se tiene que dar de alta a los usuarios y el formulario. y surjen preguntas - esos usuarios se dan de alta por cada formulario?- yo diria que sí, porque por ejemplo el senso nacional, los encuestadores son vigentes durante el periodo de la encuesta. ahora me decis que no, porque puede ser una empresa de opinion publica - bueno te tomo ese concepto .- y se dan de alta los usuarios, y cuando se da alta el formulario se asignan los usuarios que se encuentren cargados en la plantilla».
- Sábado 19/12/2026, 22:02, en la consola de Mi-Claudia (mensaje `60fc9650`): «abris la encuesta - los encuestadores salen a encuestar y luego en algun momento se cierra el periodo de la encuesta - los formularios que se bajan con la app, son durante el periodo de la encuesta , desde que inicia hasta que cierra, - que pasa?, el encuestador toma las encuestas mientras el formulario este activo, y sin conexión, toma hasta que el formulario diga se termino el periodo, es una posibilidad - la otra es que el encuestador tome y tome indefenidamente y cuando sincronice mande todo - o con internet siga mandando aunque cerro manualmente el periodo de la encuesta - es decir con cierre manual - ahora cuando se procese la encuesta, los datos validos son durante el periodo activo del proceso del encuestado - los datos quedan como fuera del periodo y no se incluyen pueden ser parte del informe».
- Miércoles 9/12/2026, 15:15, ronda 07 (mensaje `99850d92`): «la idea es cuando se inicia la encuesta en un periodo , ese periodo es el activo durante el ciclo de encuesta que se defina , si un encuetador se va al amazonas, y vuelve dieza años despues, los datos encuestados serán rechazados porque el periodo encuestado se cerro , mientras este en el peroido valido al que corresponde el fomulario va a ser aceptada la sincronización - de ultima se aceptan los datos para tener auditoria luego, pero no forman parte de los calculos estadisticos- esto deberia estar en el documento de idea inicial para que sea reutilizado por otros».

**Documentos**
- Pedido inicial de Trayecto, versión 1.4: `EncuestaMovilidadUrbana/CDD/Intake.md` (§2, §4 «Período activo», §5, §9 CE-3 y CE-7, §10).
- Idea inicial V1: la del repositorio de ideas iniciales, `REF-0006` de `EncuestaMovilidadUrbana.Private`, carpeta `Ideas/EncuestaMovilidadUrbana-PoC-V1/` (§3 Procesos; un solo commit, del 4/12; ninguna mención de «período»).
- Ronda 01, agente en rol de PO: `PROMPTs/00-Fase-Previa/01-Relevamiento/INPUTs/01-respuestas.md` (P1).
- Ronda 07, testimonio del PO: `PROMPTs/00-Fase-Previa/01-Relevamiento/OUTPUTs/07-respuestas.md`.
- Preguntas de la mesa UX: fila #735 de la base de gestión.
- Investigación de sincronización y configuración: fila #750 y su caso en la gestión de INFRA (`Planes/sincronizacion-y-configuracion/`).
