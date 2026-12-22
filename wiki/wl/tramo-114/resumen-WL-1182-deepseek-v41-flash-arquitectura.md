# WL-1182 — DeepSeek V4.1 Flash vs. el resto: ¿el fin de los LLM tradicionales? (CodeSimple)
![Thumbnail](https://i.ytimg.com/vi/ai0bifuwDOQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-19-deepseek-v4-1-flash-vs-el-resto-el-fin-de-los-llm-tradicionales.md (YouTube ai0bifuwDOQ, canal CodeSimple, 2026-09-19, ES con subs automáticos, 25:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** — disección técnica de arquitectura de transformer (memoria engram, codificador causal, CSA2, KHC de una pasada).

## Qué es

Disección técnica de la arquitectura de **DeepSeek V4.1 Flash**, que en mes y medio respecto de su predecesor introdujo tantas novedades que son «prácticamente dos modelos distintos». El video (CodeSimple) explica mecánica interna a partir del paper: el módulo **engram**, el **codificador-decodificador causal (CED)**, **CSA2**, el **indexador disperso jerárquico** y el **KHC de una sola pasada**.

## Conceptos clave

- **Módulo engram**: almacén separado del núcleo para **patrones locales recurrentes** — para cada token mira los 2, 3 y 4 anteriores como identificador (cubo con vector de 256 dimensiones). La explosión combinatoria de identificadores se comprime con **8 cabezas de hash por engram × 60 millones de filas** (vocabulario engram reducido a 99.920 tokens), con multiplicadores y XOR sobre primos grandes: máx. **384 millones de filas**; duplicado e inyectado en las capas 1 y 15 → los **196.000 millones de parámetros de memoria** listados en las notas del modelo. Los vectores son parámetros reales que aprenden durante el entrenamiento.
- **Sesgo inductivo ≠ programación**: decir «el engram memoriza patrones» describe el sesgo de la arquitectura, no una regla fija — el descenso de gradiente decide cómo se especializa cada componente. Idea repetida a lo largo del video.
- **Codificador causal (CED)**: DeepSeek reintroduce un codificador delante del decodificador (ruptura con el estándar GPT solo-decodificador desde 2017): el **preprocesamiento usa solo la mitad de las capas** (8.000M de parámetros activos vs 16.000M en decodificación). Basado en YOCO («cache once»), pero cada capa posterior mantiene además su propia proyección K/V aprendida sobre el estado oculto compartido de la capa media. Justificación empírica: en OpenRouter el uso real está dominado por tokens de entrada (prompt).
- **CSA2**: tres modos (completo / reindexado / reutilización) para que las capas de la segunda mitad reutilicen la caché K/V global sin reconstruirla, compensando la huella que reintrodujo el CED; ratio CSA 1:2 vs el 4:1 original de V4.
- **Indexador disperso jerárquico**: posiciones agrupadas en bloques de 8; conserva los 48 bloques con mayor puntuación (16.384 posiciones) como candidatos del reindexado, evitando recorrer todo el contexto.
- **KHC de una sola pasada**: optimización a nivel de **jerarquía de memoria de GPU** (HBM ~80 GB vs caché L2 ~50 MB vs registros ~256 KB por SM): el KHC original exige 20D transferencias por residuo (lecturas/escrituras HBM↔SM); la variante de una sola pasada reordena el álgebra (desplaza el coeficiente «a» un bloque atrás) para que una sola operación de núcleo reúna todas las variables, acercándose al límite inferior 2n+2d.
- **Resultado global**: caché K/V por token reducida de 389 KB (hace 3 años) a **890 bytes** (~437x); con la arquitectura 2017 y contexto de 1M, esa caché serían ~819 GB (~11 H100). El modelo corre a >100 tokens/s, pero el autor señala su **eficiencia de tokens** como el punto débil pendiente.

## Relacionado

- Continuación directa del video anterior del mismo canal sobre DeepSeek V4 (CSA/DSA, KHC original) citado en el propio raw.
- La jerarquía de memoria de GPU (HBM/SM/registros) conecta con el dominio informatica-teoria; la geopolítica de la destilación china aparece en WL-1180.
