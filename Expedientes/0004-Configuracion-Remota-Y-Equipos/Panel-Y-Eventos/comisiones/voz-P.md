# Voz P · expediente 0004, segunda parte · El panel y la configuración del equipo

Frente P del README §5: los puntos 1 a 4 del PO. La base es la primera parte (`../Propuesta.md` §3.1 a §3.3, `../Informe.md` §3); acá se cita y se suma sólo lo nuevo.

## Índice

1. Qué encontré
2. Qué conviene tomar para UICascaron
3. Lo que no pude mirar
4. Fuentes web

Cómo se cita: el framework, con ruta relativa al repositorio `UICascaron` y línea; la web, con [P1] a [P3] (§4), páginas abiertas el 2026-12-23 con cita literal; la primera parte, por sección.

## 1. Qué encontré

### El framework hoy

1. **`Demo/contenedor/` no es el receptor.** Tiene un solo archivo, `Dockerfile`, que es la «receta del contenedor de compilación de la demo» (`Demo/contenedor/Dockerfile:1-2`). El README §4 lo nombra como el receptor. El receptor está en `Demo/tools/UICascaron.Receptor/`: «un doble de prueba del lado servidor de la demo […] NO es un servidor de producción» (`Program.cs:6-8`).
2. **Lo que hoy hace de panel son dos listados en JSON, sin pantalla.** El receptor tiene estas rutas: `/salud` (`Program.cs:60`), `/referencias/{conjunto}` (`RecepcionDeAcciones.cs:26`), `POST /acciones/{accion}` y `GET /acciones` (`RecepcionDeAcciones.cs:35,65`), `POST /respuestas`, `GET /respuestas` y `GET /respuestas/{clave}` (`RecepcionDeRespuestas.cs:31,121,132`), las fotos (`RecepcionDeFotos.cs:15,39`), la sesión (`IngresoApi/IngresoApiDelReceptor.cs:46,67,72`) y el canal estático (`CanalEstatico.cs:22`). Con autenticación, cada identidad ve sólo lo suyo (`RecepcionDeAcciones.cs:63-69`).
3. **Negativo: no hay ninguna ruta de equipos, de configuración por equipo ni de reporte.** Dónde lo busqué: todas las llamadas `MapGet`, `MapPost` y `MapPut` de la carpeta del receptor, y las cadenas `referencias/configuracion` y `equipos/reporte` en todo `Demo/`. No hubo resultados. `/referencias/{conjunto}` devuelve un archivo por conjunto y no distingue equipos (`RecepcionDeAcciones.cs:26-32`). Por eso, la configuración por equipo de `../Propuesta.md` §3.1 es una ruta nueva.
4. **La configuración se fija al compilar** (`Demo/src/UICascaron.Shell/ConfiguracionDelCascaron.cs:6-11`). La tabla `configuracion` sólo guarda pares clave-valor, sin origen (`Demo/src/UICascaron.Shell/Data/Tablas.cs:101-106`), y ahí vive también el id de instalación `instalacion.id` (`Demo/src/UICascaron.Shell/Sync/IdentidadDelDispositivo.cs:14-24`). Ya estaba en `../Informe.md` §2.
5. **Negativo: la app no tiene una pantalla de configuración del usuario.** Dónde lo busqué: `ajustes`, `preferencias`, `accesibilidad`, «tamaño de letra» y `FontScale` en los `.cs`, `.xaml`, `.js` y `.html` de `Demo/src`. Sólo aparecieron archivos de la cámara, del ingreso y del puente. La «configuración del usuario» del PO nace con `config.set` (`../Propuesta.md` §3.1). Hoy no hay nada que leer ni que mostrar.

### La industria (sólo lo nuevo respecto de la primera parte)

