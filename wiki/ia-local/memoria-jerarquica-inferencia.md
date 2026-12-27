# Memoria jerárquica de inferencia (SSD→RAM→VRAM)

- **Tipo**: página de concepto (transversal: ia-local).
- **Creada**: 2026-12-19 (consolidación tramo 114).

## La idea

La frontera del hardware de IA local 2026 dejó de ser «caber en VRAM»: motores y arquitecturas tratan la memoria como una pirámide (SSD→RAM→VRAM) y mueven cada pieza al nivel más barato que aguanta la velocidad pedida.

- **El motor**: la caché de expertos calientes integrada en llama.cpp — la VRAM sobrante guarda los expertos MoE más pedidos en vez de capas completas: RTX 5090 ×2,2, fork multi-GPU ×2,5; «no ayuda a modelos densos ni si el modelo cabe en VRAM» ([[resumen-WL-1252-cache-expertos-llama-cpp]]).
- **El modelo diseñado para la pirámide**: Qwen 3.8 Flash Next lleva 51 B de tabla de engramas pensada para vivir en RAM/SSD, no en VRAM — 23 GB fuera de cada H200 verificado bit a bit, Strix Halo con 46 GB que nunca pisan el acelerador ([[resumen-WL-1254-qwen-flash-next-engramas]]); MoE de 35B con expertos en CPU/RAM corriendo a 40 tok/s en una 3060 ([[resumen-WL-1090-qwen-3-6-35b-a3b-pi-agent]]) y Strata con prefill ~900 tok/s usando 12 GB VRAM + 64 GB RAM ([[resumen-WL-1106-qwen3-flash-strata-12gb]]).
- **El límite físico del otro extremo**: AirLLM demuestra que VRAM mínima se paga en disco — s/token ≈ GB del modelo ÷ GB/s del disco: 6-26 h por respuesta; la compresión 4/8 bits va MÁS lenta ([[resumen-WL-1215-airllm-portatil-patata]]). La metáfora de la cocina (VRAM/RAM/SSD como estantería/mesada/despensa) da el modelo mental ([[resumen-WL-1210-qwen-4-primer-vistazo-jorge-marfil]]).
- **El fondo teórico**: por qué existe la pirámide — la KV cache y la feed-forward como memoria del transformer, MoE como factor de dispersión ([[informatica-teoria/resumen-WL869-como-funciona-un-llm-chris-tech|resumen-WL-1214-como-funciona-un-llm-chris-tech]]), y la capa del motor de inferencia que la administra (carga perezosa de llama.cpp, PagedAttention de vLLM) ([[resumen-WL-1109-motor-de-inferencia-codesimple]]).

## Cruces

- Concepto madre: [[inferencia-local]]; hardware de hogar: [[hardware-para-ia-local]]; motor: [[llama-cpp]], [[strata]].
- La brecha 65 vs 11 en benchmark y el precio de la RAM como amenaza: [[por-que-ia-local]].
- El ancho de banda como techo (no la capacidad): [[cognix]] en su línea de medición ([[resumen-WL-1106-qwen3-flash-strata-12gb]], WL-1104).
