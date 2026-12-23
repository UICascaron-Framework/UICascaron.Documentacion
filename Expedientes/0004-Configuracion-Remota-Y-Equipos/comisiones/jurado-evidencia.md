# Jurado · lente evidencia · expediente 0004

> La pregunta de esta lente: ¿la fuente sostiene la opción? Leí README §1, §3 y §8 y `comisiones/refutador.md`. Además de lo que comprobó el refutador (§5), comprobé hoy:
> - **Consola de Google** (S 16), en https://knowledge.workspace.google.com/admin/users/advanced/customize-service-settings-using-configuration-groups: «The user gets the settings of the highest priority group they belong to.», «Settings aren't added across a user's groups.» y «Adjust the priority of the group by dragging the group up or down.»
> - **Firebase** (C af. 45), en https://firebase.google.com/docs/remote-config/loading: «Strategy 3: Load new values for next startup», y en esa estrategia, «your app activates fetched values on startup before attempting to fetch new ones».
> - **Código del framework:** `AutenticacionDelReceptor.cs`, línea 15: «sin ninguna, el receptor acepta sin token»; `ConfiguracionDelCascaron.cs`, línea 24: `Leer("FcIngreso", "Ninguno")`; `Actualizador.cs`, líneas 435-436: el antirretroceso estrictamente mayor, que hoy rige para el contenido y no para la configuración.

## 1. Votos

| Q | Voto | Clase | Por qué, desde la evidencia |
|---|---|---|---|
| Q1 | **(b), con una variante** | K2 | La prioridad ordenada tiene una fuente oficial, que comprobé, y lo obligatorio sobre lo recomendado también (Chrome, comprobada por el refutador). (a) también existe en Intune: las dos son prácticas reales y la elección sale del caso 3, que no se probó. **Variante:** Google no suma ajustes entre grupos, y la fusión clave por clave de la propuesta no está en la cita. Hay que decir si se fusiona por clave o si gana la etiqueta entera, y probarlo como función pura. |
| Q2 | **(b)** | K2 | No tiene fuente externa. Se deduce del caso 4 y de «the device gets the policy or profile on its next sync» (Intune, comprobada): si no hay sincronización, no hay corrección. Alcanza como regla del esquema, con una prueba aislada antes de cerrarla. |
| Q3 | **(b)** | K2 | Firebase sostiene que el momento de aplicar se elige y que activar al arrancar es práctica oficial (comprobada). «Nunca con una encuesta abierta» y la versión guardada en cada respuesta se deducen del caso 2: son correctas, pero no tienen cita. |
| Q4 | **(b)** | K2 | El código confirma que el antirretroceso estricto existe para el contenido. Las dos fallas (la copia de respaldo y el servidor de prueba) se deducen y no se probaron. El par (identidad, número) necesita definir qué es la «identidad del servidor» y probarse como función pura, junto con la configuración vacía explícita. |
| Q5 | **(c) por etapas, con (a) como mínimo** | K2 | La contradicción entre C y S no la resuelve ninguna fuente abierta: `app_restrictions.xml` y AppConfig no se comprobaron. La guarda de versión mayor (`VerificacionDelIndice.cs`, comprobada por el refutador) sostiene el hueco que describe el caso 10. El mínimo (a) es lo que menos depende de evidencia faltante. |
| Q6 | **(b); (c) como pieza** | K2 | El tope de 100 por lote (D12) no está comprobado. La diferencia y «volver a la anterior» no tienen fuente; son diseño y se apoyan en Q4. Lo voto porque el riesgo del caso 4 lo justifica, no porque esté respaldado por una fuente. |
| Q7 | **(b)** | K2 | Es el voto con más evidencia: lo comprobé en el código (la línea 15 y el `Ninguno` por defecto). §3 dice que la credencial va con cuenta, pero no dice nada del modo sin cuenta; leído al pie de la letra, (b) no lo reabre. Falta definir cómo se da de alta la credencial sin cuenta (el código de un solo uso de C-10 y S 2.5). |
| Q8 | **(b)** | K2 la mecánica; K3-4 | D13 cita a Intune: lo pedido en el servidor no confirma lo cumplido en el teléfono. Eso sostiene que el registro del administrador sea el dato del servidor y la aceptación, una confirmación aparte. No lo comprobé. |

## 2. Puntaje: 3 de 5

Lo que el refutador cita, lo cita bien: las dos páginas y las seis ubicaciones de código se sostienen, y lo que no abrió está marcado «no comprobada». Pero unas 20 de las 29 filas no están comprobadas. Q2, Q4 y Q6 descansan en deducciones de casos de campo sin ninguna prueba corrida, y la fusión por clave de Q1 no está en la fuente.

## 3. Preguntas para el PO

- **Fila 29: falta en §4.** La tabla clasifica como K3 la pantalla «qué ve la organización», con la lectura del art. 5 de la Ley 25.326, pero no aparece entre las K3-1 a K3-7. Propuesta: sumarla como K3-8, con la confirmación de un abogado como pedido aparte (S la pide).
- **Fila 25: cubierta sólo en parte.** «Los roles, K3», pero K3-6 pregunta sólo quién revoca. Falta la pregunta por el conjunto de roles (administrador, encargado y lector) y por lo que puede cada uno.
