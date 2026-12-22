# WL-1002 — Qwen 3.8 me decepcionó: la verdad tras la comparación con Qwen 3.6 (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/Zx9hXpCemZQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-24-qwen-3-8-me-decepciono-la-verdad-tras-la-comparacion-con-qwen-3-6.md (YouTube Zx9hXpCemZQ, canal Nichonauta, 2026-09-24, ES con subs automáticos, 09:03).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — comparación empírica de dos modelos Qwen en hardware propio (VRAM/RAM, tokens/s, cuantización).

## Qué es

Benchmark casero de inferencia local: el autor compara **Qwen 3.6 35B-A3B a precisión completa (BF16)** contra **Qwen 3.8 Flash Next**, más nuevo y más grande, pero con una cuantización "casi sin pérdida". Tres razones teóricas para que 3.8 gane: más tokens de razonamiento (incluso en modo *low*), versión más nueva y modelo más grande. El veredicto práctico es lo contrario de la teoría.

## Conceptos clave

- **Memoria**: 3.8 consume 8.4 GB de VRAM; el 3.6 sin cuantizar, 8.5 GB de VRAM — pese a ser BF16, casi igual, y el 3.6 se puede cuantizar a Q8/Q6/Q5/Q4 casi sin pérdida de calidad.
- **Velocidad**: 3.6 genera ~14 tok/s (≈2,600 tokens); 3.8, ~9 tok/s (3,077 tokens) — el 3.6 usa **MTP** (multi-token prediction) y la variante del 3.8 probada no lo tiene.
- **Pruebas**: SVG animados (planeta, olas, reloj, pelota, flor), landing page, reloj HTML con hora real, simulador de fluidos, calculadora, pregunta simple. El 3.8 falla animaciones y simuladores que el 3.6 resuelve; en texto ambos son correctos.
- **Tesis central**: el problema del 3.8 no es la cuantización sino el **esfuerzo de razonamiento bajo**: consume más tokens de razonamiento que el 3.6 sin producir mejores respuestas; para que rinda de verdad hay que subir el esfuerzo a *extra alto*, lo que lo vuelve lento. El autor prefiere incluso el 3.6 a 4 bits.
- Entre 3.6 a 4 bits y a 16 bits apenas hay diferencia en los resultados.

## Relacionado

- Cruza con la línea de modelos locales de la wiki (Ollama, cuantizaciones, hardware de consumo) y con cualquier análisis previo de la familia Qwen.
- Tema recurrente: "más grande y más nuevo" no garantiza mejor resultado a igual presupuesto — eje útil para la consolidación de ia-local/.