6. **Intune, estado por política y por equipo.** Los estados que muestra son «**Succeeded**: The policy is applied successfully», «**Error**: The policy failed to apply. The message typically displays with an error code that links to an explanation», «**Conflict**: Two settings are applied to the same device, and Intune can't sort out the conflict», «**Pending**: The device hasn't checked in with Intune to receive the policy yet» y «**Not applicable**: The device can't receive the policy» [P1].
7. **Intune, detalle por ajuste y por equipo.** «Per setting status […] shows the individual settings in the policy, and their status» [P1]. Desde el equipo: «Select **Device configuration**. All configuration policies that apply to the device are listed». Ante un conflicto: «you see all the policies, and the profile names that have the setting causing the conflict» [P1].
8. **Intune, la vista puede estar atrasada.** «devices that haven't checked-in recently can show outdated statuses», y el informe de asignación «can take 24-48 hours to reflect recent assignment or group membership changes» [P1]. El listado muestra además «the last time the user/device checked in» [P1].
9. **Intune asigna a usuarios y grupos, con filtros, y no por equipo.** En la ficha de la política: «**Assignments**: See the users and groups that receive policy, and see any existing filters» [P1]. Separa además quién mira de quién cambia: «**Read Only Operator**: […] can view existing policies and view reports. It can't make any changes» [P1] (toca la pregunta 4).
10. **Intune distingue usuario de equipo.** «If one device has multiple users, this report shows the status for each user» [P1]. Lo uso como observación en §2, P1.
11. **Chrome muestra en el propio equipo qué rige y de dónde viene.** En `chrome://policy`: «All Chrome policies currently in effect on that device are listed in the Applies to: column»; el origen es «Platform, Cloud, or Enterprise default»; «If the policy hasn't been set, the value is Not set»; hay un botón «Reload policies»; y «device-level policies take precedence over policies set at other levels» [P2]. Qué significan las columnas «Level» y «Status»: [SIN VERIFICAR]. La página no las describe y la búsqueda sólo las trajo de una fuente secundaria.
12. **Accesibilidad.** WCAG 1.4.4 (nivel AA) pide que «text can be resized without assistive technology up to 200 percent without loss of content or functionality». Agrega que «The scaling of content is primarily a user agent responsibility» y que el autor cumple con un contenido «that does not prevent the user agent from scaling the content effectively» [P3].
13. **Ya cubierto en la primera parte, citado y no repetido** (`../Informe.md` §3):
    - Chrome: lo obligatorio gana a lo recomendado y el control bloqueado se deshabilita con un mensaje [W5][W6].
    - Android Enterprise: el bloqueo lo hace la app, sin modo fijo o sugerido por clave, y la app puede contestar su estado [W8].
    - Intune: fijo o sugerido por ajuste, con la clave compañera `…UserChangeAllowed` [W11].
    - ODK: ajustes protegidos con contraseña, que se esconden, y el QR lleva las contraseñas en claro [W12][W13].
14. **CommCare, KoboToolbox y Survey123:** no los busqué (§3). Qué hacen con la configuración del usuario: [SIN VERIFICAR].

## 2. Qué conviene tomar para UICascaron

Lo que sigue son propuestas. Cada una lleva su clase de decisión y la pregunta abierta de la que depende, si depende de alguna.

**P1. Cómo encaja la configuración del usuario con las dos capas.**
- **Qué entendí.** Entendí el punto 1 del PO así: el administrador puede tocar desde el panel los mismos ajustes que la persona toca en la app. Lo deduzco de la definición del README §1: la del usuario «se toma como la del equipo». ¿Va?
- **La resolución no cambia.** Sigue siendo fijo > usuario > sugerido > valor por defecto (`../Propuesta.md` §3.1). Lo que eligió la persona es la capa «usuario».
- **Qué ofrece el panel.** Desde el panel, el administrador no escribe la capa del usuario. Tiene tres acciones:
  - ver lo elegido, que llega en el reporte (`../Propuesta.md` §3.3) con `modo: "usuario"`;
  - sugerir: un sugerido no pisa una elección (primera parte);
  - fijar.
- **Una acción nueva.** «Volver a lo sugerido en este equipo» borra la elección de la persona para una clave, con registro y con aviso en la app. **K3** (toca a la persona y a la experiencia).
- **Qué se descarta.** Escribir la capa «usuario» desde el servidor. Borraría quién eligió cada valor, que es lo que la primera parte agrega con la columna `modo`. **K2.**
- **Observación, sin reabrir nada.** Intune reporta por usuario dentro del equipo [P1]. Con el ingreso por usuario que ya existe (`IngresoApi/`), un teléfono compartido mezclaría las preferencias de varias personas. Supongo un equipo por persona. Si los equipos se comparten, la capa «usuario» va por cuenta y no por equipo. Lo dejo como pregunta al PO.
- **Depende de** la pregunta 5 (si el reporte trae las elecciones de la persona) y de la pregunta 6 (si la persona lo ve en «qué ve la organización»).

**P2. Perfil por equipo o general, con su costo de mantenimiento.**
- **Qué se propone.** Un perfil general («todos») más etiquetas ordenadas (`../Propuesta.md` §3.2). El caso de un solo equipo es una etiqueta de un solo miembro, no un tipo de perfil aparte. Así la función de resolución no cambia. Intune hace lo mismo: asigna a grupos con filtros [P1].
- **Costo.**
  - Un perfil por equipo es un perfil más que revisar con cada cambio de esquema o de política, por cada equipo. El costo crece con la cantidad de equipos.
  - El general con excepciones cuesta 1 + la cantidad de excepciones.
  - Para que las excepciones no queden olvidadas, el panel las lista aparte («excepciones de un solo equipo», con su antigüedad) y deja ponerles una fecha de vencimiento.
