# WL-961 — Gemma 4 E4B: ¿es realmente más inteligente que el E2B? (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/NYcH2wHmzNQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-05-gemma-4-e4b-es-realmente-mas-inteligente-que-el-e2b.md (YouTube NYcH2wHmzNQ, canal Nichonauta, 2026-09-04, español con subs automáticos, 07:27).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/**.

## Qué es

Segunda parte de la prueba de la familia **Gemma 4** del mismo canal: el **E4B** (doble de parámetros que el E2B ya probado) sometido a las mismas instrucciones para verificar si el aumento de tamaño se traduce en inteligencia medible.

## Ficha técnica

- GGUF oficial de Google con **QAT** (cuantizado a 4 bits): Q4_K_XL + mmproj de visión F16 + **MTP** de 60 MB para acelerar tokens; total **4.9 GB** en disco, ~**6.1 GB** en RAM con contexto completo.
- Multimodal: texto, **imagen, video y audio** como entrada; +140 idiomas; uso de herramientas; cadena de razonamiento activada; parámetros de muestreo recomendados por Google.
- Velocidad: **~120 tokens/s** con razonamiento activo y **>140 tokens/s** en código (el MTP predice mejor en código). Funciona bien tanto en GPU como en CPU — modelo notablemente optimizado.

## Conceptos clave

- **Metodología**: mismas cuatro pruebas del video del E2B, sin dependencias ni uso agéntico — evaluar inteligencia de resolución de problemas, no benchmarks.
- **Resultados por prueba vs E2B**:
  - *Landing page*: claramente mejor que la del E2B (que flaqueó aquí), aunque lejos de ser profesional.
  - *Calculadora*: perfectamente funcional (78−8=70, ×2=140, /2=71, borrado OK); único detalle estético, un botón del doble de tamaño.
  - *Reloj analógico*: bastante mejor que el E2B (que lo hizo funcional pero mal pintado); tema claro/oscuro OK, aunque varios números quedan mal ubicados.
  - *Simulación de fluidos*: correcta con gravedad y colisiones; permite ajustar número de partículas, crear partículas con clic y modificar la gravedad en vivo — notable para un modelo pequeño.
- **Visión probada**: descripción de imagen coherente manteniendo buena velocidad incluso con entrada multimodal.
- **Conclusión**: la mejora del E4B sobre el E2B **se nota** en pruebas simples; el E2B no queda atrás pero el doble de tamaño aporta inteligencia real, no solo capacidad. Queda abierto el siguiente paso del canal: el E12B (3× y 6× los tamaños de E4B/E2B), ¿escala la inteligencia como el tamaño?

## Relacionado

- [[resumen-WL-957-spark-x25-4b-vs-gemma-qwen]] — el Spark X2.5 4B, también «superior según marketing», no supera ni al E2B cuantizado en estas mismas pruebas; junto con este video forman el par de validación del canal.
