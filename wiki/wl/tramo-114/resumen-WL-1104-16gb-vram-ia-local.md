# WL-1104 — ¿16 GB de VRAM alcanzan para un máster en Derecho con IA LOCAL? (Cognix)
![Thumbnail](https://i.ytimg.com/vi/OFO-Uo-O6Mk/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-11-16-gb-de-vram-alcanzan-para-un-master-en-derecho-con-ia-local.md (YouTube OFO-Uo-O6Mk, canal Cognix, 2026-10-11, es (rioplatense) con subs automáticos, 20:37).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — análisis técnico-honesto del hardware mínimo para IA local y la economía de la placa.

## Qué es

Contra-análisis del video viral de Manolo Remedi (585k vistas) que corría Qwen3-32B cuantizado en una RTX 5060 Ti de 16 GB a 45,6 tok/s. El autor de Cognix lo replicó, sufrió bucles y 15 tok/s en agentes, y dedica 3 semanas a la «otra mitad» de la historia: **suficiente para cargar el modelo ≠ suficiente para terminar el trabajo**. (El título con «máster en Derecho» funciona como gancho irónico sobre el titulitis de los videos de hardware.)

## Conceptos clave

- **Por qué funciona la demo**: la cuantización GSQ de Das Lab comprima selectivamente (11,8 GB en vez de 17,4 GB) casi sin pérdidas — 30/30 en AIME igual que el modelo completo. El uso de memoria mostrado (15,1-15,9 GB) era real.
- **El número que nadie miró: la ventana de contexto**. Los pesos son fijos, pero la caché KV crece con la conversación: 64 KB por token en Qwen3-32B → 32k tokens = 2 GB, 128k = 8 GB. La 5060 Ti del video corría con 64k tokens; la 5090 con el mismo archivo, 262k. Mistral DevStrolls Mall 2 gasta 160 KB/token (~11k tokens en una placa de 16 GB).
- **Cuentas finas**: de los ~16 GB hay que restar margen de llama.cpp (~1 GB), cabeza MTP (0,35 GB) y archivo de visión (0,93 GB) → ~47k tokens útiles. Con visión apagada y caché KV a 8 bits: ~110k. Pero Claude Code carga 30-32k de instrucciones de sistema antes de escribir nada, y tareas de agentes reales se comen el 87-96% de una ventana de 128k (Kanban, Blender) por la salida de herramientas y logs.
- **Tres causas de la dispersión de benchmarks (3-70 tok/s)**: (1) desbordamiento a RAM — si la caché sale de la GPU la velocidad se desploma (4060 Ti con caché en RAM: 6-7 tok/s); (2) ancho de banda como techo — generar un token exige leer el modelo entero, 5060 Ti: 448 GB/s ÷ archivo ≈ 41 tok/s máx. (medido 35, 85% del teórico); (3) predicción multitoken — sube de 27 a 45 tok/s pero consume caché, y al llenarse hay que apagarla.
- **Prefill**: la 5060 Ti lee ~738 tok/s → 30k tokens de prompt de agente = 41 s de silencio; una RX 9060 XT (149 tok/s) ≈ 3+ minutos antes de la primera palabra. Nadie dice este número en voz alta.
- **Mercado hostil al consumidor**: no todos los «16 GB» valen igual — RX 9070 XT a $790 da 640 GB/s vs 448 de la 5060 Ti (que se vende a $789, el doble de su precio de lista, por la fama del video). NVIDIA conserva ventaja de prefill (5070 Ti lee prompts 3× más rápido que la RX 9070 XT). Laptop: nombres engañosos (5070 portátil con 8 u 12 GB bajo el mismo nombre). Mac: una «Mac de 16 GB» no es una GPU de 16 GB (12,7 GB para la GPU por defecto, 153 GB/s).
- **Economía del retorno**: Qwen3-32B alojado ≈ $2,95/M tokens de salida en OpenRouter; local ≈ $0,26/M solo de electricidad → la placa se paga en ~294M tokens (~10 meses a 8 h/día). Pero con un modelo alojado barato ($0,16/M) el retorno tarda 2,9 años: **el retorno depende del modelo, no de la placa**. Uso esporádico → alquilar en la nube.
- **Para cargas pesadas** (>100k tokens habitual): dos 5060 Ti de 16 GB ($1.578) con tensor parallel — 46 tok/s y de 3 bits/64k a 6 bits/131k tokens.
- **Conclusiones**: comprar por ancho de banda, no por fama; elegir el modelo más chico que resuelva el problema y dejar el sobrante a la caché; apagar lo no usado (visión, monitor en iGPU); dimensionar la conversación para el modelo, nunca al revés.

## Relacionado

- Par directo de WL-1106 (mismo canal, mismo día): 16 GB vs 12 GB, contexto y prefill como métricas centrales en ambos.
- Dominio ia-local/ (hardware, cuantización, llama.cpp, RAG de contexto).
