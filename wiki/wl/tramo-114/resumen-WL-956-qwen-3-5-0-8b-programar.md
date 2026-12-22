# WL-956 — Qwen 3.5 0.8B ¿sirve para programar? Prueba de rendimiento y código (Nichonauta)

![Thumbnail](https://i.ytimg.com/vi/fGyLXOACW9k/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-01-qwen-3-5-0-8b-sirve-para-programar-prueba-de-rendimiento-y-codigo.md (YouTube fGyLXOACW9k, canal Nichonauta, 2026-09-01, ES con subs automáticos, 08:05).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — benchmark de un modelo LLM pequeño sin cuantizar para generación de código.

## Qué es

Prueba del modelo **Qwen 3.5 0.8B** en su configuración máxima de calidad: BF16 sin cuantizar en todo (modelo, borrador MTP, MM Pro/visión y KV cache), con ventana de contexto de 262.144 tokens, sobre una RTX 3060 de 12 GB vía llama.cpp. Pregunta central: ¿un modelo de 0,8B parámetros sirve para programar?

## Conceptos clave

- **Consumo**: 6,5 GB de VRAM con todo a precisión completa — la alta precisión no compensa la escasez de parámetros (0,8B). El MTP le da velocidad: más de 100 tok/s en la cadena de razonamiento, **133 tok/s** generando código.
- **Resultados de código (4 pruebas HTML/JS)**: landing page (estructura simple, JS no aparece; 6.173 tokens en 46 s), calculadora (ni funciona ni tiene sentido), reloj analógico (no se muestra correctamente), simulación de fluidos (panel inutilizable). Código bien estructurado y respuestas coherentes, pero **sin inteligencia para que funcione**.
- **La prueba de autocorrección**: pedirle que «analice y corrija 100%» su propio código sin indicar el error — no corrige nada; en algún caso empeora y cambia cosas que no debía. Ni generar ni depurar.
- **Veredicto**: no es un modelo para programar; sirve para **autocompletar código** o tareas específicas con prompts específicos (resúmenes cortos), quizá con fine-tuning. No es reemplazo de ChatGPT. El límite real son los billones de parámetros, no la precisión ni la cuantización.
- **Serie**: el canal tiene 35 pruebas estandarizadas y repasará toda la familia Qwen actual de menor a mayor tamaño; este es el primero.

## Relacionado

- Par con la línea ia-local de la wiki (pruebas de modelos por tamaño y VRAM); contraste con FAV-419 (modelos con tag `tools` para agentes en Ollama, donde los tamaños importan según GPU).
- Tesis consistente con el eje «los modelos pequeños por CPU son imprecisos»: aquí, aun con GPU y BF16, el cuello de botella es el número de parámetros.
