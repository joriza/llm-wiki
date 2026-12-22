# WL-1275 — Así aprende una IA por dentro, explicado desde cero (Variable Oculta)
![Thumbnail](https://i.ytimg.com/vi/HGKGbF-Bpgo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-03-asi-aprende-una-ia-por-dentro-explicado-desde-cero.md (YouTube HGKGbF-Bpgo, canal Variable Oculta, 2026-12-03, es-419 con subs manuales, 22:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** — historia y mecánica del aprendizaje de redes neuronales (neurona artificial, backpropagation, descenso del gradiente).

## Qué es

Explicación desde cero de cómo aprende una red neuronal, contada como historia de ideas: desde la neurona artificial de McCulloch y Pitts (1943) hasta la retropropagación de Rumelhart, Hinton y Williams (1986), y el punto de inflexión de AlexNet en ImageNet (2012). Muy divulgativo, con demos numéricas paso a paso y buen rigor histórico.

## Conceptos clave

- **Neurona artificial**: McCulloch y Pitts modelan la neurona como interruptor lógico que suma entradas ponderadas y se dispara sobre un umbral — encadenadas, implementan AND/OR y cualquier lógica. Sus pesos los pone un humano: no aprende. Advertencia explícita contra el mito «la IA piensa como un cerebro».
- **Perceptrón (Rosenblatt, 1958)**: la neurona cuyos pesos se corrigen solos: `w += eta * error * entrada`. Solo se corrigen las entradas activas; si acierta, no se toca nada. La tasa de aprendizaje (eta) regula la brusquedad.
- **XOR y el primer invierno de la IA**: un perceptrón de una capa traza una sola recta y no puede separar el XOR (Minsky y Papert, 1969). Matiz bien contado: ellos sabían que con más capas se resolvía; la duda era cómo entrenar las capas intermedias. Dos capas resuelven el XOR.
- **Descenso del gradiente**: origen en Cauchy (1847) para órbitas de cometas. El error al cuadrado como «montaña» (evita que errores +1/−1 se cancelen y castiga los grandes), la derivada como pendiente bajo los pies.
- **Backpropagation**: la regla de la cadena como «engranajes» que reparten la culpa hacia atrás capa por capa — con un solo paso hacia atrás se obtiene la pendiente de todos los pesos. Werbos (1974) la describió; el artículo de Nature de 1986 la consagró. Las capas intermedias aprenden rasgos útiles sin que nadie se lo pida.
- **Momentum** (Polyak, 1964): la «bola pesada» acumula velocidad y amortigua el zigzag en valles angostos — 13 pasos vs 24 en el demo; pero demasiada inercia (69 pasos) empeora: elegir el hiperparámetro sigue siendo oficio.
- **Gradiente que se desvanece y ReLU**: la pendiente de la sigmoide (≤0,25) achica la culpa capa a capa (Hochreiter, 1991); ReLU deja pasar la culpa con pendiente exactamente 1 en la parte encendida.
- **AlexNet (2012)**: backprop + momentum + ReLU en dos GPUs de videojuegos — 15,3% de error vs 26,2% del segundo puesto en ImageNet; relanza el campo.
- **Aperturas honestas**: no se sabe por qué el descenso funciona tan bien en montañas de millones de dimensiones; si el cerebro hace algo tipo backprop sigue abierto (Hinton 2020). Nobel de Física 2024 a Hopfield y Hinton; AlphaFold como extensión del mismo ciclo.

## Relacionado

- Par conceptual con la capa divulgativa de IA de la wiki: complementa a [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]] (qué es un LLM por fuera vs cómo aprende por dentro).
- Cruza con WL-1279 (Slezak: escala, modelos fundacionales y por qué la IA masiva cambia cómo pensamos) — mismo tema desde la óptica social vs la mecánica.
