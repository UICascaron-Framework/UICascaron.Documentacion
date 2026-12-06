# Entrega de UICascaron.Documentacion

## 1. Cierre de los pull request

- **Delegación:** el agente que abre un PR en este repo lo conforma y lo fusiona por sí mismo, según `IA/IA.Knowledge.Base/Knowledges/Knowledge-Conformacion-Pull-Request-Automatico.md` (regla del PO del 25/10/2026: «siempre para conformar los pr sigue …Knowledge-Conformacion-Pull-Request-Automatico.md»).
- **Decidió:** el PO (Fernando Rafael Filipuzzi), el 6/12/2026 a las 18:19, al pedir rehacer este repo: «… lo repasas para que no queden datos sencibles como venis haciendo y haces el PR completo …».
- **Techo de espera de la guarda:** 30 minutos. **Intervalo de relectura:** 20 segundos.
- **Excepción:** si hay un cuestionamiento particular sobre la unidad, se para y se hace manual (reservas de §3.4 de la guía).
- **Controles:** la CI «Verificar» (enlaces relativos de los `.md`) corre en un runner de GitHub (`ubuntu-24.04`) con `contents: read`. Este repo es público: nunca va en el runner propio de la organización.

## 2. Qué no se publica acá

Rige el criterio del PO del 6/12/2026: se quita sólo lo peligroso que no sirve para volver (secretos, acceso a infraestructura viva, datos de terceros, lo comercial de terceros). En pruebas internas por la red local o la VPN se escribe el nombre del host (i9dev, hpdev…), nunca su IP.
