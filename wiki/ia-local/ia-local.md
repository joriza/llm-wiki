	# IA local (inferencia de LLMs en hardware propio)

- **Tipo**: página-hub de dominio (vista del dominio; la física de carpetas no cambia).
- **Dominio**: `ia-local`.
- **Actualizado**: 2026-12-13 (T74).
- **Fuentes**: 85 resúmenes (conteo desde el disco, T73-ejec/T74).
- **Alcance**: inferencia local de LLMs — motores, hardware y memoria, cuantización, familias de modelos, modelos pequeños, programación con modelos locales, privacidad y economía del uso local, y el banco de pruebas de canales técnicos.
- **Ver también**: [[hubs-ia]] (hub temático) · [[agentes-de-codigo]] · [[ia-uso-practico]] · [[inferencia-local]] · [[llama-cpp]] · [[qwen]] · [[hardware-para-ia-local]] · [[desarrollo-con-modelos-locales]] · [[routing-por-coste]] · [[por-que-ia-local]] · catálogo en index.md.

## Motores de inferencia y su configuración

[[resumen-llama-cpp-como-instalar-ia-local-y-modelos-gguf-en-tu-pc]] · [[resumen-configurar-modelos-de-ia-con-maximo-rendimiento-tutorial-en-llama-cpp]] · [[resumen-modelos-de-lenguaje-en-cpu-como-ejecutarlos-con-llama-cpp-sin-una-gpu]] · [[resumen-ia-local-con-llama-cpp-funciona-en-una-pc-de-4-gb-ram]] · [[resumen-guia-completa-de-ollama-modelfile-personaliza-tus-llms-locales-paso-a-paso]] · [[resumen-estas-usando-el-motor-de-ia-equivocado-y-esta-es-la-razon]] · [[resumen-WL239-motor-de-inferencia-codesimple]] · [[resumen-WL240-cache-expertos-llama-cpp-cognix]] · [[resumen-WL253-strata-qwen38-flash-cognix]] · [[resumen-WL283-compilar-llama-cpp-comparativa-nichonauta]] · [[resumen-WL436-freetoken-vs-llama-cpp-nichonauta]] · [[resumen-WL640-gpu-p100-ia-local-codesimple]] · [[resumen-WL781-airllm-modelos-enormes-portatil-jorge-marfil]] · [[resumen-turboquant-en-llama-cpp-como-reducir-la-vram-de-tus-modelos-de-ia-sin-perder-calidad]] · [[resumen-adios-loops-solucionalo-con-este-comando-en-llms]] · [[resumen-WL100-juegos-ia-local-godot-strata]] · Sede: [[llama-cpp]] · [[strata]] · [[lm-studio]].

## Hardware y memoria: el cuello de botella real

[[resumen-WL884-qwen4-xeon-16-dolares-teo-tokens]] · [[resumen-WL615-ram-barata-shock-dram-jorge-marfil]] · [[resumen-827-no-necesitas-una-gpu-de-3000-para-ia-local]] · [[resumen-mac-studio-vs-200-al-mes-en-ia-cual-merece-mas-la-pena]] · [[resumen-mac-studio-vs-amd-ai-pc-no-compres-sin-antes-ver]] · [[resumen-free-32gb-vram-server-running-ai-models-locally]] · [[resumen-gpu-40gb-como-usar-tu-gpu-integrada-para-ia-con-llama-cpp]] · [[resumen-no-compres-hardware-para-ia-local-hasta-que-veas-esto]] · [[resumen-como-usar-gpu-gratis-en-kaggle-30-horas-semanales]] · [[resumen-ia-local-ahora-va-6x-mas-rapida-en-tu-pc-normal]] · [[resumen-la-ia-local-ahora-corre-6-veces-mas-rapido-en-tu-pc]] · [[resumen-WL209-nvidia-elimina-la-rtx-5090]] · Sede: [[hardware-para-ia-local]] · [[inferencia-local]].

## Cuantización: bits contra calidad

[[resumen-1-58-bits-llms-podrian-ser-mejores-pero-nadie-quiere-usarlos]] · [[resumen-WL102-cuantizacion-llm-trampa-calidad-q4]] · [[resumen-WL333-cuantizacion-qwen-3-6-35b-nichonauta]] · [[resumen-WL363-cuantizacion-extrema-qwen-3-8-flash-next]] · [[resumen-probe-todos-los-4-bits-de-qwen3-8-27b-este-es-el-mejor-para-tu-gpu]] · Sede: [[abi]] · [[bitnet]] · [[ternary-bonsai]].

## Familias de modelos y lanzamientos

