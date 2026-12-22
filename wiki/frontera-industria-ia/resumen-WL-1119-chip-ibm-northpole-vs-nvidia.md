# WL-1119 — El Chip de IBM de 12 nm Ridiculiza a Nvidia de 4 nm (Marfil Lab)
![Thumbnail](https://i.ytimg.com/vi/aGFaZF81Fz8/hqdefault.jpg)

- **Fuente original**: raw/frontera-industria-ia/2026-10-18-el-chip-de-ibm-de-12-nm-ridiculiza-a-nvidia-de-4-nm.md (YouTube aGFaZF81Fz8, canal Marfil Lab, 2026-10-18, es con subs automáticos es (auto), 25:50).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/**

## Qué es

Explicación desde cero del chip **NorthPole** de IBM Research (Almaden): por qué un chip fabricado en 12 nm puede ganar por 72,7 veces en tokens/vatio a una H100 de 4 nm en inferencia de LLM, en qué condiciones exactas se mide ese número, qué no puede hacer el chip y por qué no está a la venta. Fuentes: artículo de Science (20-10-2023), artículo HPCA 2024 y preprint de ArXiv (20-11-2025) con un armario de 288 tarjetas. El avance es «enteramente de arquitectura» (Dharmendra Modha, IBM Fellow): la arquitectura le gana a la ley de Moore.

## Conceptos clave

- **Cuello de botella de Von Neumann**: en los ordenadores convencionales memoria y procesador están separados; cada dato debe «viajar por el pasillo». En IA generativa duele especialmente: por cada token hay que traer los pesos de cada capa desde la HBM. Análisis citado: el cómputo se multiplica ×3 cada 2 años pero el ancho de banda memoria-cálculo solo ×1,6 — en una década, 243× vs ~10×. La industria lo tapa con HBM cara y más tarjetas.
- **Idea central**: mezclar memoria y cálculo en el mismo trozo de silicio, como en el cerebro. NorthPole (descendiente de TrueNorth, 2014, ~4000× más rápido) carga los **pesos dentro del chip** en SRAM y nunca los mueve: «una red entera en un chip». 12 nm, 22.000 M transistores, 795 mm², cuadrícula 16×16 = 256 núcleos con 0,75 MB locales (192 MB SRAM + 32 MB buffer = 224 MB), 13 TB/s de ancho de banda memoria-cálculo, ~200 TOPS a 8 bits con solo 400 MHz.
- **Control cabezota**: sin planificador dinámico ni saltos condicionales; un compilador decide de antemano cada operación y cada transferencia (hasta el tráfico entre tarjetas, programado en la FPGA de cada una). Cambio de diseño: se renuncia al entrenamiento y al reajuste (eso lo hacen GPUs antes) para ser brutalmente bueno en **inferencia**, la parte que se repite todo el día.
- **Los números y su letra pequeña**: 3.000 M parámetros (Granite, cuantizado a 4 bits) en 16 tarjetas de un servidor 2U → 28.356 tokens/s, 672 W, <1 ms/token. El famoso 72,7× es frente a una **H100 con lote 1** (la foto desde el mejor ángulo); frente a L4 con lote 64 es 46,9× menos latencia; el «22×» que circula es de latencia, no de energía (25× en imágenes/joule vs GPU de 12 nm comparable). Las GPUs corrían con activaciones a 16 bits y potencia medida de forma aproximada.
- **Límites duros**: los 224 MB por chip obligan a repartir modelos grandes (GPT-3 20B → 104 tarjetas; 120B → 440, dos armarios); contexto largo roba usuarios (la cache KV comparte la memoria del chip); hay que cuantizar y reajustar el modelo en GPUs (hasta 2 semanas en 8 H100) antes de servirlo. El armario de 2025: 288 tarjetas, 115 petaops/s (INT4), 3,7 PB/s, 730 kg, refrigerado por aire (~10 kW por instancia de 8.000 M).
- **Estado comercial**: sin precio, sin ficha de producto, sin fecha; IBM vendió otro chip (Spyre/Accelerator, 5 nm) y ni lo menciona. La conclusión del video: quizá NorthPole nunca se compre, pero la idea de dejar los pesos «en la encimera» acabará en chips que sí se venden — y al consumidor le enseña a leer comparativas: ¿qué GPU, qué tamaño de lote, qué precisión y qué potencia se mide?

## Relacionado

- Conecta con frontera-industria-ia e informatica: arquitectura hardware vs ley de Moore, eficiencia de inferencia, comparado con las fuentes de GPU/Nvidia y IA local de la wiki.
- Cruza con ia-local: la lección de que el coste de la IA no depende solo del nodo de fabricación; posible concepto transversal «arquitectura de memoria en chips IA» junto a fuentes de microcontroladores.
