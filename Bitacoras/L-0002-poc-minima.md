# L-0002 · PoC mínima del framework: el recorrido después del corte

- **Tarea:** 81, fase 535, T1-5 (paso 3b del plan Creacion-UICascaron 1.3).
- **Fecha:** 2026-12-07, de 08:47 a 09:40 (hora de Argentina).
- **Código:** repo UICascaron, PR #6 (rama `corte/framework-ejemplo`). La etiqueta `antes-del-corte` (648ef6c) es el último commit con el dominio de la encuesta.
- **Resultado:** **la PoC hace el recorrido completo.** La autoprueba de datos encontró una falla de las consultas precompiladas que sólo se ve en el teléfono ([R-0005](../Reportes/R-0005-consulta-precompilada-con-null.md)). Quedó arreglada en el mismo PR.

## Entorno

| | L-0002 |
|---|---|
| Emulador | `fc-android-emu-hpdev`, Android 13 API 33 x86_64, con emu-slot. Densidad bajada a 240 durante el recorrido para ver más pantalla, y vuelta a 420 al terminar |
| WebView | 155.0.8059.43 |
| APK | Debug android-x64 `com.uicascaron.demo`, compilado en i9dev con turno, con la imagen `fc-demo-build:f327f6144f9b` |
| Receptor | En i9dev, puerto 8099 (`https://i9dev:8099`). El emulador entra con el nombre completo del tailnet, porque Android no aplica dominios de búsqueda y el nombre corto no le resuelve. Escucha sólo en la interfaz del tailnet de i9dev, con la CA de demostración regenerada con los dos nombres, el corto y el completo, en el SAN (`FC_TLS_DNS`) |
| Modo de ingreso | A3, sin OIDC, como E02 y L-0001 |

## Recorrido

| Paso | Qué pasó | Evidencia |
|---|---|---|
| 1. Instalación limpia y primer arranque | activa la semilla `1.0.0+6406e0a`, con 1 definición (`poc-formulario` v1); Listo a t≈50 s (emulador recién encendido) | `logcat-1-semilla.txt` |
| 2. «Guardar una nota», sin servidor (SoloLocal) | «Notas guardadas: 1» | `captura-2-nota.png` |
| 3. Formulario sin servidor (Encolable) | dos pasos; queda «Por enviar: 1» y `outbox: encolada 27a6b0a4… (poc-formulario v1)`. «Enviar ahora» (SoloEnLinea) está deshabilitado, con el motivo «El servidor no responde» | `captura-3a-formulario-paso-2.png`, `captura-3-formulario-sin-red.png` |
| 4. Autoprueba de datos (R-0003), con el outbox con una fila | **FALLA, 7 de 9**: `ListarDefinicionesAsync` y `ObtenerDefinicionAsync` dan 0 filas, aunque la definición está guardada (R-0005) | `logcat-4-autoprueba.txt` |
| 4 bis. Con el arreglo (`adb install -r`, conserva los datos) | **OK, 10 de 10**: cada método de lectura de `IDb` devuelve filas, y `ListarDefinicionesAsync` se prueba con null y con un id | `logcat-4b-autoprueba-arreglada.txt` |
| 5. Se publican el contenido 1.1.0 y la definición v2, y vuelve el receptor | `intento 1 → Enviada (HTTP 201)`; se bajan `contenido-1.1.0.zip` y `poc-formulario/v2.json` | `logcat-5-v1-envia-baja-v2.txt`, `receptor-respuestas-poc.json` (aceptada, `versionDefinicion` 1) |
| 6. Arranque en frío | `activada 1.1.0+f60936b (desde staging)`; Inicio con «Novedades», «definición v2» y puente 1.3.0 | `logcat-6-v2-activa.txt`, `captura-6-inicio-v2.png` |
| 7. Índice con firma inválida | `Rechazado FirmaInvalida (keyId «demo-2026»)`; sigue la 1.1.0 | `logcat-7-firma-invalida.txt` |
| 8. Contenido 1.2.0 sin Listo | se baja; se activa; «1 de 2 cargas sin Listo; se reintenta»; «rollback… queda como fallida; vuelve a previous 1.1.0» | `logcat-8a-…` a `logcat-8d-sin-listo-vuelve.txt` |

Los datos del formulario son de prueba.

## Lo que no se hizo

- **El recorrido en navegador** (`probar-en-navegador.sh`) no se corrió en esta bitácora. Desde el 2026-12-08 corre en la CI de GitHub (workflow «Navegador», UICascaron PR #10): 97 comprobaciones en verde, después de arreglar la falla que encontró en su primera corrida ([R-0006](../Reportes/R-0006-bloquear-sin-desbloqueo-activado.md)).
- **El ingreso con OIDC en el emulador** no es parte de este recorrido, igual que en L-0001.
- **Repetir el recorrido con el nombre corto «i9dev»** no hace falta. Medido el 8/12: Android no aplica dominios de búsqueda, así que en el emulador el nombre corto no va a resolver nunca. En emuladores y apps móviles va el nombre completo, que es el que usó este recorrido, y éste queda como el válido.

## Fricciones de la casa (declaradas)

- **La interfaz del sistema de Android se colgó** dos veces en el primer arranque. Hubo que cerrarla para que se reiniciara.
- **El área de contenido es chica a 420 dpi**, como ya había anotado L-0001. Se bajó la densidad del emulador durante el recorrido y se volvió atrás.
- **La imagen de compilación no trae `patch`.** Los rojos provocados de `etapas/` se aplicaron en el host, y la prueba corrió en el contenedor.
- **Todo `docker run` fue con turno de INFRA** (turnos 670 a 686, en i9dev). El adb del emulador corrió dentro de su contenedor, por ssh.
