# WL-1214 — Cómo funciona un LLM por dentro: de tu pregunta a su respuesta (Chris Tech)
![Thumbnail](https://i.ytimg.com/vi/4J05_MfqiH0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-20-como-funciona-un-llm-por-dentro-de-tu-pregunta-a-su-respuesta.md (YouTube 4J05_MfqiH0, canal Chris Tech, 2026-11-20, ES-ES con subs manuales, 15:50).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** — explicación técnica rigurosa del pipeline de un LLM; encaja también en ia-uso-practica/ como base conceptual.

## Qué es

Tercera entrega de una serie divulgativa (tras tokens y generación): sigue la frase «Fui al banco a sacar» desde que se escribe hasta que el modelo elige «dinero», en cinco etapas — tokenizar, embeber, pasar por el transformer, calcular probabilidades y muestrear. Sin fórmulas, con datos de modelos abiertos recientes (DeepSeek-V4-Pro, Muse Spark Open de Meta, Kimi K3).

## Conceptos clave

- **Autorregresión**: el modelo no busca la respuesta; calcula una probabilidad para cada posible trozo siguiente y repite el bucle (transformer 2017, «Attention Is All You Need»).
- **Tokens y BPE**: subpalabras por compresión byte pair (2015, Edimburgo); GPT-2 partía de 256 bytes hasta 50.257 piezas. Los tokenizadores discriminan idiomas: el español necesitó casi el doble de tokens que el inglés con GPT-2, 55% más con GPT-4, y aún 31% más con GPT-5 (estudio CLEAR 2026) — más coste, más espera y menos contexto efectivo.
- **Embeddings y posición**: cada token se convierte en un vector (512 en el transformer original; 7.168 en DeepSeek-V4-Pro; 8.192 en Muse Spark Open — menos que los 12.288 de GPT-3: no han crecido alargando el vector). Analogía de word2vec (2013): rey − hombre + mujer ≈ reina. El vector de partida no resuelve la polisemia («banco») ni el orden; la posición se codifica con senos/cosenos (2017) o RoPE (2021, giro del vector), con variantes actuales que hasta omiten señal explícita en algunas capas.
- **Dentro de una capa**: atención (cada token decide de cuáles otros tomar información — esto resuelve «banco»; con máscara causal: solo mira hacia atrás) + red feed-forward (memoria clave-valor de patrones; ~2/3 de los parámetros; capas bajas = patrones superficiales, altas = significado). Conexión residual: «documento compartido» al que cada capa suma notas sin borrar. Las capas se apilan: 6 en el original, 61–62 en los modelos actuales.
- **MoE**: la feed-forward se parte en expertos con selector (Muse: 256 expertos, usa 8; DeepSeek: 384 + 1 compartido, usa 6). Totales: 816B (Muse), 1,6T (DeepSeek), 2,8T (Kimi K3) con solo 42B/49B/104B activos por token.
- **Salida y muestreo**: el vector del último token × matriz → puntuaciones sobre todo el vocabulario → softmax → probabilidades. Elegir siempre la más probable produce «degeneración del texto» (2019): el texto humano casi nunca es el más probable. Se sortea con un dado cargado regulado por temperatura y top-p (núcleo). Por eso la misma pregunta da respuestas distintas: cada token se sortea.
- **Rarezas explicadas**: contar letras falla porque el modelo no ve caracteres sino piezas; generar cuesta más que leer porque la entrada va en paralelo y la salida token a token (con caché KV para no recalcular); las alucinaciones son lo probable cuando no coincide con lo cierto; la memoria es la ventana de contexto (hoy ~1M de tokens).

## Relacionado

- «Par con» WL-1210 (Qwen 4): el detalle de MoE, caché KV y ventana de contexto explica por qué los MoE caben en máquinas caseras — esta fuente da la teoría, aquel el caso práctico.
- Serie del mismo canal: capítulos previos sobre tokens y modelos de decisión; promete atención y entrenamiento como temas futuros.
- Para consolidación: candidato a página de concepto sobre el pipeline LLM (tokenización → embedding → transformer → muestreo).
