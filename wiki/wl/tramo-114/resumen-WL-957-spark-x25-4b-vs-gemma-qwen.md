# WL-957 — Spark X2.5 4B: ¿realmente es superior a Gemma 4 y Qwen? (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/7zUD_rh9MLQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-03-spark-x2-5-4b-realmente-es-superior-a-gemma-4-y-qwen.md (YouTube 7zUD_rh9MLQ, canal Nichonauta, 2026-09-03, español con subs automáticos, 06:02).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/**.

## Qué es

Prueba práctica del modelo **Spark X2.5 4B** (XH Token) contra las afirmaciones de marketing del fabricante: el modelo se presenta como superior a Qwen 3.5 4B/9B y Gemma 4 E4B en código y tareas agénticas. Es la continuación del análisis del Spark 1.7B hecho por el mismo canal.

## Ficha técnica del modelo

- Solo texto (entrada/salida), licencia **Apache 2.0**, entrenado para hasta **200 idiomas**, ventana de contexto de **1M tokens**.
- Se descarga el GGUF oficial a **precisión completa (8.23 GB, sin cuantizar)**.
- **Incompatibilidad clave**: no funciona en llama.cpp, Ollama ni LM Studio de forma nativa; requiere clonar y compilar una **versión modificada de llama.cpp** del propio fabricante.

## Conceptos clave

- **Consumo real de memoria**: con contexto limitado a 32.768 tokens, la GPU pasa de 0 a ~7.8 GB (modelo ~7.1 GB). La promesa de «eficiencia de memoria» no se cumple.
- **Velocidad**: ~36 tokens/s generando una landing page en HTML/CSS/JS.
- **Metodología comparativa honesta**: se evalúa con tareas simples de seguimiento de instrucciones (landing page, calculadora funcional, reloj analógico, simulación de fluidos) — inteligencia de resolución de problemas, no benchmarks.
- **Resultado**: la landing sale vacía (hero aceptable, resto vacío y JS sin animar); la calculadora imprime los símbolos «=», «borrar» y «limpiar» en pantalla en lugar de ejecutarlos; el reloj no funciona; la simulación de fluidos carece de fondo y colisiones.

## Veredicto

Incluso cargando este 4B **a precisión completa** frente a Qwen 3.5 2B y Gemma 4 E2B **cuantizados a 4 bits**, los pequeños pierden en nada: los 2B funcionan mejor. El autor no recomienda ni el X2.5 4B ni el 1.7B: los tres reclamos del fabricante (memoria eficiente, buen código, superioridad) fallan en pruebas directas.

## Relacionado

- Contraste directo con [[resumen-WL-961-gemma-4-e4b-inteligencia]] — Gemma 4 E4B/E2B sí pasa las mismas pruebas.
- Serie de pruebas de modelos locales del canal Nichonauta (Qwen 3.5, Gemma 4) — candidatos a cruzar en consolidación.
