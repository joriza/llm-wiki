# WL-1190 — OpenRouter está usando un modelo de IA DEBILITADO (y podrías estar usando el endpoint equivocado) (Cognix)
![Thumbnail](https://i.ytimg.com/vi/AwWRZgbLExU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-08-openrouter-esta-usando-un-modelo-de-ia-debilitado-y-podrias-estar-usando-el-endp.md (YouTube AwWRZgbLExU, canal Cognix, 2026-10-08, ES con subs automáticos, 16:10).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — investigación de infraestructura de inferencia y prácticas de enrutamiento de la industria LLM.

## Qué es

Investigación sobre por qué un mismo modelo servido vía **OpenRouter** «se siente» más tonto según la solicitud. La hipótesis viral (Reddit/Twitter) culpa a la **cuantización** oculta: el titular del vídeo es falso, pero la frustración es válida. La causa real es el **enrutamiento por precio** sobre endpoints heterogéneos.

## Conceptos clave

- **Cómo funciona OpenRouter**: no ejecuta modelos; es una capa de enrutamiento sobre ~50 proveedores de inferencia (Novita, Deep Infra, Together, etc.) con comisión del 5,5%. Un modelo popular puede tener 20–40 endpoints que sirven los mismos pesos con configuraciones distintas. Por defecto elige por **ponderación por inverso del cuadrado del precio**: quien cobra `d` tiene 9× más probabilidades que quien cobra `3d`.
- **La teoría de la cuantización, desarmada en parte**: de 335 endpoints (54 proveedores, 27 modelos abiertos), solo 54 sirven a 4 bits y 120 no declaran precisión. Pero los propios laboratorios publican pesos nativos en FP4/MXFP4 (Kimi 3, GPT-OSS 120B, DeepSeek V4 Pro con `expert_dtype: FP4`): un endpoint "FP4" puede estar sirviendo los pesos originales. Caso curioso: en Kimi 3 el proveedor más barato (Morph) está en FP8 — expande el modelo y aun así cobra 39% menos.
- **La causa real: techos silenciosos por endpoint**. Ventana de contexto recortada (Novita sirve Llama 3.3 70B con 12.288 tokens frente a los 131.072 originales — el 9% de la memoria), límites de salida que cortan el razonamiento a media frase sin avisar (GPT-OSS 120B necesita >32k tokens; un endpoint lo limita a 4.096), y endpoints que rompen llamadas a herramientas. 27 endpoints anuncian menos de la mitad del contexto; 19 limitan la salida a ≤16.384 tokens; 26 no pueden llamar herramientas. Un modelo de razonamiento al que se le corta el pensamiento parece tonto sin estar degradado.
- **Benchmark por endpoint (Artificial Analysis)**: en GLM 5.2, Novita 100% vs Deep Infra 73% con ambos etiquetados FP4 — 27 puntos de brecha sin tocar los bits.
- **Tool calling**: el modo "auto exacto" de OpenRouter (activo por defecto desde marzo solo para solicitudes con herramientas) bajó los errores de tool-calling de GLM 5 un 88% (~8% → ~1%). El 85% de las solicitudes no lleva herramientas y sigue en la lotería del precio.
- **El precio de lista es el número equivocado**: el enrutador ignora el precio de caché; el endpoint propio de DeepSeek tiene 94,5% de aciertos de caché frente a 51–69% de terceros. Tarun Chitra estimó ~3,5 M$/año de valor perdido solo por esa brecha.
- **Cuándo sí importa la cuantización**: GLM 5.3 (Z.ai) se lanza en FP8; 11 de sus 42 endpoints etiquetados FP4 degradaron de verdad — y cobran igual o más que el endpoint oficial del laboratorio.
- **Solución (4 líneas de JSON)**: objeto `provider` con `order` de proveedores verificados, `require_parameters: true`, `max_tokens` explícito y `quantizations` si importa. Ojo: ordenar por precio te saca de auto exacto. Y revisar el **registro de actividad**, que guarda qué endpoint sirvió cada solicitud.

## Relacionado

- Cruza con la capa de uso práctico de LLMs vía API (ia-uso-practico) y con agentes que dependen de tool-calling (agentes-de-codigo).
- Complementa fuentes sobre cuantización e inferencia local (ia-local): aquí la cuantización llega por el backend, no por elección del usuario.
