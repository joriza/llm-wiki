# WL-1088 — Qué es Jev AI y por qué todo el mundo habla de ello (return(GiS);)
![Thumbnail](https://i.ytimg.com/vi/D73kVkGCPiY/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-21-que-es-jev-ai-y-por-que-todo-el-mundo-habla-de-ello.md (YouTube D73kVkGCPiY, canal return(GiS);, 2026-09-21, es con subs automáticos, 20:33).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — nuevo paradigma de modelo de decisiones (no generador de texto) lanzado por TypeSafe.

## Qué es

Explicación con demos de **Jev**, el modelo de IA de TypeSafe presentado por Diogo Almeida (co-creador de RLHF y ChatGPT) en un tuit con 36 millones de visualizaciones: un modelo de **decisiones, no de texto**. La tesis: muchas veces no necesitas que la IA genere texto sino que decida — ¿es urgente?, ¿qué categoría?, ¿qué puntuación? — y para eso un LLM generalista es lento y caro. Jev responde en **menos de un segundo** (626 ms en la demo) y **no cobra por los tokens de salida**, rompiendo el esquema de precios habitual.

## Conceptos clave

- **Tres primitivos**: `null` (pregunta sí/no que devuelve la probabilidad del sí, p. ej. 0,99 de urgencia), `choice` (elige entre una lista definida por el usuario, con probabilidades por opción) y `score` (coloca el caso en una escala ordenada baja/media/alta, incluso entre niveles). Se pueden combinar en una misma llamada para producir expedientes estructurados (tipo de entorno + nivel de riesgo + flags sí/no).
- **Contrato nativo**: la interfaz no es chat sino un JSON con estado + preguntas tipadas; el modelo devuelve valores y probabilidades siempre dentro del espacio definido. El SDK y la API no son compatibles con el formato OpenAI; disponible en TypeSafe (lista de espera), Vercel, Netlify y OpenRouter.
- **Entrenamiento RLCD**: *reinforcement learning for calibrated decisions* — se premia acertar con la probabilidad justa (un 80% debe cumplirse 8 de cada 10 veces). No se publicó la receta exacta.
- **Comparativa en la demo**: frente a Claude Haiku (1.225 ms), GPT 5.4 Mini, Astra y Fable, Jev ganó en tiempo y en coste; los modelos con razonamiento tardan bastante más. Advertencia importante: respetar el formato no garantiza acierto semántico.
- **Demo jugando a Doom**: el modelo elige la acción (girar, disparar) según el estado del juego; Jev es fluido en tiempo real mientras los LLM con razonamiento dejan el juego congelado — ilustra el rol de «System 1» para decisiones rápidas.

## Relacionado

- Par directo con [[resumen-WL-1089-que-es-jev-typescript-ia]] — análisis crítico de la misma herramienta desde otra perspectiva (typesafe, humo de demos).
- Cruza con «Par con/cruza: modelos de decisión» y con el patrón de enrutado rápido en automatizaciones (llamadas de herramientas, triage de tickets).
