# WL-1109 — El secreto detrás de ChatGPT: ¿qué es un motor de inferencia? (CodeSimple)

![Thumbnail](https://i.ytimg.com/vi/HwNaAPvs31I/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-12-el-secreto-detras-de-chatgpt-que-es-un-motor-de-inferencia.md (YouTube HwNaAPvs31I, canal CodeSimple, 2026-10-12, ES con subs automáticos, 12:08).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — infraestructura de IA: el ecosistema de motores de inferencia y su historia (2023–hoy).

## Qué es

Explicación divulgativa de la capa invisible de la IA: el **modelo** es solo un archivo de números (la partitura); el **motor de inferencia** es el software que lo ejecuta (el músico). La inferencia es la segunda vida de una IA — cada respuesta, millones de veces al día — y de ese motor dependen la latencia, el coste y si un modelo cabe en un portátil o exige un centro de datos. En el "edificio de tres plantas" (chips / motor / modelo), el motor es la planta media que conecta las otras dos.

## Los cuatro motores y sus preguntas

- **llama.cpp** (Georgi Gerganov, marzo 2023): *¿cómo lo ejecuto con lo que ya tengo?* Aprovecha GPU, CPU, RAM y disco; compresión de precisión (cuantización, la "enciclopedia de bolsillo") y carga perezosa desde disco en vez de copiar el modelo entero a memoria. Resultado: LLMs corriendo en móviles; base de la IA local y de muchas apps domésticas.
- **vLLM** (Universidad de Berkeley, junio 2023): *¿cómo atiendo a miles de usuarios con las mismas máquinas?* El problema eran los KV cache ("los apuntes" de cada conversación), que podían ocupar tanto como el modelo; la reserva estática desperdiciaba 60–80% de memoria. Solución: **PagedAttention**, memoria en bloques pequeños tipo archivador de anillas, más scheduling continuo (telesilla) en vez de tandas (autobús).
- **SGLang**: *¿cómo evito repetir trabajo?* Guarda y reutiliza los prefijos comunes (las mismas instrucciones de sistema de todas las sesiones) en estructura de árbol (radix cache), podando hojas poco usadas; hasta **6,4×** más rápido cuando las peticiones comparten comienzos — el asterisco: si no se parecen, nada que reaprovechar.
- **TensorRT-LLM (NVIDIA)**: *¿cómo exprimo mis propios chips?* Fabricante del hierro y dueño del motor; su ventaja es conocer el silicio por dentro, su límite que solo corre en sus GPUs. Patrón: cada cambio de moda en IA (2017, ~2020, 2023 con LLMs) trae su motor nuevo de NVIDIA.

## Estado y tendencias

- Las ideas convergen: hoy casi todos cuantizan, gestionan memoria paginada y reutilizan prefijos; la diferencia está en el problema de nacimiento de cada uno.
- Presiones actuales: **agentes** (conversaciones larguísimas con KV cache que crece sin parar) y arquitecturas de modelos cada vez más heterogéneas (DeepSeek, Kimi, Meta, MiniMax) que obligan a reescribir los motores. Cuando una IA es "lenta o cara", muchas veces el atasco no está en el modelo sino en quién lo toca y con qué instrumento.

## Relacionado

- Cruza con la línea ia-local/ de la wiki (Ollama y derivados usan llama.cpp como backend) y con FAV-419 (stack RAG local).
- Par conceptual con fuentes de frontera-industria-ia/ sobre costes de IA y hardware (vLLM/PagedAttention como estándar de facto en servidores).
