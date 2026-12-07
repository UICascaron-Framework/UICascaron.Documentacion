# R-0003 · Con consultas precompiladas, el outbox no envía nada

- **Lo abrió:** la línea de base con E02 (tarea 81, fase 534, T1-4), no un ejemplo.
- **Versión:** repo UICascaron, rama `t1-4/linea-de-base-e02` sobre `daf8b9a`; todavía no hay paquetes. Ya estaba en `main` (`bc47498`).
- **Estado:** arreglado en `6e72d93`, en el PR de la T1-4. Se cierra cuando salga la primera versión de los paquetes que lo incluya.

## Caso

Es el recorrido de E02 en el emulador `fc-android-emu-hpdev` (Android 13, WebView 155.0.8059.43) con el APK de Debug android-x64:
1. Con el receptor apagado, se toma una encuesta y queda «Por enviar: 1».
2. Se publican el contenido 1.1.0 y la definición v2, y vuelve el receptor.
3. Se arranca la app en frío.

## Esperado

Como en E02 (2026-10-26), la encuesta pendiente sale con HTTP 201 y el receptor la acepta con `versionDefinicion` 1.

## Observado

En cada pasada, el sincronizador falla antes de enviar, y el receptor no recibe ningún `POST /respuestas`:

```text
I/FC: outbox: volvió el servidor; se envía lo pendiente
I/FC: ERROR sincronizador: InvalidCastException: Specified cast is not valid.
```

## Causa

- Desde `307a9f1` (2/11, «iOS sin intérprete…»), `scripts/modelo-compilado.sh` genera consultas precompiladas (`--precompile-queries --nativeaot`).
- El materializador de `ListarOutboxSinEnviarAsync` castea el conversor de `FilaDeOutbox.Estado` a `EnumToNumberConverter<EstadoDeFila, int>`. Ése es el tipo que elige `HasConversion<int>()` en el modelo de diseño.
- Pero el modelo compilado emite ese conversor como `new ValueConverter<EstadoDeFila, int>(…)`. Con la primera fila leída, el cast falla.
- Sin filas no falla, así que el primer arranque y la toma de la encuesta se ven bien.
- Las suites no corren el cascarón (MAUI), y por eso ninguna prueba lo vio.

E02 es anterior a `307a9f1`. El renombre de la T1-3 no cambió nada de esto: la asociación de cada `InterceptsLocation` con su método es idéntica en `bc47498`, `f4de931` y `6a515d3`.

## Arreglo (`6e72d93`)

- `ContextoDelCascaron` declara el conversor explícito, del tipo base: `HasConversion(new ValueConverter<EstadoDeFila, int>(v => (int)v, v => (EstadoDeFila)v))`. Así, el tipo que castea la consulta es el mismo que crea el modelo compilado.
- `Data/Compilado/` se regeneró con `scripts/modelo-compilado.sh`.
- **Prueba nueva en Gate.Tests:** `ModeloCompiladoTests.Cada_conversor_que_castean_las_consultas_precompiladas_es_el_del_modelo_compilado`. Lee los dos textos generados y exige que cada conversor casteado se cree con `converter: new <tipo>(`. Dio rojo con el modelo anterior y verde con el regenerado.
- **Verificado en el emulador** con `adb install -r`, que conserva los datos: la encuesta v1 pendiente salió con HTTP 201 y el receptor la aceptó con `versionDefinicion` 1, ya publicada la v2.

## Lo que queda

Las consultas precompiladas sólo se ejercitan en el dispositivo.
- **Hecho en la T1-5 (PR #6 de UICascaron):** la autoprueba de datos del cascarón (`Data/AutopruebaDeDatos.cs`, `guion.sh autoprueba`). Llama en el teléfono a cada método de lectura de `IDb` y exige filas. `AutopruebaDeDatosTests` vigila que no quede afuera ninguno.
- **Primera corrida (L-0002):** encontró otra falla de la misma familia, [R-0005](R-0005-consulta-precompilada-con-null.md).
