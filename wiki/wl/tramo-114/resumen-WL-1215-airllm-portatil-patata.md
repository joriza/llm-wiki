# WL-1215 — Ejecuta modelos LLM enormes en tu portátil patata (AirLLM) (Jorge Marfil)
![Thumbnail](https://i.ytimg.com/vi/oX0cSAEUQU4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-28-ejecuta-modelos-llm-enormes-en-tu-portatil-patata-airllm.md (YouTube oX0cSAEUQU4, canal Jorge Marfil, 2026-11-28, ES con subs automáticos, 41:08).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — análisis riguroso de AirLLM y motores de inferencia local con VRAM mínima.

## Qué es

Deconstrucción verificada del hype viral sobre **AirLLM**, la librería Python (Apache 2.0, ~43k estrellas en GitHub) que promete correr modelos de 400B+ parámetros en una GPU de 4 GB. El autor leyó README, notas de versión, incidencias y código para separar lo cierto (el pico de VRAM medido: 3,72 GB con Kimi K3 de 1,56 TB, 8 GB con Llama 3.1 405B) de lo que el titular calla: el coste en tiempo por token, que decide el disco y la RAM, no la gráfica.

## Conceptos clave

- **Streaming de capas (disk-bound)**: AirLLM parte el modelo en un archivo por capa y la sube a VRAM justo antes de ejecutarla, liberándola después. La VRAM necesaria depende del peso de *una capa*, no del modelo entero (405B ≈ 811 GB en BF16 ÷ 126 capas ≈ 6,4 GB/capa). Metáfora: encimera (VRAM), despensa (RAM), trastero (SSD).
- **La cuenta que importa**: segundos por token ≈ GB del modelo ÷ GB/s de lectura del disco, *por cada token* (cada palabra recorre las 126 capas). Con 405B: ~55 s/token con un SSD PCIe 5 punta (9100 Pro), ~109 s con un 990 Pro, ~232 s con PCIe 3.0. Una respuesta de 400 tokens ⇒ 6 a 26 horas, siendo esos **suelos** teóricos.
- **La caché de página (RAM) es lo que salva o condena**: si el modelo cabe en RAM libre, los tokens salen de la "despensa"; el caso medido (RTX 3050, 32 GB RAM, modelo 17,6 GB) pasó de ~2 min/token en HDD a 13 s/token en RAM disk — 9× más rápido solo cambiando de dónde vienen los datos.
- **Cuellos de botella ocultos**: el pasillo PCIe (RAM→GPU ~15,75 GB/s vs CPU ~89,6 GB/s: si cabe en RAM, llama.cpp/Ollama por CPU suelen ganar); la limpieza de memoria por capa (una incidencia con modelo que cabe en VRAM: 28,6 s/token; la opción `clean_memory_per_layer=false` de la 4.0.1 midió 123,3 s → 7,8 s para la misma salida, 2–15× y hasta 38× más rápido); la compresión a 4/8 bits anunciada como "3× más rápido" midió 3,8–8× **más lenta** (descomprime cada capa y desactiva la precarga).
- **MoE**: Kimi K3 carga solo los ~16 expertos activos por token (93 capas × 896 expertos); AirLLM solo lo hace para Kimi — con DeepSeek V3 o Qwen-MoE lee la capa entera (92,4 s/token en 7,45 GB/s).
- **Alternativas mejoradas**: DeltaFin (Rust, MIT: 0,29 tok/s en M1 Max vs 292 s/token de AirLLM), un fork en M5 Max + 4 SSD con modelo borrador (~1 tok/s), Colibrí (C, Apache 2.0, 53k estrellas: GLM 5.2 de 744B a 0,05–0,1 tok/s en 25 GB, hasta 9 tok/s con 6× RTX 5090).
- **Casos de uso reales**: lotes nocturnos (50 prompts a la vez: de 35 a 5,3 s/token), LoRA en streaming (125B en <6 GB con RTX 3060Ti), curiosidad puntual y privacidad — no chat ni agentes (292 s/token ⇒ 4 h por paso de agente).

## Veredicto del video

La cifra del README es verdadera pero dice si el modelo *carga*, no cuánto tardas. La misma respuesta por API cuesta <1 céntimo. AirLLM solo compensa con datos que no pueden salir de casa y trabajos por lotes sin prisa. Mac: solo arquitecturas llama/mistral; la fórmula práctica: GB del modelo ÷ GB/s del disco = segundos por token.

## Relacionado

- Cruza con la wiki de ia-local (Ollama, llama.cpp) e informatica (cuantización, MoE).
- Par con la tesis de fuentes de frontera-IA sobre economía de la inferencia: frente a pagar API, el tiempo propio también cuesta.
