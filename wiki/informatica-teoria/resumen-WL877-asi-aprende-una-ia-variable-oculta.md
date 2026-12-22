# WL-877 — Así aprende una IA por dentro, explicado desde cero
![Thumbnail](https://i.ytimg.com/vi/HGKGbF-Bpgo/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica-teoria/2026-12-03-asi-aprende-una-ia-por-dentro-explicado-desde-cero.md`
- **Video**: https://www.youtube.com/watch?v=HGKGbF-Bpgo
- **Duplicado de**: [[resumen-WL-1275-asi-aprende-una-ia-por-dentro]] (mismo video, WL-1275 — mismo YouTube HGKGbF-Bpgo).
- **Canal**: Variable Oculta (1.ª fuente del canal; subtítulos MANUALES es-419)
- **Publicado**: 2026-12-03 · **Duración**: 22:18 · **Idioma**: es (subtítulos manuales)

## Qué trata

Historia completa y demostrada del aprendizaje de una red neuronal, desde 1943 hasta AlphaFold — la genealogía de las piezas (Pitts/McCulloch → Rosenblatt → Minsky/Papert → Cauchy → retropropagación → momentum → ReLU → AlexNet), cada una con demo numérica verificable en pantalla.

## Contenido

- **Genealogía**: Walter Pitts (12 años, Principia Mathematica en la biblioteca de Detroit, le encuentra errores a Russell) + Warren McCulloch (1943: neurona como interruptor lógico — AND/OR cambiando el umbral); matiz honesto: **es una caricatura de una neurona real y los pesos los puso uno a mano — esa neurona no aprende nada**.
- **Perceptrón (Rosenblatt, 1958, Cornell; psicólogo)**: pesos corregidos solos — regla: a cada peso le suma eta × error × entrada; **solo se corrigen los pesos de entradas encendidas** («no le echás la culpa a quien no participó»); NYT 1958 con el hype que no se cumplió.
- **El XOR y el invierno**: Minsky & Papert 1969 demuestran que una capa no resuelve XOR — **matiz que casi siempre se cuenta mal: sabían que con más capas se podía; su duda era cómo entrenar esas capas** — y el libro se leyó como «las redes no sirven» → primer invierno de la IA. La solución de dos capas (a mano) existe pero no aprende: el problema es **repartir la culpa** entre neuronas sin respuesta correcta.
- **Cauchy 1847** (astronomía, órbitas): descenso del gradiente — la montaña con venda y niebla; error al cuadrado (los errores ±1 se cancelan si se suman; al cuadrado cuentan, y los grandes duelen más); la derivada como «pendiente que se calcula con fórmula sin probar»; al derivar el error al cuadrado en una neurona simple **sale letra por letra la regla de Rosenblatt** — «no estaba puesta por capricho».
- **Sigmoide** (reemplaza el escalón: hay pendiente que sentir — funciones de activación) + **regla de la cadena como engranajes** (efecto = producto de los efectos intermedios): demo numérica completa (0,5 → error 0,5; culpas −0,5 y −2; verificación experimental: mover 0,01 baja el error ×4 tal como predijo).
- **Retropropagación**: Paul Werbos tesis Harvard 1974 (ignorada); **Rumelhart, Hinton & Williams, Nature 1986** — el error viaja hacia atrás capa por capa, una pasada da la pendiente de todos los pesos; hallazgo sorprendente: las neuronas del medio aprenden rasgos útiles sin que nadie se lo pida; el XOR se aprende solo desde pesos al azar.
- **Momentum**: Plaut/Nowlan/Hinton (Carnegie Mellon, 1986) — valles largos y angostos (zigzag: 24 pasos); **bola pesada de Polyak 1964** (guardar parte de la velocidad: 13 pasos); advertencia honesta: casi toda la inercia → 69 pasos — «elegir bien esos números sigue siendo parte del oficio» (con recurso interactivo en la descripción).
- **Gradiente que se desvanece**: Hochreiter 1991 (tesis de diploma) — la pendiente de la sigmoide ≤0,25 → por 5 capas la culpa llega como «susurro» («teléfono descompuesto donde cada uno habla cuatro veces más bajo»); solución ridículamente simple: **ReLU** (pendiente exactamente 1 en la parte encendida — la culpa pasa sin achicarse).
- **AlexNet 2012**: Krizhevsky/Sutskever/Hinton — ImageNet, 15,3 % vs 26,2 % del segundo (4 de cada 10 errores menos), en dos GPUs de videojuegos. **Lo que aprenden las capas** (Zeiler & Fergus 2013): bordes/colores → texturas/partes → objetos completos.
- **El cierre científico honesto**: cómo aprende se sabe con detalle; **por qué funciona tan bien sigue abierto** (las montañas deberían llenarse de pozos y no es así — varias explicaciones serias en discusión, ninguna cierra); ¿el cerebro hace backprop? Hinton et al 2020 (Nature Reviews Neuroscience): «podría hacer algo parecido por otros caminos — es una propuesta, nadie lo sabe»; AlphaFold (Hassabis/Jumper) y los dos Nobels de 2024 (Química a Hassabis/Jumper; **Física a Hopfield y Hinton**).

## Notas críticas

- La mejor fuente didáctica del corpus sobre cómo aprende una red: subtítulos manuales, cada afirmación histórica con fecha/persona verificable, dos demos numéricas completas reproducibles (la red XOR y el valle de juguete con recurso interactivo), y los matices que la divulgación habitual cuenta mal corregidos expresamente (Minsky/Papert; la neurona de Pitts no aprende; el hype del NYT). Curiosidad: el canal ya adelanta el próximo video (nave de NASA perdida por error de unidades — Mariner 1). Sin patrocinios; CTA mínimo. Sin garbiñeos (manual).

## Cruces

- Par directo con **WL-869** (Chris Tech: cómo funciona un LLM por dentro — el «después» de esta historia: inferencia/generación donde esta fuente cubre el entrenamiento) → el eje didáctico-técnico del tramo 113 se une al de 112. **[[limites-de-los-llm]]** +WL-877 (por qué funciona tan bien = abierto, espejo de «el texto humano casi nunca es el más probable»). La cadena histórica (Cauchy 1847→1986→2024 Nobels) dialoga con [[historia-software-corporativa]] y con WL-868 (¿el cerebro aprende así? — Hinton 2020, mismo «nadie lo sabe» de la consciencia). El hype NYT 1958 y el invierno post-1969 son material canónico de [[narrativa-miedo-ia]] (en espejo: hype↔miedo). Previsto informatica-teoria/.
