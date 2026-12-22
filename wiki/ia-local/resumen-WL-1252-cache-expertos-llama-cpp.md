# WL-1252 — Esta nueva caché hace que la IA local sea 2 veces más rápida (Cognix)
![Thumbnail](https://i.ytimg.com/vi/Ac_imYXldYo/hqdefault.jpg)

- **Fuente original**: raw/ia-local/2026-10-13-esta-nueva-cache-hace-que-la-ia-local-sea-2-veces-mas-rapida.md (YouTube Ac_imYXldYo, canal Cognix, 2026-10-13, ES con subs automáticos, 11:12).
- **Dominio**: `ia-local/` — inferencia local de MoE en hardware de consumo (decisión en consolidación).

## Qué es

Explicación del **caché de expertos calientes** (hot expert cache) integrado en llama.cpp (7 de octubre): usa la VRAM sobrante como caché LRU de los expertos MoE que se piden con más frecuencia, en vez de asignar memoria por capas completas. Permite correr modelos MoE más grandes que la VRAM a más del doble de velocidad.

## Conceptos clave

- **El problema**: en un MoE (p. ej. Qwen 3.8 Flash Next: 512 expertos, 10 activados por token) los pesos totales suelen superar la VRAM; llama.cpp mantiene el resto en RAM del sistema. Aunque la GPU sea rapidísima, los expertos elegidos por el enrutador que residen en RAM llegan por PCIe y la GPU espera: el cuello de botella real es el ancho de banda de la RAM/CPU↔GPU.
- **La idea**: dejar de preguntar «qué capas van a la GPU» y reservar parte de la VRAM como caché de **expertos individuales**. Funciona porque hay fuerte **localidad temporal**: los expertos usados hace poco vuelven a usarse (una lista fija de «populares» falla: la distribución a largo plazo es dispersa). Análisis de ~54.000 registros de enrutamiento: caché LRU de 64 expertos/capa → ~67% de aciertos; 128 → ~81%.
- **Cifras oficiales** (Qwen 3.8 Flash Next Q4_0, ~94 GB): RTX 4090 de 25 a 40,7 tok/s (×1,62 con ~6,4 GB de caché); RTX 5090 de 30,8 a 67,8 tok/s (×2,2 con ~18,6 GB de caché, ~89% de aciertos).
- **Fork multi-GPU**: reparte la caché por todo el modelo, mantiene ~100 expertos/capa listos, solapa CPU y GPU. Con 2× RTX 3090 + 125 GB DDR4: modelo MoE de 132 GB de 4 a 10 tok/s (×2,5); Qwen 3.8 Flash Next de 28 a 47 tok/s, y ~60 con decodificación especulativa MTP.
- **Límites**: no es universal. Si el modelo cabe entero en VRAM o es denso, no aporta nada; el procesamiento del prompt puede incluso empeorar (subir expertos por PCIe). La versión oficial apunta a lotes pequeños y una sola GPU; la multi-GPU sigue siendo fork experimental.
- **Cambio de paradigma**: la memoria de inferencia se vuelve **jerárquica** (SSD→RAM→VRAM con cachés en cada salto, como la jerarquía de memoria clásica). La pregunta deja de ser «¿entra el modelo en mi GPU?» y pasa a ser «¿puede el motor predecir qué partes necesitan estar ahora en la GPU?».

## Relacionado

- WL-1254: Qwen 3.8 Flash Next y su tabla de engramas fuera de la VRAM — misma filosofía desde el diseño del modelo.
- Jerarquía de memoria en la wiki de informática; streaming de expertos desde SSD (Strata, SlotStream).

**Cruces (consolidación tramo 114, 2026-12-22)**: [[memoria-jerarquica-inferencia]].
