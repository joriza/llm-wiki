# WL-1181 — Llevé código generado por IA a PRODUCCIÓN (hdeleon.net)
![Thumbnail](https://i.ytimg.com/vi/b15ferbj7KI/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-14-lleve-codigo-generado-por-ia-a-produccion.md (YouTube b15ferbj7KI, canal hdeleon.net, 2026-09-14, ES con subs automáticos, 11:39).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — flujo real de código generado con agentes (Codex) pasado a producción con diseño de software.

## Qué es

Héctor de León muestra el paso de una **prueba de concepto hecha con IA a código de producción real**: un clasificador de documentos (INE/credencial mexicana, pasaporte estadounidense o venezolano, desconocido) que antes le costaba 25–30 centavos de dólar por llamada con un proveedor comercial, y que reconstruyó él mismo con la API de OpenAI por ~2 centavos. La tesis: el código espagueti generado por IA se puede producción si se le impone una **arquitectura con contratos**.

## Conceptos clave

- **Del prototipo a la interfaz**: pedirle al modelo que limpie el código muerto, lo organice por archivos y pasos, y reducir todo a un método `evaluar` detrás de una **interface** (contrato con DTO de entrada: ruta temporal de la imagen, tipo de imagen, nombre de archivo; y DTO de salida: validez, tipo de documento, nombre extraído, porcentaje de confianza y razón). La interfaz permite cambiar de proveedor o pasar a modelo local sin tocar el llamador (inyección de dependencias).
- **Determinismo por esquema**: en vez de recibir texto libre, exigir al API una respuesta en **JSON Schema** («quiero la respuesta de esta forma»), lo que reduce el indeterminismo de la salida del prompt.
- **Plantillas como contexto**: se envían al modelo las plantillas oficiales de cada documento gubernamental junto con la imagen del usuario y un prompt pulido a prueba y error; clasificar es comparar contra plantillas, no OCR clásico.
- **Elección de modelo por costo**: para esta tarea basta un modelo barato (GPT «o mini»); no tiene sentido mandar un modelo caro. La prueba de concepto primero valida viabilidad y costo (~2¢ vs 25–30¢ del proveedor: 10x+ de ahorro).
- **Datos confidenciales**: aviso de privacidad con abogado (no generado con ChatGPT), y **no mandar la foto del rostro** si no se necesita — recortarla de la credencial antes de enviarla al tercero.
- **Conclusión del autor**: saber diseño/arquitectura de software es lo que permite «domar» el código de IA — darle estructura, guía y contratos, aun cuando no se entienda el 100% del código generado.

## Relacionado

- Dominio agentes-de-codigo de la wiki: el flujo prototipo→interfaz→producción complementa las fuentes de agentes de código con el ángulo de arquitectura defensiva.
- Par temático con fuentes de ia-uso-practico sobre costos de API y elección de modelo por tarea (modelo barato para tareas simples).
