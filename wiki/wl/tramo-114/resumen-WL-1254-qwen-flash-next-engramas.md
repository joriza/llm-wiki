# WL-1254 — Ya no necesitas una GPU enorme (Qwen 3.8 Flash Next) (Jorge Marfil)
![Thumbnail](https://i.ytimg.com/vi/dOodDUDYd0U/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-17-ya-no-necesitas-una-gpu-enorme-qwen-3-8-flash-next.md (YouTube dOodDUDYd0U, canal Jorge Marfil, 2026-10-17, ES con subs automáticos, 30:59).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — arquitectura de LLM abiertos para hardware de consumo (decisión en consolidación).

## Qué es

Análisis profundo de **Qwen 3.8 Flash Next**, vista previa sin anuncio subida a Hugging Face (el config decía literalmente «Qwen4»): 125 B de parámetros MoE (~6 B activos/token) **más 51 B de tabla de engramas** (embedding n-grama) que fue diseñada para vivir **fuera de la VRAM**, en RAM/SSD. Primera arquitectura de primera línea cuya pieza más grande no necesita la memoria cara.

## Conceptos clave

- **4 cambios de arquitectura**: (1) atención completa solo en 1 de cada 4 capas (Gated DeltaNet = «acta reescrita» en una hoja que nunca crece), con atención dispersa que indexa microbloques de 4 tokens y mira ~0,2% del contexto de 1 M de tokens; (2) flujo residual de 4 «cintas» paralelas con compuerta por canal — una cinta emergió sola como «autopista» de conexiones largas (~11 capas vs 3,5); (3) tabla de **engramas** (inspirada en Gemma 3N y DeepSeek): 20 M de frases de 2-3 tokens en la capa 2, que elimina el trabajo local repetitivo; (4) optimizador Muon para matrices grandes, AdamW para el resto (0 picos de pérdida a 4× la tasa de aprendizaje óptima). Entrenado con ~⅓ de parámetros activos, ⅓ de tokens y ~⅑ del cómputo de su antecesor.
- **La clave práctica**: los engramas son una tabla de consulta predecible (la clave son los últimos tokens ya escritos), no expertos elegidos por un enrutador — se puede leer desde memoria lenta en paralelo. ~100-200 KB por token (~5-10 MB/s a 50 tok/s, trivial para un SSD; imposible en HDD mecánico). Tabla: ~95 GB en FP16, 28,8 GB cuantizada (nunca por debajo de 4 bits sin estropearla).
- **Verificación independiente**: SGLang movió la tabla a RAM del host (pesos por H200 de 84→60 GB, +78% de caché KV, salida bit a bit idéntica en los prompts probados); en **Strix Halo** 46 GB del archivo nunca pisan el acelerador (23 tok/s con 8k de contexto); 115 reempaquetados en 3 días, 945 repos en semanas (Mac, aceleradores chinos). Motor **Strata**: 12 GB VRAM + 32 GB RAM + ~80 GB SSD; ~100 tok/s en RTX 4090/5070 con versiones 2-3 bits (Q2_0: 94 tok/s, IQ3_S: 53).
- **Suelo real**: la versión más pequeña necesita ≥75 GB de RAM+VRAM sumadas (96 recomendados); por debajo, 7-8,5 tok/s leyendo expertos del SSD. En Mac: M4 mini 32 GB ~14 tok/s; M5 Max 128 GB ~108 tok/s. Cargas de 35-55 GB → congelaciones de 1-3 min al inicio; primer prompt en frío puede tardar minutos.
- **Escepticismo del autor**: benchmarks no independientes (uno reevaluado tras «corregir tareas rotas»; comparación contra Claude Opus 4.6, no el insignia). Artificial Analysis: 56, muy bueno sin ser el mejor, y gasta ~el doble de tokens que la mediana. Licencia Qwen Community 1.0: libre salvo >100 M usuarios/20 M USD/mes o vender acceso al modelo/asistentes de código u ofimática. Apuesta final: la próxima generación competirá en cuántos parámetros caben en memoria **rápida**; el modelo bueno se acerca a la máquina que ya tienes, por el lado de la memoria barata.

## Relacionado

- WL-1252: caché de expertos en llama.cpp — la misma filosofía de memoria jerárquica implementada a posteriori en el motor; aquí va diseñada en el propio modelo.
- Engramas (DeepSeek) y Gemma 3N como precedentes citados; SGLang, vLLM, llama.cpp como motores.
