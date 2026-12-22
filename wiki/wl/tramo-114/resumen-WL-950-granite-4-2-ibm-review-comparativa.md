# WL-950 — Granite 4.2: ¿Vale la pena este Nuevo Modelo de IBM? Review y COMPARATIVA (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/CuvIvOnhUjc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-28-granite-4-2-vale-la-pena-este-nuevo-modelo-de-ibm-review-y-comparativa.md (YouTube CuvIvOnhUjc, canal Nichonauta, 2026-08-28, es con subs automáticos, 10:13).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — review de un LLM abierto ejecutado en local (llama.cpp/GGUF) con comparativa de benchmarks prácticos y consumo de memoria.

## Qué es

Review de **Granite 4.2** de IBM, la nueva colección de modelos abiertos en tamaños 30B/8B/3B. El video prueba el 3B (versión Q6_K en GGUF, ~3,01 GB) en llama.cpp contra la competencia de su misma liga de pesos: **Gemma 4E 2B/4B** y **Qwen 3.5 2B/4B**, midiendo velocidad, consumo de memoria y calidad de salida en la misma consulta (generar una landing page HTML5 en un solo archivo).

## Conceptos clave

- **Ficha del modelo**: texto a texto (sin visión ni multimodalidad), ~12 idiomas soportados (vs 140+ de Gemma y 200+ de Qwen), 128K tokens de contexto nativo (expandible a 512K con pérdida de calidad), licencia **Apache 2.0**, preparado para razonamiento, código, tool calling y flujos agénticos como chat (no modelo base).
- **El «más parámetros» no implica más memoria ni mejor resultado**: Granite 4.2 3B consume **7,7 GB** (con contexto reducido a la mitad, 64K) y no cabe en la GPU usada; Gemma 4E 2B, más pequeño en parámetros pero con visión, MTP y 131K de contexto, consume **3,6 GB** y genera ~169 tok/s contra ~85 tok/s de Granite (el doble de velocidad).
- **MTP y MoE como ventajas de la competencia**: los partes extra de Gemma/Qwen (expertos que se activan solo cuando se requieren) hacen que modelos «más grandes» en papeles cuesten menos en memoria — lección clave para elegir modelos locales.
- **Calidad de código**: en la misma consulta, Gemma 4E 2B y Qwen 3.5 2B producen respuestas más completas, en el bloque de código correcto y con mejor estructura; Qwen 3.5 4B (10,7 GB, 262K de contexto, con visión y MTP) y Gemma 4E 4B (6,1 GB sin KV cache cuantizada) confirman la brecha.
- **Veredicto**: «modelo nuevo, más grande, pero peor en todo» — menos idiomas, menos contexto útil, sin multimodalidad, más memoria, menos velocidad y menor calidad. Los benchmarks de la ficha técnica no sobreviven a la prueba práctica; el consejo implícito del canal: probar siempre antes de adoptar un modelo «nuevo».

## Relacionado

- Comparativas de modelos locales previas de la wiki (Ollama, llama.cpp, GGUF cuantizado) — ver [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]] para el eje hardware/modelos locales.
- Se suma a la familia de reviews de modelos abiertos en el dominio ia-local (Gemma, Qwen como alternativas recurrentes).
