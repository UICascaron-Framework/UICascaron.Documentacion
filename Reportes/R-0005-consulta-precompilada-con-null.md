# R-0005 · Con consultas precompiladas, una rama por un parámetro nulo filtra todo

- **Lo abrió:** la autoprueba de datos de la PoC mínima (tarea 81, fase 535, T1-5), no un ejemplo.
- **Versión:** repo UICascaron, PR #6 (rama `corte/framework-ejemplo`); todavía no hay paquetes. El código venía de antes (`ListarDefinicionesAsync`).
- **Estado:** arreglado en el commit «Corte 7b/8» del PR #6. Se cierra cuando salga la primera versión de los paquetes que lo incluya.

## Caso

En el emulador `fc-android-emu-hpdev`, con la semilla de la PoC (una definición, `poc-formulario` v1) ya guardada en la base del cascarón, se arranca con `--ez fc_autoprueba true` ([L-0002](../Bitacoras/L-0002-poc-minima.md), paso 4).

## Esperado

`ListarDefinicionesAsync(null)` devuelve todas las definiciones guardadas (una).

## Observado

```text
I/FC: autoprueba: ListarDefinicionesAsync FALLA: 0 filas (sin filas no se materializa nada)
I/FC: autoprueba: ObtenerDefinicionAsync FALLA: 0 filas (sin filas no se materializa nada)
```

La definición sí estaba: el formulario se dibujó con ella, porque esa ruta llama a `ListarDefinicionesAsync(encuestaId)` con un id. La pantalla de diagnóstico, que llama con null, mostraba 0 definiciones.

## Causa

- `DbSqlite.ListarDefinicionesAsync` filtraba con `.Where(d => deEncuesta == null || d.EncuestaId == deEncuesta)`.
- Con `--precompile-queries`, EF genera una variante del SQL por cada combinación de nulos de los parámetros. La variante con `deEncuesta` nulo quedó como `WHERE 0`, un filtro siempre falso, cuando tenía que ir sin filtro. Se ve en `Data/Compilado/DbSqlite.EFInterceptors.ContextoDelCascaron.cs`: `if (parameters["deEncuesta"] == null) result = relationalCommandTemplate;`, cuyo SQL es `… WHERE 0 …`.
- Sin precompilar, la misma consulta es correcta. Por eso ninguna suite lo veía: las suites no corren el cascarón.
- Es la misma familia que [R-0003](R-0003-outbox-no-envia-con-consultas-precompiladas.md): lo que cambia con la precompilación sólo se ve en el dispositivo.

## Arreglo

- **`DbSqlite.ListarDefinicionesAsync` usa dos consultas:** con null, sin filtro; con un id, por id. El parámetro opcional se resuelve fuera de la expresión. El modelo compilado se regeneró con `scripts/modelo-compilado.sh`.
- **Prueba nueva en Gate.Tests:** `ModeloCompiladoTests.Ninguna_consulta_ramifica_por_un_parametro_nulo_dentro_de_la_expresion`. Lee `DbSqlite.cs` y rechaza `param == null || …` dentro de una expresión de consulta. Dio rojo con el código anterior y verde con el nuevo.
- **La autoprueba prueba las dos ramas** de `ListarDefinicionesAsync`, con null y con un id.
- **Verificado en el emulador** con `adb install -r`: «autoprueba: OK (10 de 10 métodos de lectura con filas)».

No se buscó `WHERE 0` en el texto generado, porque también aparece en variantes correctas: comparar una columna no nula con un parámetro nulo no coincide nunca, y eso está bien.

## Lo que queda

Cualquier método nuevo de `IDb` con un parámetro opcional tiene que resolverlo fuera de la expresión. La prueba de Gate lo vigila para `DbSqlite.cs`, y la autoprueba, en el teléfono, para cada lectura (`AutopruebaDeDatosTests`).
