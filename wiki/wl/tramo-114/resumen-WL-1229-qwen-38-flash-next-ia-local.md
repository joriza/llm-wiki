# WL-1229 — Mejor que DeepSeek V4 Pro en mi PC: Qwen 3.8 Flash Next es increíble (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/RirKlGTe9fE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-28-mejor-que-deepseek-v4-pro-en-mi-pc-qwen-3-8-flash-next-es-increible.md (YouTube RirKlGTe9fE, canal Nichonauta, 2026-08-27, ES con subs automáticos, 09:59).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — prueba de un MoE de pesos abiertos recién salido, corriendo en hardware de consumo con llama.cpp.

## Qué es

Prueba práctica del canal Nichonauta de **Qwen3.8 Flash Next** (ASR: «Cuenta»), el primer modelo de previsualización de la arquitectura Qwen 4, corriendo en una PC de consumo (Ryzen 5 5600G + GPU NVIDIA con CUDA) vía llama.cpp recién actualizado. Tesis del video: según benchmarks (incl. Artificial Analysis), el modelo **supera a DeepSeek V4 Pro (checkpoint 0813) con esfuerzo máximo** en su versión sin cuantizar, y con cuantización de 4 bits se mantiene «por encima o muy similar» — un nivel de calidad hasta hace poco imposible de correr en casa.

## Conceptos clave

- **Arquitectura MoE híbrida**: ~180 B de parámetros totales con solo **6 B activos** por token (mezcla de expertos), más ~51 B dedicados a **n-grams/embeddings** para predicción rápida del siguiente token y ~4 B como **MTP** (modelo borrador para speculative decoding). Ventana de contexto de 262.144 tokens **expandible a 1 M**; multimodal con visión de imágenes. Punto clave de eficiencia: pagar la RAM una vez y activar solo los expertos necesarios por token.
- **Carga en RAM vs GPU**: en Q2_K_XL con el módulo de visión (MMProj) el modelo ocupa ~74 GB; corriendo solo en RAM (DDR4 3200 dual channel) rinde ~5 tok/s. Al copiar las librerías de CUDA al llama.cpp, la GPU consume solo ~6,3 GB de VRAM y **duplica la velocidad**. El finetuning fino: de 47 capas, dejar 43 en CPU/RAM y 4 en GPU sube a ~13 tok/s.
- **MTP aún no soportado**: el GGUF de Unsloth no incluye el MTP y descargarlo por separado no funcionó — la arquitectura del modelo ya está soportada en llama.cpp pero el MTP no; habría que usar builds experimentales. Con N-gram + MTP funcionales, el autor estima ~30 tok/s incluso en Q4 (especulación explícita).
- **Comparativa con GLM 5.3 Flash**: también recién salido, queda 3.º vs 4.º de Qwen en pesos abiertos, con más ventana de contexto nativa (aunque el GGUF de Qwen se puede multiplicar ×4 a mano). Pero la mejora de GLM es mínima frente a su aumento de peso: su Q4 **no cabe en 128 GB de RAM**, mientras Qwen en Q4 pesa 111 GB (o 90 en Q3) — con GPU de 12 GB + 128 GB de RAM cabe perfectamente. Por un puntito de benchmark, el autor prefiere Qwen.
- **Contexto de los benchmarks**: supera a Qwen3.8-27B (de hace días), demuestra generación de código y animaciones 3D sorprendentes (demo «pelícano» en IQ1S), y todo esto siendo apenas una **previsualización** de Qwen 4. Nota honesta del ASR: los nombres de modelos y cuantizaciones contienen errores de reconocimiento normalizados aquí.

## Relacionado

- Núcleo de `ia-local/`: estado del arte de modelos abiertos corriendo en hardware de consumo (llama.cpp, cuantizaciones, MoE, speculative decoding, VRAM/RAM).
- Cruza con cualquier página de Ollama/llama.cpp y benchmarks de pesos abiertos; la conclusión «modelo top-2 abierto corre con 12 GB VRAM + 128 GB RAM» es el dato duro para la consolidación.
