# Modelos de decisión (System 1): JEV, LAYA y la división System 1/System 2

- **Tipo**: página de concepto (transversal: frontera-industria-ia).
- **Creada**: 2026-12-19 (consolidación tramo 114).

## La idea

Una categoría nueva de modelos que no escriben texto: deciden entre opciones cerradas con probabilidad calibrada, en una pasada y a costo casi nulo. La wiki la sigue desde su lanzamiento hasta su puesta en producción:

- **JEV** (TypeSafe): 3 primitivos (null con probabilidad, choice, score), <1 s, salida gratis; entrenado con RLCD; demo jugando Doom en tiempo real ([[resumen-WL-1088-que-es-jev-ai]]). El contra-punto argentino: «un clasificador con otro nombre» — la «0% alucinaciones» es garantía sintáctica, no semántica; valor real donde hoy forzamos a un chatbot a ser determinístico ([[resumen-WL-1089-que-es-jev-typescript-ia]]).
- La categoría se amplia: Gemini Decision 1, Perplexity Decider, Celeris, Liquid; calibración para umbrales (98,3% spam con franja dudosa de 4,6% a humano); lección «97% por respuesta ≠ 97% por tarea» ([[resumen-WL-1146-modelos-de-decision-chris-tech]]). JEV (cloud, ~400× más barato) vs LAYA (open source, 322M parámetros, local, 32 ms): sin afinar ambos aciertan casi al azar ([[resumen-WL-1241-jev-laya-clasificacion]]).
- En producción agéntica: JEV como «System One» en Kubernetes (escalado por voz, diagnóstico de logs a 99% en ~547 ms que dispara acciones) ([[resumen-WL-1262-jev-system-one-kubernetes]]) y el Group Router de Hermes 0.23 con DeepSeek sin reasoning como el mismo patrón ([[resumen-WL-1263-hermes-0-23-equipo-agentes]]).
- El origen cognitivo: Kahneman — Sistema 1 (rápido, automático, terreno del sesgo) vs Sistema 2 (lento, deliberativo) ([[resumen-WL-1271-kahneman-pensar-rapido-despacio]]), con el IQ como «complejidad de mundo que manejas con comodidad» como metáfora de escalones ([[resumen-WL-1264-iq-70-vs-160]]).

## Cruces

- Encajan delante del LLM como sistema rápido: la arquitectura del agente reparte trabajo — [[arneses-de-agentes]], [[servidores-mcp]].
- El costo de decisión como variable económica: puente con [[routing-por-coste]] y [[inferencia-local]].
- Los sesgos del Sistema 1 humano como terreno de manipulación: [[atencion-secuestrada]], [[sesgos-de-decision]].