[[resumen-WL060-qwen-4-27b-rey-ia-local]] · [[resumen-WL206-qwen-3-8-flash-next-gpu-enorme]] · [[resumen-WL254-16gb-vram-master-derecho-cognix]] · [[resumen-WL270-deepseek-apps-llms-confrontados-nullsafe]] · [[resumen-WL288-gpt6-sol-vs-56-sol-nichonauta]] · [[resumen-WL290-qwen38-vs-qwen36-nichonauta]] · [[resumen-WL295-deepseek-v41-flash-arquitectura-codesimple]] · [[resumen-WL342-qwen-3-6-35b-a3b-pi-agent-nichonauta]] · [[resumen-WL428-gemma4-e4b-vs-e2b-nichonauta]] · [[resumen-WL431-spark-x25-4b-nichonauta]] · [[resumen-WL432-llama31-8b-obsolete-nichonauta]] · [[resumen-WL434-qwen35-08b-programar-nichonauta]] · [[resumen-WL455-granite-4-2-ibm]] · [[resumen-WL459-qwen-3-8-flash-next]] · [[resumen-WL494-qwen-4-real-o-rumor-jorge-marfil]] · [[resumen-WL545-hice-mi-moe-nichonauta]] · [[resumen-WL551-qwen4-moe-lanzamiento-nichonauta]] · [[resumen-WL594-comparativa-slms-codigo-nichonauta]] · [[resumen-gemma-4-e2b-el-modelo-de-ia-mas-eficiente-para-redaccion-en-espanol]] · [[resumen-gemma-4-e2b-el-modelo-de-ia-pequeno-y-ultra-rapido-con-llama-cpp]] · [[resumen-gemma-4-es-mejor-que-qwen-en-codigo-y-velocidad]] · [[resumen-frognano-4b-es-realmente-mejor-que-qwen-3-5-original]] · [[resumen-ling3-0-tiny-vs-lfm-2-5-8b-a1b-cual-es-el-mejor-modelo-de-ia-pequeno]] · [[resumen-liquid-lfm-2-5-una-alternativa-potente-para-uso-agentico-y-de-texto]] · [[resumen-TMP01-010-gemopus-gemma4-estilo-opus]] · [[resumen-un-laboratorio-de-chips-acaba-de-batir-a-los-modelos-de-eeuu]] · Sede: [[qwen]] · [[gemma-4]] · [[lfm]] · [[ornith]] · [[frognano]].

## Modelos pequeños y experimentos de arquitectura

[[resumen-test-modelos-muy-pequenos-2b-hasta-donde-pueden-llegar-con-ia]] · [[resumen-reto-modelos-2b-como-sacar-el-maximo-provecho-con-ia-local]] · [[resumen-inteligencia-ilimitada-con-atomic-ai-como-potenciar-modelos-de-ia-pequenos]] · [[resumen-proxy-atomico-cree-un-potenciador-ia-infinito-y-gratis]] · [[resumen-cree-un-modelo-moe-0-1b-ultra-rapido-incluso-en-cpu]] · [[resumen-iterar-rapido-con-ia-como-acelerar-modelos-de-lenguaje-con-ngram-y-mtp]] · [[resumen-WL468-gemma-translator-raspberry]] · [[resumen-WL556-mcps-llm-pequenos-nichonauta]] · [[resumen-asi-corregi-qwen-3-5-2b-la-solucion-a-las-repeticiones-sin-fine-tuning]] · [[resumen-qwen-3-5-4b-el-modelo-gratis-que-supera-al-o3-mini-en-local]] · [[resumen-me-equivoque-con-ornith-9b-comparativa-rendimiento-calidad]] · [[resumen-TMP01-012-liquid-apollo-llm-movil]] · [[resumen-google-creo-una-ia-que-predice-el-futuro-y-cabe-en-tu-pc-timesfm-3-0]] · [[resumen-mejor-que-gpt-6-automatiza-con-modelos-locales-en-python]].

## Programación con modelos locales

[[resumen-ia-local-para-programar-configura-qwen-con-llama-cpp-y-opencode]] · [[resumen-programacion-real-con-ia-local-guia-paso-a-paso-desde-cero-con-pi-agent]] · [[resumen-ia-local-programacion-agentes-gratis-privado-cualquier-pc]] · [[resumen-opencode-con-modelos-muy-pequenos-como-usarlos-localmente-con-llama-cpp]] · [[resumen-WL406-qwen-claude-code-llamacpp-nichonauta]] · [[resumen-desarrollo-con-modelos-ia-muy-pequenos-como-programar-con-gema-4-e2b-y-qwen-3-5-]] · Sede: [[desarrollo-con-modelos-locales]].

## Privacidad, censura y economía del uso local

[[resumen-WL147-tu-ia-local-no-es-tan-privada-como-crees]] · [[resumen-WL154-espie-a-mi-ia-local-y-descubri-algo-inesperado]] · [[resumen-WL093-ia-sin-censura-abliteration]] · [[resumen-WL355-ia-sin-censura-abliteracion-cognix]] · [[resumen-ia-local-las-verdaderas-razones-para-no-usar-servicios-en-linea]] · [[resumen-WL472-omniroute-ia-gratis]] · [[resumen-el-kit-de-emergencia-de-ia-que-todos-deberian-montar]] · [[resumen-como-hacer-que-un-llm-local-atienda-a-cientos-de-usuarios]] · [[resumen-TMP01-003-claude-bloquea-descompilacion-softzone]] · [[resumen-la-ia-mas-potente-ya-funciona-en-un-pc-normal]] · Sede: [[por-que-ia-local]] · [[proxy-atomico]] · Sede transversal: [[routing-por-coste]] (ia-uso-practico).

## Banco de pruebas: canales del dominio

Sedes de entidad: [[nichonauta]] · [[codesimple]] · [[cognix]] · [[jorge-marfil]] · [[atareao]] · [[apasoft-training]] · [[bartowski]].

## Páginas del dominio
Concepto: [[inferencia-local]] · [[hardware-para-ia-local]] · [[desarrollo-con-modelos-locales]] · [[ia-local-texto]] · [[por-que-ia-local]] · [[llama-cpp]] · [[qwen]] · [[gemma-4]] · [[lfm]] · [[strata]] · [[abi]] · [[bitnet]] · [[ternary-bonsai]] · [[frognano]] · [[ornith]] · [[proxy-atomico]]. Entidades: [[nichonauta]] · [[codesimple]] · [[cognix]] · [[jorge-marfil]] · [[atareao]] · [[apasoft-training]] · [[bartowski]].
