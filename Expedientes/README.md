# Expedientes

Los expedientes nuevos del framework van en esta carpeta, numerados.

## Nuevos

| Expediente | Qué | Estado |
|---|---|---|
| [0002](0002-Publicacion-Del-Framework.md) | Publicación del framework y sus PoC: pedido del PO, barrido de la fase 1039, su respuesta y la publicación (fase 1045) | cerrado el 2026-12-06 |
| [0003](0003-Sincronizacion-Resiliente/README.md) | Sincronización resiliente, tramo 1: cómo sincronizan los instrumentos de relevamiento, la red en el teléfono y el paquete completo; informe, propuesta, respuestas del PO, ADR-0004 aceptado, prueba medida e impacto en las apps | abierto: falta en la prueba medida el paso de wifi a datos con un envío en curso |
| [0004](0004-Configuracion-Remota-Y-Equipos/README.md) | Configuración remota con bloqueo y gestión de equipos (tramo 2): configuración en dos capas, perfiles por etiqueta, lo que reporta el equipo, credencial del teléfono, salida del equipo y plan de trabajo; informe, propuesta y ADR-0005 en borrador; el PO contestó todo el 2026-12-23. [Panel y eventos](0004-Configuracion-Remota-Y-Equipos/Panel-Y-Eventos/README.md): el panel gobierna la configuración del equipo y ve sus eventos, con su propuesta | abierto: espera las respuestas del PO a las preguntas y confirmaciones de Panel y eventos |

El 0001 es el heredado de Lab-Documentos (abajo).

## Heredados de Lab-Documentos

Lo que se hizo mientras el framework era Framework-Concept queda donde está: en `hdcm-dev/Lab-Documentos.Documentacion`, carpeta `PROMPTs/Concepts/01-Framework-Concept/`. No se mueve. Este índice lo apunta.

| Qué | Dónde, dentro de esa carpeta |
|---|---|
| Prompts 01 a 05 del PO (crear el concepto, flujo de autenticación, pruebas de iOS, coherencia y reedición, correr la aplicación) | `01-Crear-Framework-Concept.md` a `05-Correr-Aplicacion.md` |
| Expediente 0001, framework MAUI autoactualizable | `OUTPUTs/Expedientes/0001-Framework-Concept-Maui-Autoactualizable/` |
| Ensayos E01 a E05 (WASM descargado en el WebView, integración de la demo, red y autenticación, arranque superpuesto, ingreso en el contenido) | `OUTPUTs/Ensayos/` |
| Bitácoras (registro, núcleos, cohesión, verificación de la guía, investigación, relevamientos) | `OUTPUTs/Bitacoras/` |

El índice temático de la guía está en el mismo repo: `ia-db/indexes/13_Framework-Concept.md`.

Dos ramas de Lab-Documentos quedaron sin fusionar: `fc/e04-arranque-superpuesto` y `fc/e04-semilla-apk`. Son ensayos sobre el tiempo de arranque y se retoman si se vuelve sobre esa decisión.
