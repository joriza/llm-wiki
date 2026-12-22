# WL-915 — Aprende a crear aplicaciones con DeepSeek y técnicas con LLMs confrontadas (NullSafe Architect)
![Thumbnail](https://i.ytimg.com/vi/40rc2-QBQ5g/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2025-02-17-aprende-a-crear-aplicaciones-con-deepseek-y-tecnicas-con-llms-confrontadas.md (YouTube 40rc2-QBQ5g, canal NullSafe Architect, 2025-02-17, ES con subs automáticos, 29:42).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — tutorial técnico: uso local de DeepSeek R1 destilado con Cortex/Ollama-style tooling y tres patrones de arquitectura con LLMs confrontados.

## Qué es

Tutorial del videoblog «informática corporativa»: desplegar en local el modelo **DeepSeek R1 destilado** (sobre Qwen y Llama) con **Cortex** en Docker **solo CPU** y enchufarlo al agente SQL creado en videos anteriores, corrigiendo el fallo que tenía con el modelo previo. Incluye un apartado de opinión sobre la ola mediática de DeepSeek y cierra con **tres técnicas de LLMs confrontados** para construir asistentes y chatbots más fiables.

## Conceptos clave

- **DeepSeek destilado**: los modelos disponibles localmente no son el DeepSeek original sino destilaciones sobre modelos open source (Qwen 14b —el que funciona aquí—, Llama; el 32b no llegó a probarse y el 70b tiraba la máquina). Cada LLM «tiene carácter»: hay que conocerlo para afinar el prompting; no se sustituye uno por otro sin más.
- **Comportamiento reasoning**: el modelo es «verboso» — antes de responder, despliega todo el proceso en un bloque `<think>`. Pros: trazabilidad del razonamiento; contras: mucho más lento y, sobre todo, el razonamiento exhibido **no garantiza consistencia** (el resultado puede no haberse derivado realmente de ese razonamiento). El script del agente hay que retocarlo: limpiar el bloque de razonamiento antes de scrapear el SQL de la respuesta.
- **Stack del demo**: repositorio del canal (`chatbot-sample`), Cortex en contenedor Docker sin GPU, modelo `deepseek-r1-distil-qwen-14b`, entorno virtual Python, agente que decide si la pregunta se resuelve con una consulta a la base de datos o responde directamente. Prueba destacada: preguntar por «la facturación de Repsol» cuando la BD es de otra empresa → el modelo razona y responde correctamente que no puede generar la consulta (control de alucinación que el modelo anterior fallaba).
- **Opinión sobre la polémica DeepSeek**: defende el pensamiento crítico frente al poder mediático corporativo. En local no hay espionaje; en la app, el riesgo es comparable al de usar TikTok, y a los no-ciudadanos de EE. UU. ya les «espían» igual las redes estadounidenses. Los perjudicados son los líderes anteriores (OpenAI pierde el monopolio; EE. UU. fracasa pese a las sanciones de chips); para el resto es positivo: modelo open source que funciona bien con muchos menos recursos.
- **Tres técnicas con LLMs confrontados**: (1) **Verificación por consenso** — lanzar la petición en paralelo a varios LLMs (con contextos distintos) y quedarse con la mejor respuesta: rápido para el usuario pero exige más recursos; (2) **Detección de anomalías** — un segundo LLM audita la respuesta del primero («¿no menciona a la competencia, verdad?») antes de entregarla; los modelos pueden ser distintos y especializados; (3) **Generación y adición iterativa** — pasar la salida de un LLM a otro que sintetiza/filtra, mejorando la salida en serie a costa de latencia. Combinadas con RAG y el patrón de agente ya visto, bastan para construir aplicaciones serias sobre LLMs.

## Relacionado

- Serie LLM del canal: prompting, RAG y agentes (videos previos del mismo autor) — este video añade la capa de validación multi-LLM.
- Cruza con la línea de IA local de la wiki (modelos en local, CPU vs GPU, coste/privacidad): mismo eje que [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]] (RAG con agentes, Ollama local), aunque aquí el foco es el patrón de confrontación de respuestas.
- El apartado de opinión conecta con el eje crítico-tecnologico (propaganda corporativa y pensamiento crítico frente a la narrativa sobre DeepSeek).
