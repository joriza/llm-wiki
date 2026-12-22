# WL-1235 — La IA que sustituye a tu jefe, no a ti ¿funciona? (Joaquín Ruiz — IA para Desarrolladores)
![Thumbnail](https://i.ytimg.com/vi/fSmJYsyz6kU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-12-la-ia-que-sustituye-a-tu-jefe-no-a-ti-funciona.md (YouTube fSmJYsyz6kU, canal Joaquín Ruiz — IA para Desarrolladores, 2026-09-12, es-ES con subs manuales, 18:14).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — análisis de si la capa ejecutiva (decisiones, no tareas) es automatizable, con datos de despidos por IA.

## Qué es

Review práctica de **Open Executive**, un proyecto open source presentado en Hacker News como «equipo directivo virtual»: 8 agentes (CEO, CFO, CPO, COO, CMO, general counsel, communications) que **no escriben código ni abren tickets — preparan decisiones**. El video prueba si una IA puede asumir el rol de la dirección en lugar del de las tareas del empleado, invirtiendo la narrativa habitual.

## Conceptos clave

- **Arquitectura**: un orquestador recibe el mensaje y con tool use llama a especialistas en paralelo; cada uno recupera contexto de una base de conocimiento tipo MBA precargada en **ChromaDB** más los documentos de la empresa en una colección separada; todo vuelve al orquestador que sintetiza una única respuesta con una sola voz.
- **Evals como termómetro de seriedad**: 29 escenarios que cubren los 8 dominios, puntuados por un LLM-juez en 5 dimensiones (coherencia de la persona, precisión de dominio, uso del contexto de empresa, calidad del enrutado, accionabilidad). La CI tumba el PR si la media baja de 3.5/5 o si cualquier dimensión cae más del 10% — un «CEO sintético con tests de regresión».
- **Calidad ≠ modelo, calidad = especificación**: el veredicto depende de cómo de bien esté especificado el problema; tesis del spec-driven development (del libro del canal). Las pruebas se diseñan dejando datos fuera a propósito para ver si el sistema detecta el hueco o lo rellena por su cuenta — el fallo más caro cuando se delega una decisión real.
- **Resultados observados**: detecta prioridades declaradas en el alta y las usa contra el usuario (rechaza triplicar el precio de un libro porque choca con la prioridad de alcance); niega datos que no tiene en lugar de inventarlos (exige horas reales antes de un análisis de retorno por actividad); propone segmentar en vez de sustituir y recomienda medir antes de decidir. Límite: entrega el veredicto sin el acta — la discusión entre especialistas (finanzas vs producto) queda oculta.
- **Contexto de mercado (Challenger, Grey & Christmas, julio 2026)**: la IA fue el motivo más citado en despidos en EE.UU. por 5º mes consecutivo (~11.000 recortes, ⅓ del mes); en 2026 acumula >112.000 (¼ del total) frente a 54.000 en todo 2025. Cifras autodeclaradas por las empresas sin verificación; analistas advierten que la IA se usa como motivo cómodo para recortes que se habrían hecho igual.
- **Tesis de fondo**: la capa ejecutiva trabaja con documentos, señales, reuniones y decisiones — exactamente el material que estos sistemas manejan mejor; es más automatizable que muchos trabajos manuales.

## Relacionado

- Par con las fuentes del tramo sobre IA y trabajo ([[resumen-WL-1237-si-ia-fuese-persona]] de Maxi Fontán, mismo entorno de fechas): ahí el humor de usarla para tareas triviales, aquí la prueba seria de delegar decisiones.
- Cruza con el eje de agentes/orquestación del dominio agentes-de-codigo y con las fuentes de despidos por IA del backlog.
- El patrón orquestador+especialistas con RAG por dominio es el mismo diseño discutido en los resúmenes de arquitecturas de agentes de la wiki.
