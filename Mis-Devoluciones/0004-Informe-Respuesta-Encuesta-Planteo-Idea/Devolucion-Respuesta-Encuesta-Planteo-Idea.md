# Devolución: la historia de la encuesta y las preguntas de la maqueta de Trayecto

> Borrador de Mi-Claudia con el PO, sábado 19/12/2026, a partir de las 22:05. Está para UICascaron.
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
| **Cierre** | El fin del período. Puede ser por fecha, fijada al abrir la encuesta, o manual, cuando el administrador lo decide (§3.3). |
| **Fuera de período** | La marca de una respuesta que no entra en la estadística porque no cumple la regla del período. Se guarda para auditoría y puede figurar en el informe, pero no entra en ningún cálculo ni en lo publicado. |
| **Procesar** | Calcular los resultados con las respuestas válidas y publicarlos por cortes. |
| **Mesa UX** | La mesa de experiencia de usuario de relevamiento de campo. El PO le delegó la firma de la primera maqueta, con un experto en encuestas de movilidad sumado. |

## 3. La historia de la encuesta

### 3.1 De punta a punta

Lo que sigue es la historia que contó el PO, ordenada en pasos. Las palabras del PO están en §6.

1. **Armar la plantilla.** En el panel de control, el administrador da de alta a los encuestadores.
2. **Abrir.** En el panel se da de alta la encuesta: su formulario, su período de vigencia y los encuestadores de la plantilla que trabajan en ella (§3.2).
3. **Bajar.** El encuestador ingresa una vez, con señal. La app baja el formulario de la encuesta a la que está asignado. Ese formulario vale para el período, desde que abre hasta que cierra.
4. **Encuestar.** El encuestador toma encuestas en la calle, con o sin señal, durante meses si hace falta.
5. **Enviar.** Cuando hay señal, la app manda lo pendiente. El encuestador ve siempre «Por enviar: N» y puede forzar el envío.
6. **Cerrar.** En algún momento se cierra el período. Qué pasa en el teléfono cuando cierra depende de la variante (§3.3).
7. **Procesar.** El administrador procesa la encuesta. Son válidas las respuestas que cumplen la regla del período (§3.4). Las demás quedan marcadas «fuera de período»: no entran en los cálculos, pero pueden figurar en el informe.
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

**Qué tomó el pedido inicial.** Tomó la B sin decirlo. El pedido dice que lo que llega con el período cerrado se guarda para auditoría y no entra en los cálculos, pero no dice qué hace la app al cerrar. Tampoco dice si el cierre es por fecha o manual: sólo que el período es «el ciclo que se define al lanzarla».

**Propuesta de Mi-Claudia: la variante A, con el cierre manual como excepción.**
- El formulario baja con su fecha de cierre, y la app deja de ofrecer «Encuestar» cuando la fecha pasa, aunque no tenga señal.
- Si el administrador necesita cerrar antes, puede hacerlo. El teléfono se entera en la próxima sincronización, y lo que se haya tomado entre el cierre manual y esa sincronización queda «fuera de período».
- Lo pendiente se sigue enviando siempre, y el servidor aplica la regla de §3.4.

Motivo: cierra la historia en las dos puntas, en el teléfono y en el servidor, y le ahorra trabajo inútil al encuestador. También evita juntar datos personales que no se van a usar. Para un ejercicio académico, el riesgo del reloj del teléfono es aceptable.

> **Elección del PO:** pendiente.

### 3.4 Qué decide si una encuesta cuenta

Hay dos relojes posibles:

- **La hora en que se tomó.** La anota el teléfono al guardar la encuesta.
- **La hora en que llegó.** La anota el servidor al recibirla.

Hoy el pedido inicial dice que decide la hora de llegada. Es un supuesto de Mi-Claudia del 9/12, porque el reloj del teléfono no prueba cuándo se tomó la encuesta. Ese supuesto tiene un costo: una encuesta tomada dentro del período pero enviada después del cierre, por ejemplo por un encuestador que estuvo semanas sin señal, queda fuera de la estadística. Eso choca con la meta principal del producto, que es que toda encuesta tomada sin señal, aunque pasen meses, llegue al servidor sin perderse.

