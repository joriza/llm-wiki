# WL-869 — Cómo funciona un LLM por dentro: de tu pregunta a su respuesta
![Thumbnail](https://i.ytimg.com/vi/4J05_MfqiH0/hqdefault.jpg)

- **Fuente original (raw)**: `raw/wl/tramo-112/2026-11-20-como-funciona-un-llm-por-dentro-de-tu-pregunta-a-su-respuesta.md`
- **Video**: https://www.youtube.com/watch?v=4J05_MfqiH0
- **Duplicado de**: `resumen-WL-1214-como-funciona-un-llm-chris-tech` (mismo video, WL-1214 — mismo YouTube 4J05_MfqiH0).
- **Canal**: Chris Tech (1.ª fuente del canal; «Lo que pasa en tecnología, sin humo» — parte 3 de una serie sobre LLMs; subtítulos MANUALES es-ES)
- **Publicado**: 2026-11-20 · **Duración**: 15:50 · **Idioma**: es (subtítulos manuales)
- **Dominio destino previsto**: informatica-teoria/

## Qué trata

El recorrido completo de una frase por un LLM sin fórmulas: tokenización (BPE), embeddings y posición, capas del transformer (atención enmascarada + feed-forward como memoria clave-valor + expertos/MoE + conexiones residuales), softmax/temperatura/top-p, generación autorregresiva con caché KV — y las rarezas que esto explica (contar letras, salida más cara que entrada, alucinaciones, límite de contexto).

## Contenido

- **La definición desde el final**: un LLM hace UNA cosa — «recibe un texto y devuelve una probabilidad para cada posible trozo siguiente»; autorregresivo («Attention Is All You Need», 2017); frase-taller: «Fui al banco a sacar» → «dinero».
- **Tokens y BPE**: Edimburgo 2015 (subpalabras para traducción); GPT-2 sobre bytes: 256 → vocabulario de 50.257 — «no hay texto que no se pueda escribir»; «banco»/«dinero» como 2+2 tokens en GPT-3 vs 1+1 en GPT-4o/GPT-5. La desigualdad idiomática medible: español +100 % tokens vs inglés con GPT-2, +55 % con GPT-4, **+31 % con GPT-5** (estudio de CLEAR, coalición por la igualdad de idiomas en IA, sept 2026) — «más coste, más espera y menos contexto» para los que no escribimos en inglés.
- **Embeddings y posición**: tabla token→vector (512 en el original; 7.168 en DeepSeek-V4-Pro abr-2026; 8.192 en Muse Spark Open de Meta, oct 2026 — «no han crecido alargando el vector»); word2vec (Google 2013: rey−hombre+mujer≈reina — «algunas relaciones son direcciones»); el problema de la polisemia («banco» igual para peces/silla/dinero — lo resuelve la atención) y el de orden: sinusoides (2017) → **RoPE** (2021, giro del vector) con matices actuales (DeepSeek-V4 gira solo parte; Muse deja sin posición 1 de cada 4 capas; Kimi K3 sin señal explícita en atención global).
- **Las capas**: original 6; DeepSeek-V4-Pro 61; Muse Spark Open 62. Cada capa: (1) **atención** — cada token decide cuánta información toma de los demás (resuelve el banco); regla: en modelos que escriben, solo mirar hacia atrás (máscara causal del decodificador); (2) **feed-forward como memoria clave-valor** (2020 — «las claves reconocen patrones, los valores empujan hacia las palabras que suelen seguir»; ⅔ de los parámetros; abajo patrones superficiales, arriba de significado) → hoy partida en **expertos (MoE)**: Muse 256 expertos/8 por token, DeepSeek 384+1 compartido/6; **conexión residual** = «documento compartido que pasa por 62 manos, cada una añade notas sin borrar». Parámetros: Muse 816.000M, DeepSeek 1,6T, Kimi K3 2,8T — activos por token 42/49/104.000M. «De los cerrados no hay cifras: por eso aquí usamos modelos abiertos».
- **La salida**: solo el vector del último token → matriz → puntuaciones (vocabularios: 50k GPT-2, 128k DeepSeek, 202.048 Muse) → **softmax**; curiosidad del original: matriz de salida = tabla de embeddings (weight tying; Muse las separa). Números de ejemplo declarados como tales («no los he medido»). **Degeneración del texto** (2019): «el texto que escriben las personas casi nunca es el más probable» → se sortea; **temperatura** (baja=previsible/aburrida, alta=variada/alucinógena) y **top-p** (núcleo: sortear solo dentro del 90 % — corta la cola sin repetir). «Si haces la misma pregunta dos veces, la respuesta cambia: no es que dude, es que cada token se sortea». La respuesta es la parte lenta (una pasada por token) → **caché KV**; parada por token «fin» o marcas de chat (inicio/quién habla/cierre/destino de cada línea — «una conversación entera es un solo texto largo con marcas»).
- **Las rarezas explicadas**: (1) contar letras («ferrocarril» son 4 tokens: «fer/roc/arr/il» — la doble erre partida); (2) salida más cara que entrada (paralelo vs secuencial); (3) **alucinaciones**: «no consulta una base de datos de hechos — elige piezas probables; casi siempre lo probable y lo cierto coinciden; cuando no, sale un texto fluido y seguro de sí mismo, pero falso»; (4) contexto finito (GPT-3: 2.048 → hoy 1M en DeepSeek-V4/Muse/Kimi K3) — y el guiño al video anterior: «hay quien propone que la IA no relea tus documentos cada vez, sino que los resuma y los ordene» (patrón LLM Wiki).

## Notas críticas

- La mejor fuente didáctica-técnica del tramo: rigurosa, con fuentes nombradas y fechadas (2015/2017/2019/2020/2021/2023/2026), modelos abiertos con arquitectura pública como ejemplos y honestidad explícita en cada simplificación («nos quedamos con la idea», «números de ejemplo», «eso merece un vídeo propio»). Subtítulos manuales, sin garbiñeos. La serie asume partes 1-2 (tokens, generación) y deja atención-detallada y entrenamiento para siguientes. La conexión final con el resumen-de-documentos (LLM Wiki) es una visión-cita del propio canal. Sin patrocinios.

## Cruces

- **Núcleo [[limites-de-los-llm]]** +WL-869 (alucinaciones=probabilidad-no-verdad, la explicación técnica canónica que faltaba; conteo de letras; coste-token-español +31 % cruza el hilo desigualdad-idiomas del tramo 111 con CLEAR). Par directo con **WL-836** (Articulator ES/agent-lake — arquitecturas de IA empresarial) y con el guiño final al patrón LLM Wiki (WL-846/849: «resuma y ordene» en vez de releer — ahora con justificación de coste/contexto). «Degeneración del texto» refuerza WL-856 (sycophancy/repetición como artifact de muestreo). Previsto informatica-teoria/.
