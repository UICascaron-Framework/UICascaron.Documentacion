# Reportes

Cada fricción que un ejemplo encuentra con el framework se escribe acá, con su ID y el caso que la muestra. Las fricciones del método van a IA.CDD.Documentacion, no acá.

## Ciclo

1. El reporte se escribe en esta carpeta, con el caso que lo muestra.
2. El arreglo se hace en el repo UICascaron, con una prueba que falla antes y pasa después. No se parcha en el ejemplo.
3. Se prueba en el ejemplo con el feed local, antes de publicar.
4. Se publica una versión nueva de los paquetes, y el ejemplo sube su versión fija en un PR propio.
5. El reporte se cierra con la versión que lo resolvió.

Si el arreglo frena al ejemplo, la parcela espera o se cambia por otra. Un rodeo en el ejemplo se admite sólo declarado, con su reporte abierto y la condición para quitarlo.

Los consumidores que no son ejemplos, como el Infra Dashboard, reportan por el mismo circuito.

## Nombre de cada reporte

`R-NNNN-<tema-corto>.md`, con el ejemplo o consumidor que lo abrió, la versión de los paquetes, el caso, lo esperado y lo observado, y, al cerrar, la versión que lo resolvió.
