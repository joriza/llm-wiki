# WL-1230 — Llama 3.1 8B: ¿sigue siendo valioso o ya es obsoleto? (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/ZiidlVYPIQ4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-02-llama-3-1-8b-sigue-siendo-valioso-o-ya-es-obsoleto.md (YouTube ZiidlVYPIQ4, canal Nichonauta, 2026-09-02, ES con subs automáticos, 07:33).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — review de un modelo local histórico y comparación con alternativas actuales, eje central del dominio.

## Qué es

Prueba retrospectiva de **Llama 3.1 8B Instruct** (Meta), el modelo que fue rompedor en su momento, para evaluar si sigue teniendo sentido hoy frente a modelos pequeños recientes. Es solo texto, sin multimodalidad ni razonamiento, con ventana de contexto de 128K tokens y solo 8 idiomas soportados. Aun con el formulario de aprobación de Meta como barrera de descarga, el repositorio oficial registra casi 6 millones de descargas en el último mes.

## Conceptos clave

- **Prueba práctica**: descarga de la cuantización **UD Q4_K_XL (5 GB)** desde Unsloth y ejecución en llama.cpp server con solo **4096 tokens de contexto**: la ventana completa de 128K de esta generación consume tanta memoria de KV-cache que el proceso ni siquiera arranca.
- **Faltantes de arquitectura**: no es modelo razonador ni tiene modelo borrador nativo para speculative decoding.
- **Resultados**: genera HTML a ~58 tok/s, pero sus landing pages, calculadora, reloj analógico y simulador de fluidos son claramente inferiores a los de un Qwen 3.5 0.8B — más pequeño, más rápido, multimodal, con más contexto y speculative decoding.
- **Conclusión**: ya no tiene sentido como modelo general; su nicho residual es el **fine-tuning para tareas específicas** (reformatear, clasificar, categorizar texto) gracias a su arquitectura simple y su abundante documentación. «Fue bonito mientras duró».

## Relacionado

- Par directo con las pruebas de modelos pequeños actuales del mismo canal (Qwen 3.5 0.8B, Gemma, Spark) citadas en el video.
- Ilustra la caducidad acelerada del eje ia-local: un SOTA de 2024 queda obsoleto en ~2 años.
