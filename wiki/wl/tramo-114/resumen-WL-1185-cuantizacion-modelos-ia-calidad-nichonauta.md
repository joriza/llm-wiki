# WL-1185 — Cuantización de modelos de IA: ¿realmente se pierde calidad? (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/SyLPqEO0YUU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-23-cuantizacion-de-modelos-de-ia-realmente-se-pierde-calidad.md (YouTube SyLPqEO0YUU, canal Nichonauta, 2026-09-23, ES con subs automáticos, 10:06).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — prueba comparativa de inferencia local (GGUF Q4 + KV cache cuantizada) en hardware de consumo.

## Qué es

Comparación práctica A/B del mismo modelo — **Qwen 3.6 35B-A3B** (MoE con MTP/predicción multitoken) — en dos configuraciones: precisión original (BF16, incluida visión y KV cache completas) vs **cuantizado a 4 bits (Q4_K_XL) con KV cache en Q8** y la visión aún en BF16. Objetivo: verificar si la cuantización realmente degrada la calidad de las respuestas.

## Conceptos clave

- **Costo de memoria**: 4 bits + visión pesa ~22 GB; precisión completa ~67 GB. En ejecución con los expertos del MoE en CPU: ~8,6 GB de VRAM y ~79 GB de RAM totales (BF16) vs 11 GB de VRAM y 27 GB de RAM (Q4). Ambos en una RTX 3060 de 12 GB.
- **Velocidad**: el modelo completo rinde ~13-14 tok/s promedio; el Q4 se mantiene por encima de ~40 tok/s en respuestas largas. La cuantización acelera notablemente al reducir el ancho de banda de memoria necesario.
- **Hallazgo principal**: en ~9 pruebas de generación (SVG animados de planeta/olas/reloj/pelota/planta, landing page, reloj analógico con hora real, simulador de fluidos, calculadora) **ambas versiones cometen errores similares**, alternando cuál falla. La diferencia consistente no es exactitud sino **detalle y acabado**: el modelo sin cuantizar genera diseños más elaborados ("nuevos estilos" que el autor no veía usando siempre el Q4).
- **Conclusión**: la diferencia se nota mucho más en el tamaño que en la calidad percibida; el Q4 se equivoca apenas un poco más y sigue las instrucciones igual de bien. La cuantización es un compromiso muy favorable para uso local.
- KV cache en Q8 tampoco mostró pérdida aparente frente a BF16.

## Relacionado

- Tema transversal con el eje de inferencia local de la wiki (Ollama, modelos GGUF, VRAM limitada).
- Par con las pruebas de modelos locales de Nichonauta en la wiki (Qwen, MoE, MTP).
