# WL-943 — FreeToken me Decepcionó: ¿Realmente es más RÁPIDO que llama.cpp? (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/T1o7X2Uz4oo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-27-freetoken-me-decepciono-realmente-es-mas-rapido-que-llama-cpp.md (YouTube T1o7X2Uz4oo, canal Nichonauta, 2026-08-27, ES con subs automáticos, 07:30).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — benchmark de inferencia local de MoE (decisión final en consolidación).

## Qué es

Prueba comparativa de **FreeToken** (aplicación de escritorio de flashml.ai para Windows/Linux, solo GPU Nvidia, orientada a modelos **MoE**) contra **llama.cpp** en el mismo hardware. El veredicto empírico contradice la promesa del producto: llama.cpp resultó ~3 veces más rápido en la misma consulta.

## Conceptos clave

- **FreeToken**: promete acelerar la ejecución de LLM (especialmente MoE) con modos de cómputo específicos (auto/hybrid, precisiones **NVFP4/MXFP4**). Descarga modelos por su cuenta, pero usa **safetensors** con precisiones menos variadas y versátiles que GGUF.
- **Costo oculto de recursos**: en la prueba consumió 10,6 GB de VRAM más **27 GB de RAM**, con carga lenta (la primera ejecución "prepara/compila" algo, y las siguientes tampoco son rápidas) y latencia inicial en cada conversación nueva.
- **Resultado del benchmark**: mismo modelo (Qwen3.6-35B-A3B en precisión 4-bit), misma pregunta: FreeToken ~9-11 tok/s; llama.cpp (con visión, MTP y contexto completo, 10,6 GB VRAM y solo 24 GB RAM, carga mucho más rápida) promedió **33,35 tok/s** — FreeToken funcionó a un tercio de la velocidad.
- **Ergonomía**: interfaz gráfica que evita comandos, pero esconde la configuración clave: no se encontró dónde fijar la ventana de contexto ni los parámetros del modelo; el modo "auto" devuelve una lista de aceleraciones ("por 24") sin referencia clara.
- **Conclusión del canal**: "promete mucho y cumple poco" — en su hardware funciona peor que la herramienta estándar madura; no lo recomienda salvo que en otro hardware se comporte distinto.

## Relacionado

- Dominio [[ia-local]]: mismo eje que las comparativas de runtimes locales de la wiki (Ollama, llama.cpp, LM Studio).
- Par con WL-945 (Omniroute): ambos evalúan capas nuevas sobre infraestructura de IA prometiendo mejoras; en ambos el autor verifica empíricamente contra herramientas establecidas antes de adoptar.
