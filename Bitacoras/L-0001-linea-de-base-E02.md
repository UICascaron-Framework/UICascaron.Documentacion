# L-0001 · Línea de base con E02: la solución renombrada repite el recorrido

- **Tarea:** 81, fase 534, T1-4 (paso 3a del plan Creacion-UICascaron 1.3).
- **Fecha:** 2026-12-06, de 14:57 a 15:30 (hora de Argentina).
- **Código:** repo UICascaron, rama `t1-4/linea-de-base-e02`. Se probó sobre `daf8b9a` (T1-3) y se cerró con el arreglo `6e72d93`.
- **Referencia:** E02 del 2026-10-26, en Lab-Documentos.Documentacion, `PROMPTs/Concepts/01-Framework-Concept/OUTPUTs/Ensayos/E02-Demo-Integracion/`.
- **Resultado:** **el recorrido pasa completo con el arreglo.** Sin él, la encuesta tomada sin red nunca se enviaba (ver [R-0003](../Reportes/R-0003-outbox-no-envia-con-consultas-precompiladas.md)).

## Entorno

> **Nota del traspaso al repo público (6/12/2026):** en esta bitácora y en los registros crudos del emulador, la IP del tailnet se reemplazó por el nombre del host (`i9dev`), por regla del PO: en pruebas internas se escribe el nombre del host, nunca su IP.

| | E02 (2026-10-26) | L-0001 (2026-12-06) |
|---|---|---|
| Emulador | `fc-android-emu-hpdev`, Android 13 API 33 x86_64, 540×1200 a 420 dpi | el mismo nombre, recreado con `crear-emu-hpdev.sh` y con turno `emu-slot` |
| WebView | 155.0.8059.43 | 155.0.8059.43, con `instalar-webview.sh` |
| APK | Debug android-x64 | Debug android-x64 `com.uicascaron.demo`, compilado en i9dev con la imagen `fc-demo-build:f327f6144f9b` |
| Receptor | por la IP de Tailscale de hpdev, HTTPS con la CA de demostración | por el tailnet, en i9dev (`i9dev:8099`), publicado sólo ahí y con la CA de demostración regenerada |
| Modo de ingreso | A3, sin OIDC | A3, sin OIDC, como E02. El realm se probó aparte (abajo) |

## Recorrido

| Paso | E02 | L-0001 | Evidencia |
|---|---|---|---|
| 1. Primer arranque: semilla | activa la semilla 1.0.0, Listo a t=36 169 ms, AlDia | activa la semilla `1.0.0+daf8b9a`, Listo a t=36 321 ms, AlDia | `logcat-1-v1-semilla.txt`, `captura-1-v1-semilla.png` |
| 2. Encuesta v1 con el receptor apagado | «Por enviar: 1»; encolada con v1 | «Por enviar: 1», «El servidor no responde»; `outbox: encolada 0bcf48c2… (encuesta-movilidad v1)` | `logcat-2-encuesta-v1-sin-red.txt`, `captura-2a-…`, `captura-4-encuesta-v1-registrada-sin-red.png` |
| 3. Se publican 1.1.0 y v2 y vuelve el receptor | — | publicado y firmado; el receptor contesta | — |
| 4. Arranque: envía el outbox y baja v2 | intento 2 → Enviada (HTTP 201, v1); 1.1.0 preparada, v2 guardada | **FALLA**: `ERROR sincronizador: InvalidCastException` en cada pasada; nada sale (R-0003) | `logcat-2-v1-baja-v2.txt` |
| 4 bis. Con el arreglo (`adb install -r`, conserva los datos) | — | `intento 1 → Enviada (HTTP 201)`; 1.1.0 preparada, v2 guardada | `logcat-2b-arreglado-envia-v1.txt`, `captura-2b-…` |
| 5. Arranque en frío: activa v2 antes de mostrar | activada 1.1.0 desde staging; la encuesta nueva usa v2 | `activada 1.1.0+daf8b9a (desde staging)`; «Se está tomando con la definición v2.» | `logcat-3-v2-activa.txt`, `captura-3b-encuesta-con-definicion-v2.png` |
| 6. Índice con firma inválida | Rechazado FirmaInvalida (keyId demo-2026); sigue 1.1.0 | `Rechazado FirmaInvalida — firma rechazada (keyId «demo-2026»)`; sigue 1.1.0 | `logcat-4-firma-invalida.txt`, `captura-4-firma-invalida.png` |
| 7. Contenido 1.2.0 sin Listo | se baja, se activa y vuelve a previous | se baja; se activa; «1 de 2 cargas sin Listo; se reintenta»; «rollback… queda como fallida; vuelve a previous 1.1.0» | `logcat-5-…` a `logcat-8-sin-listo-vuelve.txt`, `captura-8-sin-listo-vuelve.png` |
| Respuestas recibidas | aceptada con `versionDefinicion` 1 | 1 aceptada (`0bcf48c2…`, `versionDefinicion` 1), 0 en carta muerta, 0 reenvíos duplicados | `receptor-respuestas-final.json` (datos simulados) |

## OIDC: realm renombrado

Keycloak 26.7.5, la misma imagen que fija `keycloak.sh` (capas verificadas), corrió con turno y publicado sólo en el tailnet, en `i9dev:8443`. `keycloak.sh probar` dio:
- **Ingreso:** el ingreso con PKCE S256 redirige a `com.uicascaron.demo://callback` y el `state` coincide.
- **PKCE obligatorio:** el canje sin `code_verifier` da HTTP 400 `invalid_grant`.
- **Token:** con el verificador, el token trae `iss` del realm `fc-demo`, `aud` `fc-receptor` y `azp` `fc-demo-app`.

El recorrido con ingreso OIDC en el emulador no es parte de E02 y no se hizo.

## Diferencias que no son fallas

- **«Listo» llega antes desde el segundo arranque.** Es a t≈9,4–10 s, contra ~31 s en E02.
- **«Por enviar: 1» y «El servidor no responde» comparten la barra inferior.** Con esa barra, en 540×1200 quedan ~220 px de contenido visible y la confirmación de la encuesta registrada no se llega a ver. El dato está en el logcat. Es para mirar en el estilo móvil (§6.8), no es una regresión de esta fase.

## Fricciones de la casa (declaradas)

- **Los guiones publican en todas las interfaces.** El receptor y Keycloak se lanzaron con su `docker run`, pero publicados en una sola IP (ver [R-0004](../Reportes/R-0004-guiones-publican-en-todas-las-interfaces.md)).
- **Todo `docker run` con turno de INFRA** (turnos 652 a 660, en i9dev):
  - la compilación, la publicación y la firma corrieron dentro de la imagen con copias de `guion.sh` que no llaman a docker;
  - el adb del emulador corrió por ssh dentro de su contenedor.
