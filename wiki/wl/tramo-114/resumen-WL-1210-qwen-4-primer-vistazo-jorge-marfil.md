# WL-1210 — Primer vistazo a Qwen 4: qué es real y qué es rumor (Jorge Marfil)
![Thumbnail](https://i.ytimg.com/vi/UP2g330Nj14/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-16-primer-vistazo-a-qwen-4-que-es-real-y-que-es-rumor.md (YouTube UP2g330Nj14, canal Jorge Marfil, 2026-11-16, ES con subs automáticos, 40:51).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — análisis del ecosistema Qwen para correr modelos en hardware propio (VRAM, RAM, cuantización, MoE); encaja en ia-local/ o en frontera-industria-ia/.

## Qué es

Análisis de la semana de hype previa a Qwen 4 (noviembre 2026): separa lo oficial (teaser «The becoming begins», el adelanto de arquitectura Qwen3.5-Flash-Next con etiqueta `Qwen4_XP`, las demos con acceso anticipado en Qwen Code) de los rumores (fechas de lanzamiento, benchmarks sin fuente primaria, el modelo oculto «Coduk» en Coder). Tesis: hasta que haya ficha y licencia en Hugging Face, Qwen 4 no es tuyo.

## Conceptos clave

- **Estado real**: el 27B actual (Qwen 3.5-27B, denso, visión, Apache 2.0, ~7,7M de descargas) ocupa ~54 GB en 16 bits, 27 en 8 bits, ~16 en 4 bits (cabe en 24 GB de VRAM). Qwen 4 no tiene publicado ni peso, ni arquitectura, ni licencia, ni fecha.
- **Flash-Next (adelanto de arquitectura)**: MoE multimodal de 125B + 51B en la tabla de embeddings de n-gramas, con solo 6B activos por token; archivos GGUF de 79–158 GB pero solo ~4–5,5 GB en la tarjeta (expertos en RAM, tabla de n-gramas en SSD). Recomendado: 2 bits con 16–32 GB VRAM + 64 GB RAM; 4 bits con 96–128 GB RAM.
- **Denso vs MoE, metáfora de la cocina**: VRAM = encimera (rápida y pequeña), RAM = despensa, SSD = trastero. Un denso usa todos sus parámetros en cada token (todo en encimera); un MoE solo los activos, pero los expertos dormidos también ocupan memoria (despensa). La cuantización es «envasado al vacío». La caché KV crece con el contexto.
- **Velocidad real**: RTX 3080 20 GB con 27B a 4 bits: 10 tok/s (5 con 50k de contexto). Mac Studio M3 Ultra: 14 tok/s a 4 bits. M3 Max con MTP: hasta 40 tok/s (MTP = predicción multi-token, ×1,3–1,7, +2,8 GB VRAM). RTX 5090 con Flash-Next en Linux: 200 tok/s de generación; el mismo hardware en Windows perdía un 70% de velocidad.
- **Licencias**: Qwen ya usa tres distintas (Apache 2.0 en el 27B, licencia propia en el Max, Community License en Flash-Next) — para uso comercial no da lo mismo.
- **Rumores desmontados**: no hay fecha (la «semana del lanzamiento» pasó sin nada), los benchmarks que circulan no vienen de fuente primaria, Coduk no está confirmado por Alibaba y el «millón de contexto» de los identificadores Qwen4 en el código de Qwen Cloud era un default por costumbre, no una especificación.

## Relacionado

- Cruza con los resúmenes de modelos locales de la wiki (Ollama, llama.cpp, GGUF, cuantización, caché KV) — mismo eje local vs API.
- «Par con» WL-995 (comparativa GPT-6 Sol): ambos analizan la frontera de modelos con ojo crítico al hype.
- Para consolidación: el detalle MTP y el reparto VRAM/RAM/SSD de un MoE son material para una página de concepto de inferencia local.
