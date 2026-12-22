# WL-1029 — NVIDIA elimina la RTX 5090… ¿Qué GPU deberías comprar AHORA? (Cognix)
![Thumbnail](https://i.ytimg.com/vi/SpPYUVjVaTg/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-17-nvidia-elimina-la-rtx-5090-que-gpu-deberias-comprar-ahora.md (YouTube SpPYUVjVaTg, canal Cognix, 2026-10-17, ES con subs automáticos, 23:57).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — hardware para IA local: GPU de consumo, memoria para inferencia de LLM locales, precios de mercado.

## Qué es

Análisis racional (anti-FOMO) del reporte no confirmado de que Nvidia termina la producción de la **RTX 5090** (chip GB202 pasando a la línea profesional). El autor confiesa casi caer en la compra impulsiva por el titular, lee el reporte hasta el final, hace las cuentas y la urgencia se convierte en vergüenza. Tesis: **comprá los gigabytes que usa tu contexto, no el nombre de la placa**.

## Conceptos clave

- **Por qué la placa es buena (ser justo antes)**: 32 GB únicos en consumo, **1.792 GB/s** de ancho de banda (vs. 1.008 de la 4090, 936 de la 3090), ~75 tokens/s corriendo Qwen 3 27B cuantizado a 4 bits (4090: 46; 3090: 40), y aguanta contexto de 128k tokens (26 GB necesarios).
- **El reporte**: dos filtradores afirman que Nvidia deja de vender toda la 5090 (incluidas versiones para China); la GeForce tope pasaría a ser una 5080 de 24 GB. No confirmado por Nvidia. La razón no es escasez artificial sino **asignación económica**: `no-IA` es <8% de los ingresos de Nvidia; las empresas de servidores compran la placa por pallets incluso a 5.000+ dólares porque la profesional equivalente cuesta 7.000-9.000 (RTX Pro 6000: 15.599; Pro 5500 con 84 GB).
- **Precios de mercado**: precio de lista 1.999 dólares; listado real en Amazon el 10-10: **7.443,99** (3,72× el precio de lista; 5.444,99 de más; **233 dólares por GB**); usada en eBay ~6.150. Usada 3090: ~1.460 (61 dólares/GB).
- **La frase «32 GB es el mínimo» es cierta y engañosa**: lo que ocupa el modelo es memoria de **contexto** — 22 GB con 64k tokens (lo sostiene una de 24), 26 con 128k, ~34 con 256k. Se compran gigabytes para el contexto real de uso.
- **Alternativas**: par de 5060 Ti 16 GB (1.450 dólares, 32 GB totales): 72 tokens/s con motor de predicción multi-token pero **22 tokens/s sin él** y 448 GB/s cada una — la velocidad depende del motor, no solo del silicio. Radeon AI Pro R9700 de AMD (32 GB, lista 1.299, real ~1.700): 32 tokens/s (111 con multi-token). Intel Arc Pro B70 (32 GB, lista 959): 608 GB/s. 3090 usada de 24 GB: 40 tokens/s, y con contexto 64k (34,6) **supera** a la 5090 (26) — la placa más vieja gana con contexto grande.
- **Amortización**: 5090 a 7.443,99 ÷ plan de IA de 20 dólares/mes = **372 meses (31 años)** para pagarse sola; el par de 5060 Ti = 6 años. «31 años es más de lo que le he confiado a cualquier hardware».
- **Conclusiones por caso**: si la placa es tu ingreso, comprá ahora (el que espera espera 1-2 años hasta fines de 2027-28 y una tope que igual tendrá 32 GB); si ya tenés una, cuídala (pasó a ser el activo a proteger); si te habías tentado por el titular, no — más de 5× el dinero por menos del doble de velocidad no es ganga. Contraste con DGX Spark (128 GB, subió a 6.950; versión 64 GB a 4.999). Nota de estafas: 42 compradores de Amazon pagaron 999 por una 5090 y recibieron una riñonera.

## Relacionado

- «Par con» ia-local/: misma decisión de hardware para inferencia local (GPU vs. alternativas, tokens/s como métrica) que en las fuentes de Ollama/modelos locales.
- Cruza con estafas-y-consumidor (compra impulsiva por FOMO, vendedores terceros, riñoneras con 0 GB).
