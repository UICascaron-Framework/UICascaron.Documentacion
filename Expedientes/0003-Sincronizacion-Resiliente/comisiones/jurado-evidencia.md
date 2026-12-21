# Jurado · lente «evidencia» · expediente 0003

> Lente: ¿la fuente sostiene la opción? Leí `README.md` §1 y §7 y `comisiones/refutador.md`. En el repositorio `UICascaron` abrí las líneas en las que se apoyan Q1 a Q4, Q7 y Q8, y abrí una página oficial para Q5. «Abierta» quiere decir que leí la fuente.

## 1. Votos

| Q | Voto | Clase | Por qué, desde la evidencia |
|---|---|---|---|
| Q1 | La propuesta: (a) en la primera versión, (c) como diseño | K3 | Abierta: `SesionDelUsuario.cs:17-20` guarda el refresh en memoria o sellado con Keystore + BiometricPrompt. Sin la persona, el worker no tiene token. (b) contradice la pieza A de ADR-0002. |
| Q2 | La propuesta: (b) | K2 | La base venía «no comprobada» (E21) y la abrí: `AlmacenDeFotos.cs`, `MarcarEnviada`, hace `File.Delete` cuando el receptor acepta la foto. Si el servidor pierde una foto ya aceptada, no hay con qué reponerla. |
| Q3 | La propuesta: (b) | K3 | Abierta: en `RecepcionDeRespuestas.cs`, `Situacion.Retirada` lleva a `CartaMuerta` con la fecha del servidor. La falla está probada; el remedio lo decide el producto. |
| Q4 | La propuesta (b), con una precisión | K2 (el umbral, K1) | Abierta: `Oidc.cs:130-134` calcula el vencimiento con la hora del teléfono, pero sólo cuando el emisor informa `refresh_expires_in`. El refutador no cita ninguna fuente sobre la precisión del encabezado `Date` `[SIN VERIFICAR]`: el umbral del aviso se mide. |
| Q5 | Variante de (c): (c) más un vigía de «sin avance» en la escritura del cuerpo, con cifras medidas | K2 (cifras K1) | La página oficial de `AndroidMessageHandler.ReadTimeout` dice «This timeout applies to native input-stream reads, not to the total request duration» (https://learn.microsoft.com/en-us/dotnet/api/xamarin.android.net.androidmessagehandler.readtimeout, abierta, net-android-34 a 37). Cubre la lectura de la respuesta, no la subida del cuerpo del PUT, que es donde se corta una foto. Si la escritura sin avance tiene un tope nativo `[SIN VERIFICAR]`. |
| Q6 | La propuesta: B2 ya; B4 sólo después de E3 | K2 | La nota de los 15 s de DNS es oficial, pero habla de `WebException`, que es de .NET Framework. Hasta medirlo, B4 no tiene base. |
| Q7 | La propuesta: (b) | K3 | Abierta: `SincronizadorDelOutbox.cs:155-157` filtra las filas por `PuedeEnviarFilaDe(f.Dueno)`. A10 propone menos de lo que el código ya hace. |
| Q8 | La propuesta: (b), y (c) al PO, con una condición | K2 (b), K3 (c) | Abierta: `SesionDelUsuario.cs:284-286` pierde la sesión con el mensaje. Ninguna fuente muestra quién dispara la notificación con la app muerta: haría falta un trabajo con condición de red y sin credencial, que App Standby limita a «about once a day» (B19, no comprobada). |

## 2. Puntaje: 4 de 5

Las fallas mayores (Q1, Q2, Q3 y Q7) están comprobadas en el código, y la única base que venía sin comprobar (E21) se confirmó. Bajan el puntaje tres cosas: Q5 y Q6 siguen apoyadas en `[SIN VERIFICAR]`; los remedios de Q4 y Q8 no citan fuente; y la mayoría de las filas de Collect y CommCare (A1–A3, A6–A9) quedan como «no comprobada».

## 3. Preguntas para el PO

1. **Autoría o envío con la app cerrada (sale de Q1 a).** En la primera versión, el envío con la app cerrada sólo existe en modo `Dispositivo`, y en ese modo el servidor no sabe quién encuestó (§2.1). ¿Alguna app acepta perder la autoría a cambio del envío en segundo plano? Propuesta: no en RelevamientoVial; en Trayecto, que lo diga el PO. Sin respuesta por defecto.