**Propuesta de Mi-Claudia: decide la hora en que se tomó.**
- Cuenta lo que se tomó dentro del período, llegue cuando llegue, hasta que el administrador procesa la encuesta.
- Lo que llega después de procesar queda «fuera de período», para auditoría y para el informe.
- El servidor descarta como hora de toma cualquier hora posterior a la de llegada, y la marca para revisar.
- Se retira el supuesto [MC] de la hora de llegada.

Con la variante A, la app ya impide tomar encuestas después de la fecha de cierre, así que la hora de toma queda dentro del período salvo que alguien cambie el reloj.

> **Elección del PO:** pendiente.

### 3.5 Qué cambia en el pedido inicial y en la idea inicial

Cuando el PO elija, se corrigen dos documentos.

**El pedido inicial de Trayecto** pasa a una versión nueva, que vuelve al PO para un «sí» explícito, porque cambia una regla del problema:
- §2: se saca «el cuestionario puede cambiar en curso, y el encuestador tiene que pasar a la versión nueva sin dejar de encuestar». Se reemplaza por la historia de §3.1.
- §3 y §4: se suman la plantilla de encuestadores y su asignación a cada encuesta (§3.2).
- §4: la regla del período pasa a decir cómo cierra, qué hace la app al cerrar (§3.3) y qué reloj decide (§3.4).
- §10: sale el riesgo «[MC] la hora de llegada decide el período», si el PO elige la hora de toma.

**La idea inicial reutilizable** (la del laboratorio de ideas iniciales) suma la plantilla y la asignación, los pasos «Abrir» y «Cerrar» y la regla del período. El PO pidió el 9/12 que la regla del período quedara ahí «para que sea reutilizado por otros», y no se hizo (§4).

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
6. **Nadie revisó que la historia cerrara.** Las mesas que firmaron el pedido inicial revisaron que cada frase tuviera su cita, pero no que la historia tuviera principio y fin. La primera maqueta lo hizo visible: al dibujar las pantallas aparecieron preguntas que la historia tendría que haber respondido.

**Qué se corrige para adelante (propuesta):** que la revisión del pedido inicial en IA.CDD incluya una prueba de historia cerrada. La prueba consiste en contar el ciclo completo del objeto principal (abrir, usar, cerrar, procesar) y ver que cada paso tenga dueño y regla. La fila para proponerlo a CDD se abre cuando el PO apruebe este documento.

## 5. Las preguntas de la maqueta, una por una

Estado de cada pregunta. Las que dicen «pendiente» se tratan con el PO de a una.

| N.º | Pregunta | Estado | Respuesta o propuesta |
|---|---|---|---|
| 1 | Cambio de versión del cuestionario con una encuesta empezada: ¿se muestra o se saca? | Respondida por la historia | No hay cambio de cuestionario en medio de una encuesta (§3.1). Una corrección que llega con una encuesta a medio hacer se aplica a la siguiente. La maqueta no necesita una pantalla de «versión nueva» en medio del recorrido. Si se elige la variante A, sí necesita la pantalla «La encuesta cerró: sólo enviar». |
| 2 | Consentimiento: ¿cubre también la participación? ¿Se registra el rechazo o el abandono a mitad? | Pendiente | |
| 3 | Nombres: «fuera de rango» para un dato inválido y «fuera de regla» sólo para lo que llega con el período cerrado; botón «Por enviar: 3» | Pendiente | |
| 4 | Qué mide el cuestionario: hábitos de movilidad o viajes con origen y destino | Pendiente | |
| 5 | Tema oscuro, o sólo claro por ahora | Pendiente | |
| 6 | Después del desbloqueo, ¿vuelve a donde estaba o al inicio? | Pendiente | |
| 7 | ¿Cómo le llega la clave provisoria al encuestador nuevo? | Pendiente | |
| 8 | En el resumen, ¿se corrige dato por dato o se vuelve al paso? | Pendiente | |
| 9 | ¿La versión del cuestionario se ve durante los pasos o sólo al guardar? | Pendiente | |
| 10 | ¿Qué preguntas van en cada uno de los tres pasos? | Pendiente | |
| 11 | ¿Cuál es el texto de la pregunta filtro del inicio? | Pendiente | |
| P | Proceso: si la mesa encuentra sólo un parche chico, ¿puede aprobar con el parche aplicado sin volver a mostrarlo? | Pendiente | |

## 6. Fuentes

**Palabra del PO**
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