- **Clase.** **K2.** Si el PO quiere perfiles por equipo como algo de primera clase, cambia el alcance y pasa a **K3**.

**P3. El ajuste que permite o no entrar a la configuración.**
- **El ajuste.** Una clave nueva del esquema, `config.acceso`, fijable, con tres valores:
  - `abierta` (el valor por defecto);
  - `solo_lectura`: la persona ve todo, con los candados, y no cambia nada;
  - `cerrada`: la pantalla se reduce a lo que siempre queda accesible.
- **Qué se bloquea.** El bloqueo lo aplica la app, como en Android Enterprise (`../Informe.md` §3 [W8]). El bloqueo fino sigue siendo el fijo de cada clave. **K2.**
- **Qué queda siempre accesible, aunque el acceso esté cerrado:**
  - el tamaño de letra: la app no impide el escalado del sistema [P3] y no se puede fijar;
  - el tema, que nunca es fijable (README §3);
  - la pantalla «qué ve la organización» (`../Propuesta.md` §3.3);
  - la versión de la app, para el diagnóstico por teléfono;
  - el cierre de sesión.
  
  **K3** (persona y experiencia). El idioma, si existe, lo propongo en la misma lista.
- **Cómo se destraba en el campo.** Desde el panel, con un cambio del fijo que baja en la próxima consulta. No con una contraseña en el QR, como ODK (`../Informe.md` §3 [W13]). **K3** (seguridad).

**P4. La vista «qué se configuró en este equipo».**
- **Encabezado:**
  - equipo y etiquetas;
  - versiones de la app, del contenido y del contenedor;
  - última configuración bajada (`{epoca, numero}`), último acuse y último contacto (hora del servidor);
  - un aviso «puede estar desactualizado» cuando el último contacto es viejo [P1].
- **Columnas, una fila por clave:**

  | Ajuste | Valor que rige | Origen | Viene de | Valor pedido | Estado | Desde | Motivo |
  |---|---|---|---|---|---|---|---|
  | Nombre legible y clave | Lo que reportó el equipo | fijo, usuario, sugerido o defecto | Etiqueta o «todos» que lo dio | Lo que manda el panel, si difiere | Ver abajo | Fecha de aplicación | El del fijo |

  «Viene de» copia el origen de `chrome://policy` [P2] y el detalle de conflicto de Intune [P1].
- **Estados.** Están modelados sobre los de Intune [P1]:
  - Aplicado.
  - Pendiente: no contactó desde el cambio.
  - Rechazado: el acuse trae un error, con su código.
  - No rige: el contenedor no conoce la clave. Es «este ajuste fijo no rige» de `../Propuesta.md` §3.3.
  - Elegido por la persona: el sugerido no rige porque la persona eligió otro valor. No es una falla.
  
  No hay «Conflicto», porque el servidor resuelve antes de bajar (`../Propuesta.md` §3.2). En su lugar, cada fila muestra qué etiqueta ganó y a cuál le ganó.
- **Filtros.** Un filtro por estado sobre todos los equipos, como el informe de Intune que filtra «only errors, conflicts» [P1].
- **Clase.** Columnas y estados, **K2**. Mostrar los valores que eligió la persona, **K3**: depende de las preguntas 5 y 6.
- **Lo que pide al receptor.** Hoy no existe nada de esto (§1, ítems 2 y 3). Hacen falta `GET referencias/configuracion` por equipo y `POST equipos/reporte` (`../Propuesta.md` §3.1 y §3.3), y una pantalla. Hoy sólo hay listados en JSON.

## 3. Lo que no pude mirar

- **Por el tope, sin buscar:** CommCare, KoboToolbox y Survey123; la consola de Google para Android por equipo; la restricción del sistema que impide entrar a los ajustes de Android; y el texto dinámico de iOS. Hice 2 búsquedas y abrí 3 páginas.
- **Sin verificar:** el significado de las columnas «Level» y «Status» de `chrome://policy`, y qué ve la persona en iOS (ya marcado en la primera parte).
- **Sin leer:** los XAML y las páginas del contenido de la Shell. El negativo del ítem 5 sale de una búsqueda por palabras, no de leerlos.
- **La errata del README §4** (`Demo/contenedor/` por el receptor) la resolví ubicando el receptor real. No es un negativo de fondo.

## 4. Fuentes web

- [P1] https://learn.microsoft.com/en-us/intune/intune-service/configuration/device-profile-monitor (canónica: `learn.microsoft.com/en-us/intune/device-configuration/monitor-device-profile`, actualizada el 2026-12-04).
- [P2] https://support.google.com/chrome/a/answer/9024365
- [P3] https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
