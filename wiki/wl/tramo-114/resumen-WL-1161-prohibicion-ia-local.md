# WL-1161 — Acaban de prohibir la IA local en tu casa sin que te des cuenta (Teo Tokens)

![Thumbnail](https://i.ytimg.com/vi/bRJ93kpbgOA/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-03-acaban-de-prohibir-la-ia-local-en-tu-casa-sin-que-te-des-cuenta.md (YouTube bRJ93kpbgOA, canal Teo Tokens, 2026-12-03, es con subs automáticos, 35:07).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — hardware y modelos para IA en casa, precios de memoria/GPU, cierre gradual del ecosistema abierto.

## Qué es

Ensayo sobre la **«prohibición sin ley» de la IA local**: cinco «puertas» que se van cerrando (modelo abierto de segunda, apertura vacía de OpenAI, Alibaba que abre y cierra en 3 meses, herramientas libres congeladas, narrativa regulatoria) y una quinta decisiva: **el hardware se va a los centros de datos**. Cierra con un plan de 3 pasos de autoprotección.

## Conceptos clave

- **Contexto**: cierre de **Crucial** (Micron) el 3-12-2026 tras 29 años — deja de vender RAM/SSD al consumidor para abastecer centros de datos IA; un kit de 32 GB DDR5 pasó de 82 $ a 310 $. Nueva fábrica de memoria: 3–4 años; fin de la escasez estimado 2027–2032. Demanda colectiva contra Samsung/SK Hynix/Micron (91% del mercado) por subidas de +700% en 18 meses.
- **Capa 1 — OpenAI**: GPT OSS (agosto 2025, Apache 2.0) suena a apertura, pero es la generación anterior: el grande exige GPU de 80 GB (H100/Mi300X, tarjetas de centro de datos) y se compara con o3/o4-mini, nunca con GPT-5, que solo se alquila.
- **Capa 2 — Alibaba/Qwen**: Qwen 3.8 Max (~1,5 T parámetros) publicó pesos en agosto 2026 (primer «Max» descargable, sin visión ni contexto largo, licencia especial >50 M$/año); su sucesor **Qwen 4 Max** (16-11-2026, visión + 1 M de contexto, 45 $/M tokens) vuelve a ser **solo API** — 3 meses entre abrir y cerrar.
- **Capa 3 — herramientas libres**: **arctic-obliterador** (herramienta de abliteración de Philip Waiteman, 44k estrellas, base de ~2/3 de los modelos sin censura de Hugging Face) archivada el 28-11-2026 («Adiós», issue 601) — dependencia de una sola persona. Hugging Face deshabilitó abliterados de GLM 5.3 y Kimi K2.7 Code sin explicación. Ollama de escritorio consulta su web al arrancar y cada hora (24×/día).
- **Capa 4 — narrativa regulatoria**: No Adversarial AI Act (empresas vinculadas a gobiernos adversarios), veto a DeepSeek para contratistas federales, amenaza de ampliar la lista a Kimi/Qwen en la Ley de Defensa 2027. Bill Gates pidió al FT debatir si se permiten pesos abiertos para particulares; Microsoft/Nvidia/Meta (+20 empresas) firmaron lo contrario. Kimi/Qwen — de donde salen los mejores pesos abiertos — quedan leídos como «sospechosos».
- **Capa 5 — hardware**: la RTX 5090 (32 GB) pasó de 2.369 € recomendados a ~7.800 € (hasta 17.000); la 5080 de 24 GB no llega en enero (los módulos de 3 GB triplicaron precio); solo queda la de 16 GB. Nvidia avaló 36 mil M$ en préstamos a neogas compradores de sus propios chips (WSJ); uso medio de esas gráficas ~5–50% paradas.
- **Brecha de calidad**: en el benchmark independiente citado, el líder cerrado saca 65 puntos y el mejor modelo que cabe en gráfica doméstica **11** (1/6); Qwen 3 8B y Llama 3.1 8B marcados obsoletos. La brecha cerrado-abierto pasó de 3 a 12 puntos en el último cambio.
- **Plan de 3 pasos**: (1) **guardar hoy** los modelos que te importan (recomendación: Qwen3-30B-A3B MoE, ~19 GB en 4 bits en un pendrive de 32; licencia y ficha junto al modelo — Apache 2.0 te protege del autor, no de la plataforma); (2) montar IA offline (Ollama o llama.cpp) + enciclopedia offline (**Kiwix**, Wikipedia ES completa 34 GB, sin imágenes 12 GB, <4 GB mínima); (3) comprar hardware solo si hace falta: con 8 GB no compres; el escalón óptimo es una **3090 usada de 24 GB** (1.000–1.150 € en Wallapop, probarla en mano), no la 5090 (su sobreprecio ≈ 20+ años de suscripción de 20 €/mes).
- **Notas técnicas**: mirar memoria `free` con nvidia-smi (el driver y el escritorio reservan); en Mac la GPU usa ~3/4 de la memoria unificada; a 32k palabras de contexto un modelo de 8B consume ~4 GB extra. Peligro de las «resurrecciones»: copias incompletas en torrents y repositorios envenenados (HF retiró 5) — la copia que vale es la tuya, guardada con su licencia.

## Relacionado

- Núcleo del futuro dominio ia-local/ — cruza con Ollama y modelos locales ([[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]]).
- «Par con» la línea de self-hosting/autosuficiencia digital de la wiki.
