# WL-1066 — Probando GLM-5.3 Flash: calidad y rendimiento al menor costo (Carlos Alarcón - AI)
![Thumbnail](https://i.ytimg.com/vi/cmJlSpna5a4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-27-probando-glm-5-3-flash-calidad-y-rendimiento-al-menor-costo.md (YouTube cmJlSpna5a4, canal Carlos Alarcón - AI, 2026-08-27, ES con subs automáticos, 21:40).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — review de lanzamiento y benchmarks de un modelo frontera chino de pesos abiertos, con pruebas prácticas en agentes de código.

## Qué es

Review del lanzamiento de **GLM-5.3 Flash** de Z.ai. Historia: durante casi una semana un modelo sin nombre («Ox Alpha») apareció gratis en OpenRouter y OpenCode, sin blog ni anuncio, y se volvió el más consultado de la semana; la semana siguiente Z.ai reveló que era GLM-5.3 Flash, su nuevo modelo **multimodal nativo** de pesos abiertos. Tesis del canal: «modelo de nivel frontera a costos flash» — el equilibrio inteligencia/precio es lo destacable, no el índice absoluto.

## Conceptos clave

- **Ficha técnica**: arquitectura **MoE** con 320 B parámetros totales y **18 B activos por token**, 45 capas; multimodal nativo (texto, imagen y video sin adaptador externo); contexto de **1 M tokens**; licencia **MIT** con pesos públicos en Hugging Face desde el día del lanzamiento. El insignia GLM-5.3 (no Flash) aún no liberaba pesos (esperado fin de agosto); ojo: 320 B no es viable en hardware doméstico.
- **Precio**: **$0,15/M tokens de entrada y $0,50/M de salida** (≈1/10 del precio de GLM-5.3 completo; ≈1/20 con la promo del 50 % hasta el 9 de septiembre); descuento del **83 % con caché**. Coste completo del suite de benchmarks de Artificial Analysis: **$138**, frente a ~$5.400-5.500 del modelo más caro (Fable 5) y $3.800 de Opus.
- **Benchmarks (Artificial Analysis, terceros independientes)**: índice de inteligencia **57**, a la par de Muse Spark 1.2 (Meta, cerrado) y cerca de Gemini 3.7 Flash High; solo lo superan claramente los modelos más grandes (GLM-5.3 Max, Qwen 3.8 de 2.4 T). En la gráfica inteligencia/precio queda solo, en la zona de precio de GPT-5.6 Luna pero más capaz.
- **Pruebas prácticas en agentes**: vía API key en **OpenCode** (harness abierto; también funciona en OpenRouter, harness propio de Z.ai «Z Code», CloudCode). Simulación 3D del sistema solar en Three.js: **37.200 tokens por $0,01**, con control de tiempo acelerado, órbitas y zoom por planeta correctos. Landing page profesional bilingüe con búsqueda web: 125.000 tokens, 13 % de contexto, **$0,11** — la información la sacó de internet, sin detalles en el prompt.
- **Modelo tipo thinking** (capa de razonamiento visible; en OpenCode se configuró esfuerzo «high» en vez de «max» para ahorrar tokens). Conclusión de uso: ideal para tareas con gran volumen de tokens o agentes corriendo horas/días, donde la factura es el factor limitante.

## Relacionado

- **Par con** la línea de modelos abiertos/baratos del tramo (reviews de DeepSeek, Qwen y Ollama en ia-local/): misma lógica de inteligencia-por-dólar que está desplazando el centro de gravedad de la industria.
- Cruza con fuentes de agentes de código (agentes-de-codigo/): el valor de un modelo barato se materializa en harness como OpenCode con subagentes y skills.
