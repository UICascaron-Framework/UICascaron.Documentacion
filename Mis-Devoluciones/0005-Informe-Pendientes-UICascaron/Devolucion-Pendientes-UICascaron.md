# Devolución 0005: los pendientes de UICascaron

**Para:** UICascaron, la sesión que construye el framework de apps móviles y sus dos ejemplos, Trayecto (EncuestaMovilidadUrbana) y RelevamientoVial.
**Origen:** el PO, lun 21/12/2026 a las 10:09 (consola de Mi-Claudia, uuid 8aab8cfd): «hagamos una cosa - le voy a dedicar un tiempo a esto, porque no me transcribís estos pendientes de UICascaron en […] Devolucion-Pendientes-UICascaron.md a ver qué podemos resolver, quiero además, des la explicación y la propuesta de cada uno».

> **Cómo se armó.** Mi-Claudia juntó los pendientes con la base de tareas, el mensaje de UICascaron de las 09:2x y la propuesta de la mesa de sincronización (`Expedientes/0003-Sincronizacion-Resiliente/Propuesta.md` de este repositorio, PR #37).
> Cada punto trae qué es, la propuesta de quien lo pide y, marcada **[MC]**, la opinión de Mi-Claudia. Donde no hay marca, Mi-Claudia comparte la propuesta.
> Cada pregunta tiene un renglón **«Respuesta del PO»**, que se completa cuando lo tratemos.

## Índice

1. [Palabras](#1-palabras)
2. [En corto](#2-en-corto)
3. [Lo urgente: la firma de la maqueta 4 está trabada](#3-lo-urgente-la-firma-de-la-maqueta-4-está-trabada)
4. [El criterio de diseño de las PoC](#4-el-criterio-de-diseño-de-las-poc)
5. [Las 14 preguntas de la sincronización](#5-las-14-preguntas-de-la-sincronización)
6. [Las 12 decisiones técnicas que rigen solas](#6-las-12-decisiones-técnicas-que-rigen-solas)
7. [Lo que sigue en curso, sin pedirte nada](#7-lo-que-sigue-en-curso-sin-pedirte-nada)
8. [Dos pedidos que esperan tu momento](#8-dos-pedidos-que-esperan-tu-momento)
9. [Lo que tiene que hacer Mi-Claudia](#9-lo-que-tiene-que-hacer-mi-claudia)
10. [Seguimiento](#10-seguimiento)

## 1. Palabras

- **Bandeja:** el lugar del teléfono donde quedan los registros tomados hasta que se envían al servidor. Si no hay señal, esperan ahí.
- **Comprobante:** lo que la app le muestra a la persona cuando el servidor confirma que recibió.
- **Completo:** el estado que da el servidor cuando llegaron el registro **y todos sus adjuntos** (fotos, audio). Antes de eso, el registro está **incompleto**.
- **Adjunto:** una foto, un audio o, más adelante, un video que va con un registro.
- **Modo `Dispositivo`:** la app trabaja sin cuenta de usuario; el que se identifica es el teléfono. Viene por defecto.
- **Trabajo de fondo:** una tarea que Android corre aunque la app esté cerrada, cuando hay red.
- **Versión retirada:** una versión de la encuesta que el administrador dio de baja.
- **K3:** una pregunta para el PO, sin respuesta por defecto: si no contesta, eso no se implementa.
- **K2:** una decisión técnica de la mesa, que se avisa con plazo y **rige sola** si nadie la objeta (regla 9).

## 2. En corto

| Qué | Cuántos | Cuándo |
|---|---|---|
| **Urgente: la firma de la maqueta 4 de Trayecto no se puede subir** | 1 | Se destraba hoy a las 13:00, o antes con tu sí |
| **Preguntas de la sincronización** (#776) | 14 | Sin fecha: lo que no contestes no se implementa |
| **Decisiones técnicas de la sincronización** (#777) | 12 | Rigen solas el mié 23/12 a las 10:00 |
| **Siguen en curso, sin pedirte nada** | 6 | Esta semana |
| **Pedidos que esperan tu momento** | 2 | Sin fecha |
| **De Mi-Claudia** | 2 | Hoy y el 28/12 |

## 3. Lo urgente: la firma de la maqueta 4 está trabada

**Qué es.** La mesa que revisa la maqueta 4 de Trayecto la está firmando desde las 09:31 (fase 2057), pero **no puede subir la firma a GitHub**. El control de términos privados de CDD, el que revisa cada subida para que no se filtre nada privado, da una falsa alarma: un término de 3 letras de la lista aparece por azar en los bytes comprimidos de las capturas PNG, más o menos en 1 de cada 7.

**Lo que propone CDD** (aviso de regla 9, pendiente #24): en las imágenes y los PDF buscar sólo los términos de 5 letras o más; en el texto, las rutas y los mensajes, seguir buscando todos. Sale como IA.CDD 0.16.11. **Rige solo hoy a las 13:00**; con tu sí, se aplica antes.
- **Lo que se pierde:** un término de 3 o 4 letras escrito como texto dentro de una imagen o un PDF.
- **Se deshace** con otra versión.

**[MC] Propuesta:** aprobarlo ahora, para que UICascaron suba la firma sin esperar, y pedirle a CDD una mejora para que no se pierda nada:
- El texto dibujado en una imagen son píxeles, no letras: ese control nunca lo vio.
- En los bytes comprimidos, una coincidencia de 3 letras es siempre ruido.
- El texto legible está en lugares conocidos: los metadatos de la imagen y la capa de texto del PDF. Que se extraigan y se busquen ahí **todos** los términos, y en los bytes crudos sólo los largos.

**Respuesta del PO** (lun 21/12 10:13, adjunto 2482fa65): «el cambio de CDD lo apruebo». Asentado en `infra.pendiente` #24 (respondido, aprueba) y enviado a CDD a las 10:1x, para que lo aplique sin esperar a las 13:00, junto con la mejora que propone Mi-Claudia.

## 4. El criterio de diseño de las PoC

**El PO, lun 21/12 a las 10:13** (uuid f3a2a495): «quiero que se forme un criterio de diseño de las PoC - estas PoC que estamos haciendo parten de ideas planteadas, se invoca a CDD, pero el objetivo generar dos ejemplos claros cómo se aplica el framework, si el framework resuelve problemas concretos - los ejemplos ser una base para que el desarrollador construya otras aplicaciones y pueda incluir o descartar características tal que para él estén fuera del alcance perseguido».

**El criterio, ordenado por Mi-Claudia:**
1. **Para qué son las PoC.** Trayecto y RelevamientoVial son **dos ejemplos de referencia** de cómo se aplica el framework. Nacen de ideas concretas y se llevan con CDD, pero su fin es mostrar que el framework resuelve problemas reales.
2. **Para quién.** Para el desarrollador que arma otra app: toma un ejemplo como base y **incluye o descarta** cada característica según su alcance.
3. **Cómo se construye cada característica.** Como una pieza que se puede encender o apagar, con su configuración, y no metida a la fuerza en el código del ejemplo. Lo que es de una app y no del framework se configura en la app, en general desde el administrador.
4. **Cómo se documenta.** Cada característica dice qué problema resuelve, cómo se activa, qué cuesta (batería, datos, espacio, seguridad) y qué pasa si se descarta.
5. **Cómo se elige qué va en cada ejemplo.** Cada ejemplo muestra las características que su caso necesita. Entre los dos, cubren las del framework sin repetir de más.

**Respuesta del PO:** delegada (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»): queda el criterio como está ordenado.

## 5. Las 14 preguntas de la sincronización

**De dónde salen.** Del caso que pediste el 20/12 sobre las apps de relevamiento y los cambios de red (#750). La mesa (cinco jurados y un refutador) terminó el tramo 1 hoy a las 09:19. Encontró tres problemas en lo que hay:
- el servidor da por recibida una respuesta **antes de que lleguen sus fotos**, y no tiene un estado «incompleto»;
- la app **no corta las conexiones viejas al cambiar de red**, y por eso se cuelga en tu caso del DNS lento;
- **no hay envío con la app cerrada.**

Ninguna pregunta tiene respuesta por defecto. **No frenan la prueba medida de mañana a las 09:00** (fase 2032).

1. **Envío con la app cerrada, con cuenta.**
   - **Qué es:** con una persona logueada, para enviar con la app cerrada el teléfono tendría que tener una credencial propia que suba sin la persona. Si alguien roba el teléfono, podría subir con esa cuenta.
   - **Propuesta de la mesa:** en la primera versión, con la app cerrada, sólo un aviso: «hay N pendientes: abrí la app». La credencial propia del teléfono queda diseñada para la segunda.
   - **[MC]** De acuerdo. En el modo `Dispositivo` sí envía cerrada, y eso cubre a RelevamientoVial si va con el teléfono de la empresa.

   **Lo que dijo el PO** (lun 21/12 10:13, uuid f3a2a495): «cuando decís, la app se cierre, sigue mandando los datos? - es interesante la pregunta, porque parte del flujo de usuario y la experiencia de usuario - nace de que el agente o encuestador viaja en el auto, guarda su móvil, para en una estación de servicio a desayunar, y su celular en el bolso justo engancha una red móvil o wifi - porque no lo hacemos configurable, porque tiene su contra, que es el consumo de la batería, - y lo haría configurable desde el administrador porque es una característica de las apps».
   - **[MC] Cómo se concilia con la propuesta de la mesa:** el envío con la app cerrada es una característica **configurable por el administrador, por app**, según el criterio del §4. Con el trabajo de fondo de Android, el teléfono envía cuando engancha red aunque la app esté cerrada.
     - **Lo que configura el administrador:** encendido o apagado, y con qué red (cualquiera o sólo wifi). La batería se cuida porque Android corre el trabajo sólo cuando hay red y lo agrupa.
     - **En el modo sin cuenta** funciona desde la primera versión.
     - **Con cuenta,** hace falta la credencial propia del teléfono. Para bajar el riesgo de un teléfono robado: que **sólo sirva para subir** a la bandeja (no lee datos ni entra al panel) y que el administrador la pueda **revocar**.
     - **Lo que falta decidir:** si con cuenta entra en la primera versión o en la segunda, y qué valor trae por defecto.

   **Respuesta del PO** (lun 21/12 10:20, uuid 60dd6c09, y 10:29, uuid 79ab5baa): configurable por el administrador, por app; con cuenta **va en la primera versión** («lo de UICascaron - va en la primera versión»), con la credencial propia del teléfono que sólo sube y el administrador puede revocar. Para probar la entrada con la cuenta del teléfono (D18), el g42 tiene una cuenta de Google de pruebas del PO. **Por defecto:** encendido en RelevamientoVial (el agente que viaja en el auto) y apagado en Trayecto (la encuesta de movilidad). El PO lo confirmó a las 10:31: «ahora sí, me confundí yo, trayecto apagada, y relevamientovial encendido, es así».
2. **Envío automático por defecto.**
   - **Qué es:** si la app envía sola en cuanto hay red, y con qué red.
   - **Propuesta de la mesa:** encendido; «sólo con wifi» como sugerencia, que la persona puede cambiar; sin «sólo datos» en Trayecto. En RelevamientoVial, según la pregunta 1.
   - **[MC]** De acuerdo: «sólo con wifi» cuida el plan de datos del encuestador que usa su propio teléfono.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Encendido, con «sólo con wifi» como sugerencia que la persona puede cambiar, y sin «sólo datos» en Trayecto; en RelevamientoVial, encendido con cualquier red, como su envío con la app cerrada. Todo configurable por el administrador (criterio del §4).
3. **Encuesta tomada con una versión que se retiró antes de llegar.**
   - **Qué es:** el encuestador toma la encuesta sin señal; mientras tanto, el administrador retira esa versión. Cuando la encuesta llega, ¿cuenta?
   - **Propuesta de la mesa:** entra marcada «versión retirada», se valida contra su propia versión, no se cuenta hasta que decide el administrador, y la persona ve «recibida, en revisión».
   - **[MC]** De acuerdo. Es coherente con tu devolución 0004: lo que llega fuera de lo previsto no se pierde, lo decide el administrador.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** La propuesta de la mesa: entra marcada «versión retirada», no cuenta hasta que decide el administrador, y la persona ve «recibida, en revisión».
4. **Teléfono compartido.**
   - **Qué es:** si varios encuestadores usan el mismo teléfono, cada uno con su cuenta.
   - **Propuesta de la mesa:** varios, cada uno con sus registros separados, como ya hace el framework. El comprobante avisa si hay pendientes de otros, y al cerrar la sesión ofrece «enviar ahora».
   - **[MC]** De acuerdo.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Varios usuarios por teléfono, cada uno con sus registros; el comprobante avisa los pendientes de otros y al cerrar sesión ofrece «enviar ahora».
5. **Días sin señal sin volver a ingresar.**
   - **Qué es:** cuántos días puede estar alguien sin señal y todavía enviar sin volver a poner su clave. Más días es más cómodo, pero deja más tiempo expuesto un teléfono robado.
   - **Propuesta de la mesa:** que lo fije cada app, con un aviso antes de vencer y otro al vencer.
   - **[MC]** De acuerdo. Para la demo, el requisito de Trayecto ya dice 180 días sin uso: sirve como valor inicial.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Lo fija cada app (configurable por el administrador), con aviso antes de vencer y al vencer; valor inicial de la demo, 180 días sin uso, como ya dice el requisito de Trayecto.
6. **Quién tomó el dato, en el modo sin cuenta.**
   - **Qué es:** en el modo `Dispositivo` el servidor sabe qué teléfono envió, pero no qué persona tomó cada registro.
   - **Propuesta de la mesa:** guardarlo como un dato más del registro, sin que le dé permisos a nadie. Los jurados difieren en cómo aplicarlo: uno propone RelevamientoVial con cuenta y Trayecto sin cuenta, con el encuestador como dato; otro, que en Trayecto decidas vos.
   - **[MC]** Sí al dato. En Trayecto ya decidiste el alta del encuestador con código o con la cuenta del teléfono (D18), así que el nombre del encuestador ya está a mano.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Sí: quién tomó el dato va como dato del registro, sin dar permisos. En Trayecto es el encuestador dado de alta (D18); en RelevamientoVial, el agente.
7. **Teléfono sin espacio con pendientes.**
   - **Qué es:** las fotos y audios quedan en el teléfono hasta que el servidor confirma, y RelevamientoVial además saca capturas periódicas del asfalto. El espacio se puede acabar.
   - **Propuesta de la mesa:** avisar al llegar a un umbral; **nunca borrar lo pendiente**; frenar primero las capturas periódicas, y las manuales sólo cuando ya no entre un registro completo. Antes, medir cuánto ocupa una jornada.
   - **[MC]** De acuerdo.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** La propuesta de la mesa: aviso en un umbral, nunca se borra lo pendiente, primero se frenan las capturas periódicas; antes, medir cuánto ocupa una jornada.
8. **Duración máxima de un audio en la primera versión.**
   - **Qué es:** un audio largo puede no terminar de subir con mala señal. De eso depende si hace falta ya la «subida reanudable», la que sigue desde donde se cortó.
   - **Propuesta de la mesa:** un tope de duración que permita subir el audio entero; la subida reanudable, para el video de la segunda versión.
   - **[MC]** De acuerdo. La cifra la mide la prueba de mañana.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Un tope de duración que permita subir el audio entero, con la cifra que mida la prueba 2032; la subida reanudable, para el video de la segunda versión.
9. **Cuántos días se guarda en el teléfono lo ya enviado.**
   - **Propuesta de la mesa:** hasta que el servidor da el «completo», más los días que fije cada app.
   - **[MC]** De acuerdo.

   **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Hasta el «completo» del servidor, más los días que fije cada app (configurable por el administrador).
10. **Cómo bajan los cambios del servidor por defecto.**
    - **Propuesta de la mesa:** en RelevamientoVial, el plan de trabajo se iguala solo al del servidor; en Trayecto, a mano, con aviso.
    - **[MC]** De acuerdo.

    **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** RelevamientoVial se iguala solo al plan del servidor; Trayecto, a mano con aviso. Configurable por app.
11. **Cuándo se pone en rojo el aviso de atraso.**
    - **Qué es:** cuántos pendientes y cuánto tiempo sin sincronizar hacen que el panel avise en rojo.
    - **Propuesta de la mesa:** que lo fije el administrador, medido con la hora del servidor.
    - **[MC]** De acuerdo.

    **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Los fija el administrador, medidos con la hora del servidor; cada app trae un valor inicial.
12. **Un registro incompleto, en el panel.**
    - **Propuesta de la mesa:** el administrador lo ve marcado, pero no entra en los totales ni en lo que se exporta.
    - **[MC]** De acuerdo: es tu regla del paquete completo.

    **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Marcado para el administrador, fuera de totales y exportes.
13. **Desde cuándo un teléfono está «trabado».**
    - **Propuesta de la mesa:** desde su último contacto con el servidor, no desde que llegaron sus datos. La cifra se fija con el uso.
    - **[MC]** De acuerdo.

    **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Desde el último contacto del teléfono; la cifra se fija con el uso y es configurable.
14. **Cerrar un registro al que le falta un adjunto que no va a llegar.**
    - **Qué es:** por ejemplo, el teléfono se rompió antes de subir una foto.
    - **Propuesta de la mesa:** el administrador puede cerrarlo, con motivo y firma, y queda distinto de uno completo.
    - **[MC]** De acuerdo.

    **Respuesta del PO:** delegada en Mi-Claudia (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»). **Queda:** Sí, con motivo y firma, distinto de un completo.

## 6. Las 12 decisiones técnicas que rigen solas

**Qué es.** Son las K2 de la mesa (§5 de la propuesta). **Rigen solas el mié 23/12 a las 10:00** si no las objetás, y ninguna se implementa antes (#777).

| # | Qué decide, en corto |
|---|---|
| 1 | Una foto o un audio enviado se borra del teléfono recién cuando el servidor da el «completo»; la app avisa si el espacio libre baja |
| 2 | Cada registro se envía tal como se guardó, aunque después cambie la encuesta |
| 3 | Comprobante, panel y vencimiento usan la hora del servidor, corregida contra la del teléfono; nunca se bloquea la toma por la hora |
| 4 | Topes separados para el registro y para cada adjunto; si una subida no avanza, se corta y se reintenta; contador de intentos en Diagnóstico |
| 5 | Al cambiar de red, la app rehace sus conexiones y cancela la subida en curso, sin duplicar nada; la persona ve «reconectando» |
| 6 | Un solo trabajo de fondo avisa los pendientes y «tu sesión vence en N días», y comprueba que haya permiso de notificaciones |
| 7 | Una falla de red se reintenta siempre; sólo un rechazo del servidor saca un registro de la cola |
| 8 | El servidor decide si el paquete está completo, con una huella de cada adjunto, y recién ahí lo da por enviado |
| 9 | «Sólo lo completo cuenta» entra como un campo nuevo de la consulta, sin cambiar lo que ya existe |
| 10 | La bandeja no usa servicios que Google Play restringe, como la exención de batería |
| 11 | Toda la red la maneja el framework; la app de cada ejemplo sólo encola y lee estados |
| 12 | La subida reanudable va por debajo de cada adjunto, sin que la app lo note; el protocolo se elige después de verificarlo |

**[MC] Propuesta:** dejarlas regir. Son técnicas, se pueden deshacer, y resuelven justo los tres problemas que encontró la mesa.

**Respuesta del PO:** delegada (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»): **aprobadas, rigen desde ahora**, sin esperar al mié 23/12 10:00.

## 7. Lo que sigue en curso, sin pedirte nada

- **Trayecto, la firma de la maqueta 4** (fase 2057): en curso; espera el destrabe del §3. La versión 1.5 de los requisitos quedó aprobada a las 08:34 (2056), y tus respuestas de la ronda 14 están asentadas (`14-Respuestas.md`).
- **Sincronización, la prueba medida** (2032): mar 22/12 a las 09:00. Prueba la bandeja con cambios de red y DNS lento, y el paquete completo.
- **Sincronización, tramo 2** (2033): mié 23/12 a las 09:00. Investiga la configuración remota con bloqueo y la gestión de equipos por etiqueta (frentes C y D de tu caso).
- **Configuración en dos capas** (2049): jue 24/12 a las 09:00. Lo que decidiste en la devolución 0004: ajustes fijos y sugeridos que manda el administrador.
- **Los dos ejemplos** (#140 Trayecto y #141 RelevamientoVial): siguen; la fecha de revisión es el lun 28/12, no un plazo.

## 8. Dos pedidos que esperan tu momento

1. **Comparar capturas lado a lado contra PushDispatch** (#215, issue #2 de UICascaron.Documentacion).
   - **Qué es:** UICascaron quiere comparar sus pantallas con las de PushDispatch, para ver si el estilo de la casa se aplica igual. Lo dejaste como issue asignado a vos el 6/12. No frena nada.
   - **[MC] Propuesta:** hacerlo cuando la maqueta 4 esté firmada, porque es la que tiene el estilo al día.

   **Respuesta del PO:** delegada (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»): como propone Mi-Claudia, sin acción por ahora; se trata cuando UICascaron lo traiga.
2. **Publicar la prueba en internet** (#299, issue #3 de EncuestaMovilidadUrbana.Documentacion).
   - **Qué es:** cuando haya una prueba para mostrar, UICascaron necesita tu sí para publicarla en un sitio abierto. Lo dejaste como issue asignado a vos el 6/12.
   - **[MC] Propuesta:** decidirlo cuando UICascaron diga qué publica, dónde y con qué datos. No hace falta contestar ahora.

   **Respuesta del PO:** delegada (lun 21/12 10:31, uuid 3ebfaf9f: «con lo que tenés, en devolución para uicascaron te alcanza, si no completalo vos y envialo»): como propone Mi-Claudia, sin acción por ahora; se trata cuando UICascaron lo traiga.

## 9. Lo que tiene que hacer Mi-Claudia

- **La idea inicial versión 2 de Trayecto** (#745, vence hoy): en Lab-Ideas.Iniciales, con la historia ya cerrada y escrita para reusar en otros proyectos.
- **Poner al día la lámina LG-CDD-EMU y la devolución 0002** con la norma CDD 0.16 (#734, vence el 28/12).

## 10. Seguimiento

Lo que resuelvas y lo que se le mande a UICascaron (o a CDD), con la hora, se anota acá.

| Qué | Respuesta del PO | Enviado | Filas |
|---|---|---|---|
| §3, el cambio de CDD (0.16.11): en binarios, sólo términos de 5 o más letras | Aprobado (10:13): «el cambio de CDD lo apruebo» | A CDD, 10:1x, para aplicarlo ya, con la mejora de Mi-Claudia como sugerencia (buscar todos los términos en metadatos y capa de texto) | `infra.pendiente` #24, respondido |
| §3, de fondo: inventario de imágenes y binarios por hash, con calificación (idea del PO, 10:23, con mejoras de Mi-Claudia: OCR del texto visible, texto guardado en privado, versión de la lista) | Aprobado todo (10:27): «tenés toda mi aprobación, tenés luz verde en todo, pasáselo a INFRA y a CDD», incluido instalar el lector de texto en imágenes | A INFRA (inventario, calificador e instalación) y a CDD (que su control consulte el inventario), 10:2x | #781 |
| §5, pregunta 1: envío con la app cerrada | Configurable por el administrador, por app; con cuenta, en la primera versión (credencial propia del teléfono que sólo sube y se puede revocar); por defecto encendido en RelevamientoVial y apagado en Trayecto (10:20 a 10:31) | A UICascaron, 10:3x, junto con el criterio de diseño de las PoC (§4) y la cuenta de pruebas del g42 para la entrada con la cuenta del teléfono | #776 |
| §4, §5 (preguntas 2 a 14), §6 (las 12 K2) y §8 | Delegadas en Mi-Claudia (10:31): se adoptan las propuestas de la mesa con las notas [MC] y el criterio del §4; las K2 rigen desde ahora; #215 y #299 sin acción por ahora | A UICascaron, 10:3x, con la respuesta de cada pregunta | #776, #777 y #779 |
