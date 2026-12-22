# WL-1089 — ¿Qué joraca es Jev? El TypeScript de la IA (Dos Dager)
![Thumbnail](https://i.ytimg.com/vi/EejD_ojLYzc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-21-que-joraca-es-jev-el-typescript-de-la-ia.md (YouTube EejD_ojLYzc, canal Dos Dager, 2026-09-21, es (argentino) con subs automáticos, 17:26).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — desmontaje crítico-técnico de Jev (TypeSafe): «un clasificador con otro nombre», con análisis de qué aporta de verdad.

## Qué es

Take crítico en clave de humor sobre **Jev**, el modelo de decisiones de TypeSafe presentado por Diego Almeida (co-creador de RLHF y ChatGPT). La lectura del canal: en esencia es un **clasificador genérico** que acepta input en lenguaje natural y devuelve salida estructurada nativa, y su valor real no es «reemplazar al LLM» sino llenar el hueco donde hoy obligamos a un chatbot a comportarse como un programa determinístico.

## Conceptos clave

- **El problema que ataca**: los LLM están optimizados por RLHF para ser chatbots, así que son malos en lo que la automatización exige — respuestas estructuradas consistentes y no «flashear». Forzar structured output por API suele requerir try/catch, JSONs rotos y llamadas repetidas; prompt engineering masivo (montones de `.md` y tools) para «meter al LLM en la cerradura». Es usar un cuchillo como destornillador.
- **Primitivos**: `choice` (elige entre opciones dadas, con probabilidades), `score` (probabilidad de que algo sea una categoría) y `null` (pregunta binaria que devuelve un valor continuo 0–1, no un booleano). Solo texto, sin entrada multimodal.
- **La «0% alucinaciones» es falopa de marketing**: lo único garantizado es que el output es **sintácticamente** válido dentro del espacio de tipos definido — imposible que devuelva una respuesta fuera de las opciones; pero **semánticamente puede estar tan equivocado como cualquier modelo** (p. ej. dar 80% de scam a un correo legítimo). La analogía «TypeScript de la IA» refiere a esa garantía de tipos, no de verdad.
- **Tool use y límites**: el modelo clasificaría qué herramienta consultar (ir a buscar el dato a la fuente y poder citarla) en vez de inventarse la respuesta; no se reveló la arquitectura, ni si califica como LLM con otra arquitectura.
- **Analogía System 1 / System 2** (Kahneman, *Pensar rápido, pensar despacio*): Jev sería el sistema rápido intuitivo que enruta o clasifica; el LLM queda como el sistema lento para lo demás. Ejemplo: en un call center, clasificar si el usuario está frustrado y rutear a ventas/soporte.
- **Detección de humo**: varias demos virales («hice un motor de juegos con Jev») resultan ser categorías predefinidas + «apretá WASD cuando te lo diga»; el canal advierte escepticismo mientras exista la waitlist y no haya pruebas.

## Relacionado

- Par directo con [[resumen-WL-1088-que-es-jev-ai]] — la misma herramienta: demo entusiasta (return(GiS)) vs. análisis escéptico (Dos Dager); lectura complementaria para decidir qué es señal y qué es marketing.
- Cruza con el eje «automatización con IA sin human in the loop» y con el patrón structured output de cualquier API de LLM.
