# Descripción de la PoC de UICascaron

> Mi-Claudia, vie 18/12/2026, a pedido del PO.
> Describe la prueba de concepto (PoC) tal como corre hoy en el moto g42, con los paquetes 0.3.0 del framework.
> Se lee solo, sin otros documentos; al final están las fuentes.

## Índice

1. [Qué es la PoC](#1-qué-es-la-poc)
2. [Palabras que se usan](#2-palabras-que-se-usan)
3. [Cómo está armada](#3-cómo-está-armada)
   - 3.1 [Las piezas](#31-las-piezas)
   - 3.2 [Cómo se construye y se corre](#32-cómo-se-construye-y-se-corre)
4. [Qué hace la app](#4-qué-hace-la-app)
   - 4.1 [El recorrido de pantallas](#41-el-recorrido-de-pantallas)
   - 4.2 [El formulario](#42-el-formulario)
5. [Ingreso y desbloqueo](#5-ingreso-y-desbloqueo)
   - 5.1 [Dos piezas independientes](#51-dos-piezas-independientes)
   - 5.2 [Usuario y contraseña de prueba](#52-usuario-y-contraseña-de-prueba)
   - 5.3 [Cómo se ve en el teléfono](#53-cómo-se-ve-en-el-teléfono)
6. [Funcionar sin señal](#6-funcionar-sin-señal)
7. [Actualizarse sin pasar por la tienda](#7-actualizarse-sin-pasar-por-la-tienda)
8. [Permisos](#8-permisos)
9. [Lo que la PoC no es](#9-lo-que-la-poc-no-es)
10. [Lo que falta y lo que sigue](#10-lo-que-falta-y-lo-que-sigue)
11. [Cómo probarla](#11-cómo-probarla)
12. [Fuentes](#12-fuentes)

## 1. Qué es la PoC

Es una app Android de ejemplo que muestra, funcionando en un teléfono real, la idea central de UICascaron:

- **una app que se actualiza sola desde un servidor propio, sin pasar por Google Play ni la App Store;**
- **que sigue funcionando sin señal y manda lo pendiente cuando vuelve la red;**
- **y que arma su seguridad con piezas que se eligen por separado:** el ingreso con usuario y clave, y el desbloqueo con la seguridad del teléfono.

No parte de cero. Toma el dominio, las reglas y las pruebas de una app existente del laboratorio, `MovilidadUrbana.MAUI`, con un ABM de localidades y una encuesta de movilidad de tres pasos. Los reparte en las dos mitades que propone el framework: un **contenedor nativo** y un **contenido web**.

Sirve para dos cosas:

- **Como laboratorio:** cada tema de la guía de UICascaron remite a un archivo de la PoC, y se pueden provocar a propósito las fallas que la guía describe (una firma inválida, una versión que no arranca).
- **Como modelo:** muestra cómo se arma un proyecto propio con estos principios.

En el lanzador del teléfono aparece como **«UICascaron Demo»**, y adentro se presenta como **«UICascaron PoC»**.

## 2. Palabras que se usan

| Palabra | Qué quiere decir |
| --- | --- |
| **Cascarón** o **contenedor nativo** | La parte de la app que se instala en el teléfono y casi no cambia. Está hecha en .NET MAUI para Android. Arranca, muestra el contenido, guarda datos y da acceso a las funciones del teléfono. |
| **Contenido** | Las pantallas de la app, hechas en Blazor WebAssembly (una página web que corre dentro de la app). Es lo que cambia seguido y llega por actualización. |
| **Puente** | El canal de mensajes entre el contenido y el cascarón. El contenido no puede usar el teléfono directamente: le pide cada cosa al cascarón por el puente. Hoy va por la versión 2.1.0. |
| **Catálogo de capacidades** | La lista de funciones del teléfono que el cascarón ofrece por el puente, por ejemplo la sesión del usuario (`auth.session`) o la cámara (`camera.capture`). El contenido declara cuáles necesita sí o sí (`requires`) y cuáles son opcionales. |
| **Actualización sin tienda (OTA)** | El contenido nuevo se baja de un servidor propio, firmado, y se activa en el arranque siguiente, sin publicar una versión nueva en la tienda. |
| **Semilla** | El contenido 1.0.0 y la encuesta v1 que vienen dentro del instalable, para que la app funcione la primera vez sin red. |
| **Staging** | El lugar donde queda el contenido nuevo ya bajado, esperando el próximo arranque para activarse. |
| **«Listo»** | La señal que manda el contenido cuando arrancó bien. Si una versión nueva no la manda, el cascarón vuelve a la anterior (rollback). |
| **Pendientes (outbox)** | Las encuestas tomadas sin señal, guardadas en el teléfono hasta que se puedan mandar. |
| **Receptor** | El servidor de prueba de la PoC: ofrece el contenido y las encuestas, y recibe las respuestas. Es un doble de prueba, no un producto. |
| **Pieza A y pieza B** | Las dos partes de la seguridad, independientes: la **A** es el desbloqueo con la seguridad del teléfono y la **B** es el ingreso con usuario y clave (§5). |

## 3. Cómo está armada

### 3.1 Las piezas

```mermaid
flowchart LR
    subgraph Telefono["En el teléfono"]
        Shell["Cascarón<br/>(.NET MAUI Android)"]
        Content["Contenido<br/>(Blazor WebAssembly)"]
        Content -- "puente" --> Shell
    end
    Rec["Receptor<br/>(servidor de prueba)"]
    Shell -- "baja contenido firmado<br/>y encuestas" --> Rec
    Shell -- "manda respuestas<br/>pendientes" --> Rec
```

La solución tiene ocho proyectos .NET 10:

| Pieza | Qué hace |
| --- | --- |
| `UICascaron.Core` | El corazón común: el dominio y las reglas portados de la app original, los contratos del puente y del contenido, el actualizador y las funciones de red y de sesión. |
| `UICascaron.Shell` | El cascarón para Android. |
| `UICascaron.Content` | El contenido: las pantallas en Blazor WebAssembly. |
| `UICascaron.Tools` | Herramientas para generar claves, empaquetar, firmar y retirar contenido. |
| `UICascaron.Receptor` | El servidor de prueba. |
| Tres proyectos de pruebas | Las pruebas del núcleo, del actualizador y de la compuerta, que frena un cambio que rompe lo que ya funcionaba. |

### 3.2 Cómo se construye y se corre

- **Sin instalar nada:** todo se compila dentro de un contenedor Docker, cuya receta está versionada (SDK de .NET 10, Android y Java). Si la receta cambia, se arma una imagen nueva.
- **Un solo guion:** todo se hace con `scripts/guion.sh`: generar claves, publicar contenido, firmar, armar la semilla, levantar el receptor, compilar el instalable, instalarlo y medir el arranque.
- **Con HTTPS:** el receptor escucha con un certificado de una autoridad de prueba que se genera en la máquina de quien corre la PoC. Sólo el instalable de desarrollo confía en ella.

## 4. Qué hace la app

La app se llama **«UICascaron PoC»** y tiene tres pestañas: **Inicio**, **Formulario** y **Actas**. Arriba muestra la versión del contenido que está corriendo (por ejemplo `1.0.0+0dfdc67`). Abajo, siempre, el estado de la conexión («En línea» o «Sin acceso al servidor») y cuántas respuestas quedan **por enviar**.

> Las capturas son del moto g42, del vie 18/12/2026, con los paquetes 0.3.0. Se sacaron con una variante de la app sin el desbloqueo obligatorio, porque con él Android no deja capturar la pantalla (§5.3). Se les recortó la barra de estado del teléfono. Los datos cargados son inventados.

### 4.1 El recorrido de pantallas

**Al abrirla por primera vez:**

1. **Pantalla de carga.** Hoy es la genérica de .NET MAUI, todavía sin diseño propio (§10).

   ![Pantalla de carga genérica de MAUI](Images/01-carga.png)

2. **Ingreso.** Una tarjeta con el emblema, «Ingresá con tu cuenta», el usuario y la clave.

   ![Ingreso vacío](Images/02-ingreso-vacio.png)

   Con el usuario y la clave cargados, la clave se ve oculta y tiene un botón para mostrarla:

   ![Ingreso con usuario y clave](Images/03-ingreso-completo.png)

3. **Protección.** El sistema pide el PIN, el patrón o la huella del teléfono para proteger la app. Esta pantalla no tiene captura (§5.3).
4. **Inicio.** Muestra con qué cuenta se entró («sesión: PO»), el botón «Cerrar sesión» y las versiones de cada parte.

   ![Inicio con la sesión abierta](Images/05-inicio.png)

**Al volver a abrirla:**

1. **«Hola, po.»** con el botón **«Desbloquear»**.
2. El sistema pide el PIN o la huella, y vuelve al contenido.

Estas dos pantallas tampoco tienen captura (§5.3).

### 4.2 El formulario

- **Se arma desde una definición que baja del servidor.** El formulario no está escrito en las pantallas: el contenido lo dibuja a partir de una definición (la v1), que llega del servidor como datos. Para cambiar las preguntas se publica una definición nueva, sin tocar la app.
- **Tiene dos pasos, con reglas de validación.** El primero pide un nombre (al menos 3 caracteres), la edad (entre 0 y 130) y una medida (entre 0 y 1000):

  ![Paso 1 del formulario](Images/06a-encuesta-paso1.png)

  ![Paso 1 completo](Images/06b-encuesta-paso1-completo.png)

  El segundo, «Elección», termina con «Registrar el formulario»:

  ![Paso 2 del formulario](Images/06c-encuesta-paso2.png)

- **La foto todavía no está hecha.** El paso 2 tiene un campo **«Foto (opcional)»** que dice «No disponible: Esta versión de la app no trae «camera.capture»…». Muestra a propósito cómo se comporta la app cuando el contenido pide una capacidad opcional que el cascarón no ofrece: en vez de fallar, la pantalla dice por qué no está. Se va a cambiar por un texto que no parezca un error (§10).

  ![El campo Foto (opcional), no disponible](Images/06d-encuesta-foto-opcional.png)

- **Cada respuesta guarda con qué versión de la definición se tomó.** Así, una respuesta tomada con la v1 sigue siendo válida después de que llegue la v2 (§7).
- **La pestaña «Actas»** no se recorrió en estas capturas.

## 5. Ingreso y desbloqueo

### 5.1 Dos piezas independientes

La seguridad se arma con piezas que se eligen por separado al compilar la app:

| Pieza | Qué hace | Cuándo se ve |
| --- | --- | --- |
| **A. Desbloqueo con la seguridad del teléfono** | Pide el PIN, el patrón, la huella o el rostro del teléfono para abrir la app. Funciona con cuenta o sin ella. Si está elegida, es obligatoria: si el teléfono no tiene bloqueo de pantalla, la app lo dice y no sigue. | Al proteger la app después de ingresar, y cada vez que se reabre o pasa 5 minutos en segundo plano. |
| **B. Ingreso con usuario y clave** | Entra contra la API del servidor del producto, sin un servidor de identidad aparte. | La primera vez, en la pantalla de ingreso. |

En la PoC van las dos juntas, pero cada una funciona sin la otra:

- **Sólo con la A,** la app no tiene cuenta, pero igual pide el PIN para abrirse.
- **Sólo con la B,** se entra con usuario y clave y no se pide nada al reabrir.

El ingreso con un servidor de identidad externo (OIDC, por ejemplo Keycloak) queda como teoría, por decisión del PO del 12/12.

### 5.2 Usuario y contraseña de prueba

| Usuario | Contraseña |
| --- | --- |
| `po` | `1234` |

Es una cuenta sólo para prueba y desarrollo, en el servidor de prueba de la PoC. Si ese servidor está apagado, la app instalada todavía se puede desbloquear, pero no se puede volver a ingresar.

### 5.3 Cómo se ve en el teléfono

1. **Ingresar:** en la pantalla de ingreso, usuario `po` y clave `1234`, y «Ingresar».
2. **Proteger:** apenas se entra, el teléfono pide su PIN, patrón o huella. No lo pide la app sino el sistema.
3. **Cerrar y volver a abrir:** se saca la app de recientes (deslizando hacia arriba) y se abre de nuevo. Aparece «Hola, po.» con «Desbloquear», y el sistema pide el PIN o la huella. Funciona aunque no haya red.
4. **Ver que el contenido se tapa:** en la vista de recientes, la miniatura de la app sale en negro.

**Por qué algunas pantallas no tienen captura.** Con el desbloqueo obligatorio (pieza A), la app le pide a Android que no deje capturar su ventana. Así, nadie puede sacar una foto de la pantalla, ni siquiera desde la computadora. Por eso:

- **No se pueden capturar** el diálogo del sistema que pide el PIN o la huella, ni la pantalla «Hola, po.» con «Desbloquear». Quedan descritas acá.
- **Tampoco la vista de recientes:** con la app protegida a la vista, Android bloquea la captura de toda la pantalla, no sólo de la miniatura. A simple vista, la miniatura de la app sale en negro.
- **Las demás capturas** se sacaron con una variante de la misma app, con el ingreso por la API pero sin el desbloqueo obligatorio, que sí se deja capturar. Cada imagen lo aclara en su descripción (el `.txt` del mismo nombre en `Images/`).

## 6. Funcionar sin señal

- **Se puede completar y registrar el formulario sin acceso al servidor.** La app lo avisa mientras se completa: «Sin acceso al servidor: se guarda y se envía después».

  ![Paso 2 sin acceso al servidor](Images/06e-encuesta-paso2-sin-servidor.png)

  ![Registrar el formulario sin servidor](Images/06f-encuesta-registrar.png)

- **Queda guardado en el teléfono como pendiente.** Se ve «Por enviar: 1» y «Reintentando…», y el botón «Enviar ahora» explica por qué no puede enviar.

  ![Formulario pendiente, por enviar: 1](Images/07a-pendiente-sin-servidor.png)

- **Cuando vuelve la conexión, sale solo.** La app muestra «Enviado a las 15:18», «En línea» y «Por enviar: 0». El servidor lo recibe con la versión de la definición con que se tomó.

  ![Formulario enviado al volver el servidor](Images/07b-enviado.png)

- **El ingreso y el desbloqueo tampoco necesitan red** una vez hecho el primer ingreso.

Para las capturas se cortó el acceso al servidor con la red del teléfono prendida: por eso dice «Sin acceso al servidor» y no «Sin señal». Lo pendiente sigue el mismo camino en los dos casos.

## 7. Actualizarse sin pasar por la tienda

El recorrido que muestra la PoC, de la versión 1 a la 2:

| Paso | Qué se hace | Qué pasa en la app |
| --- | --- | --- |
| 1 | Abrir la app por primera vez | Instala la semilla (contenido 1.0.0 y encuesta v1) y la muestra. |
| 2 | Cortar el servidor y tomar una encuesta | Queda pendiente, con la encuesta v1. |
| 3 | Publicar el contenido y la encuesta v2, y abrir la app | Sigue mostrando la 1.0.0; manda lo pendiente; baja la v2 a staging. |
| 4 | Volver a abrirla | Activa la 1.1.0 antes de mostrar (cabecera azul y «Novedades»); la encuesta nueva usa la v2. |
| 5 | Mirar las respuestas en el servidor | La respuesta tomada con la v1 figura aceptada con la versión 1. |
| 6 | Publicar un contenido con firma inválida | La app lo rechaza y sigue con la 1.1.0. |
| 7 | Publicar una versión que no avisa «Listo» | La app la baja y la prueba; como no arranca bien, después de dos intentos vuelve sola a la 1.1.0 y la marca como fallida. |

**Las salvaguardas:**

- **Firmado:** sólo se activa el contenido firmado con la clave del producto.
- **Rollback:** si una versión nueva no arranca bien, la app vuelve sola a la anterior.
- **Sin cortes:** lo nuevo se activa en el arranque siguiente, nunca con la app abierta.

## 8. Permisos

**Hoy la app no pide ningún permiso en tiempo de ejecución, y es lo correcto.**

- **Internet y el estado de la red:** Android los concede al instalar, sin preguntar.
- **El uso de la huella o el PIN:** también se concede al instalar. El diálogo que aparece no es un permiso: es la seguridad del teléfono, que se pide en el momento.

**Los que va a pedir cuando estén las capacidades**, siempre en el momento de usarlas y diciendo para qué:

| Permiso | Cuándo |
| --- | --- |
| Cámara | Al tocar «Agregar foto», cuando esté la captura de foto (§10). |
| Notificaciones | Si se agrega un aviso del tipo «quedaron encuestas sin enviar». Hoy no está previsto. |
| Ubicación | Si una encuesta guarda dónde se tomó. Hoy ninguna lo pide. |

**La regla del framework:** el contenido declara qué capacidades usa, el cascarón pide el permiso recién cuando la capacidad se usa, y si el permiso se niega, la pantalla dice por qué y la app sigue funcionando.

## 9. Lo que la PoC no es

| Se puede confundir con | Por qué no |
| --- | --- |
| Un producto | El servidor es un doble de prueba, y las claves y la autoridad de certificados son de demostración. |
| Una app para iPhone | En iOS está el diseño, pero no se ensayó. |
| Una app con todos los escenarios probados | Dos escenarios no se ejecutaron: la consulta de actualización disparada por el ingreso y la actualización obligatoria. |
| Una app que arranca en 5 segundos en el g42 | No cumple: en régimen tarda entre 6,9 y 7,3 segundos hasta la primera pantalla. Lo que hacer con eso lo decide el PO. |
| Una app con diseño terminado | La pantalla de ingreso del contenido sigue la guía de estilo, pero la de carga, la de «Desbloquear» y la que pide la seguridad del teléfono se hicieron para que funcionen, sin pasar por diseño. Tampoco hay una pantalla de bienvenida (splash) propia. |

## 10. Lo que falta y lo que sigue

| Qué | Dónde entra |
| --- | --- |
| **Diseño de las pantallas propias del cascarón:** splash con el logo y el color de cada app, y las pantallas de carga, desbloqueo y estado terminal con la guía de estilo | Fase del framework «Pantallas propias del cascarón con diseño», revisada por la mesa de experiencia de usuario de campo. Cada app pone su logo, su nombre y su color. |
| **Ingreso y splash de la encuesta con su marca** | En la maqueta de EncuestaMovilidadUrbana. |
| **La foto de verdad:** abrir la cámara, guardar la imagen con la respuesta, mandarla con lo pendiente y recibirla en el servidor | Fase del framework «camera.capture en el cascarón», antes del ejemplo RelevamientoVial. |
| **El texto del campo «Foto (opcional)»** | Que no parezca un error, por ejemplo «La foto llega en una versión próxima de la app». |
| **El bloque de versiones del inicio** | En el ancho del g42, el valor de la versión se parte en un carácter por renglón (abajo). Va en la fase de pantallas propias del cascarón. |
| **Cuentas de prueba con clave corta** | Una opción del guion para crear cuentas de desarrollo con la clave que se elija. |

El defecto del bloque de versiones, tal como se vio al sacar las capturas:

![La versión partida en un carácter por renglón](Images/05b-inicio-version-partida.png)

## 11. Cómo probarla

1. Tener el servidor de prueba prendido. Lo levanta UICascaron con `scripts/guion.sh servir`. En esta PoC el servidor corre en i9dev, y el teléfono llega a él por el cable USB enchufado a hpdev (un reenvío de adb), no por internet.
2. Abrir «UICascaron Demo» en el g42.
3. Ingresar con `po` / `1234` y seguir los pasos del §5.3.
4. Para ver la actualización sin tienda, el recorrido del §7 se corre con `scripts/guion.sh demo`.

## 12. Fuentes

- Guía del framework, tema 05, «La demo como caso de estudio»: `/UICascaron-Framework/UICascaron/UICascaron/05-La-Demo-Como-Caso-De-Estudio.md`.
- Cómo se corre la demo: `/UICascaron-Framework/UICascaron/UICascaron/Demo/README.md`.
- El puente y el catálogo de capacidades, tema 02: `/UICascaron-Framework/UICascaron/UICascaron/02-Cascaron-Puente-Y-Capacidades.md`.
- La autenticación por piezas: `/UICascaron-Framework/UICascaron/UICascaron/Decisiones/ADR-0002-Autenticacion-Por-Piezas.md`.
- Las versiones: etiquetas `v0.2.0` (ingreso por la API, puente 2.0.0) y `v0.3.0` (desbloqueo con la seguridad del sistema, puente 2.1.0) del repositorio UICascaron.
- Lo que UICascaron explicó durante la demo al PO del 18/12: permisos, diseño de pantallas y foto.
