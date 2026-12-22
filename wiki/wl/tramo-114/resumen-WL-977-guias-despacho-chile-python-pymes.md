# WL-977 — Chile cambia las guías de despacho en noviembre: la app de Python que las PYMEs van a pagar (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/ePp-OJJOQfI/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-14-chile-cambia-las-guias-de-despacho-en-noviembre-la-app-de-python-que-las-pymes-v.md (YouTube ePp-OJJOQfI, canal Código Espinoza - Automatiza tu Vida, 2026-09-14, ES con subs automáticos, 05:26).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/** — app Python para nicho regulatorio (validación de datos tributarios), venta a pymes.

## Qué es

Análisis de un nicho de desarrollo freelance a partir de un cambio normativo real: la **resolución exenta 154 del SII de Chile**, vigente desde el 1 de noviembre de 2026, agrega 3 campos nuevos en la sección de transporte de la guía de despacho electrónica (patente del vehículo o remolque, fecha y hora de salida, fecha de llegada) y endurece a obligatorios otros 5 (patente, RUT y nombre del chofer, RUT del transportista, dirección de destino). Si falta un solo campo, el documento queda mal emitido y la empresa asume la multa.

## El problema de negocio

- Flujo típico en pymes (distribuidoras, ferreterías, transporte de carga): alguien anota el despacho en Excel y otra persona, horas después, transcribe cada campo a mano en el portal del SII. Nadie valida los datos antes — un RUT con dígito verificador mal calculado o una patente fuera de formato puede aceptarse igual, y el error se paga en fiscalización.
- Los proveedores de facturación grandes incorporarán los campos con validación, pero la mayoría de las pymes con sistemas simples o planillas propias no tiene equipo que siga cada cambio normativo. La fecha no se mueve por ellas.

## La aplicación (Python)

- Formulario simple para que alguien de bodega llene una guía en menos de un minuto: el RUT valida el dígito verificador al escribir, la patente valida formato antes de avanzar, captura los campos nuevos (salida/llegada), y guarda choferes y destinos frecuentes para rellenar en dos clics.
- Resultado: guía completa en ~20 segundos sin errores de formato, contra varios minutos de transcripción manual con riesgo de multa.
- **Límite explícito**: la app no firma el documento tributario (eso es del sistema certificado del cliente); solo captura y valida datos antes. No reemplaza el sistema de facturación — se conecta con él (exporta archivo o envía por API según el proveedor), deja historial local y un reporte diario de despachos pendientes.

## Lección de venta

El encargo se vende con un mensaje de tres líneas: la norma cambia en fecha fija, el sistema actual no la cubrirá a tiempo, y este formulario resuelve exactamente esos campos con validación. El precio se cobra por etapas (captura/validación primero; integración con el sistema de facturación después, que cuesta más por depender del proveedor). La fecha límite es un argumento real de una resolución oficial, no forzado. Tesis del canal: «este es uno de los nichos donde Python se cobra bien y casi nadie compite».

## Relacionado

- Dominio python-practico/ de la wiki (apps de utilidad, automatización de procesos).
- Par con fuentes de automatización de tareas administrativas; cruza con estafas-y-consumidor solo tangencialmente (multas por errores de emisión).
