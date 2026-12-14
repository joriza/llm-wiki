# WL-872 — La LLM Wiki de Karpathy, explicada por dentro
![Thumbnail](https://i.ytimg.com/vi/eirfonOgFU4/hqdefault.jpg)

- **Fuente original (raw)**: `raw/wl/tramo-112/2026-11-15-la-llm-wiki-de-karpathy-explicada-por-dentro.md`
- **Video**: https://www.youtube.com/watch?v=eirfonOgFU4
- **Canal**: Chris Tech (4.ª fuente — parte 1 de la serie; subtítulos MANUALES es-ES)
- **Publicado**: 2026-11-15 · **Duración**: 12:14 · **Idioma**: es (subtítulos manuales)
- **Dominio destino previsto**: agentes-de-codigo/ — **junto a [[llm-wiki]]/[[obsidian-memoria-agentes]]: es el patrón fundacional de ESTA wiki**

## Qué trata

La explicación del hilo de Karpathy «LLM Knowledge Bases» (X, 2-abr-2026, versión mejorada el 4-abr como **«archivo de idea»**: un documento de texto en GitHub pensado para pegarlo en tu propio agente, no una aplicación) invertir el RAG: que la IA no busque en tus documentos sino que los escriba, ordene y mantenga en una wiki enlazada — **exactamente el patrón con el que está construida esta wiki**.

## Contenido

- **Contra qué**: RAG (paper 2020; NotebookLM, subida de archivos de ChatGPT) — «el modelo redescubre el conocimiento desde cero en cada pregunta; si una respuesta necesita juntar cinco documentos, los recompone cada vez. Nada se acumula».
- **La propuesta**: una capa en medio — wiki de Markdown enlazados que el modelo construye y mantiene al ingerir cada fuente: actualiza páginas de personas/conceptos, señala contradicciones, revisa síntesis. «La wiki es un artefacto persistente que se acumula». Analogía: **Obsidian = IDE; el modelo = programador; la wiki = el código — tú casi nunca la escribes, la lees**. RAG ≈ interpretar; la wiki ≈ **compilar** (el trabajo caro se hace al entrar cada documento).
- **Las 3 capas**: (1) fuentes en bruto — **inmutables**, la verdad de referencia (el modelo las lee, jamás las modifica); (2) la wiki — resúmenes por fuente, páginas de entidades y conceptos, comparativas, visión general, síntesis; (3) **el esquema** (CLAUDE.md/AGENTS.md): cómo está organizada la wiki, convenciones, pasos por tarea — «lo que convierte al modelo en un mantenedor disciplinado y no en un chatbot genérico»; se ajusta con el uso.
- **Las 3 operaciones**: **ingesta** (lee, comenta contigo lo principal, escribe resumen, actualiza índice, revisa entidades/conceptos afectados, apunta en el registro — «una sola fuente puede tocar entre diez y quince páginas»; preferencia por una-en-una aunque se puede por lotes); **consulta** (busca páginas, responde citándolas; **el truco que cierra el círculo: si la respuesta es buena, se guarda como página nueva — también tus preguntas se acumulan**); **lint** (chequeo de salud: contradicciones, afirmaciones viejas, páginas huérfanas, conceptos sin página, huecos investigables; los modelos son «bastante buenos sugiriendo nuevas preguntas»).
- **Las 2 piezas pequeñas**: **índice** (cada página con enlace y resumen de una línea, leído primero al responder) y **registro cronológico de solo-adición** (fecha + tipo de operación, filtrable desde terminal). A escala moderada (~100 fuentes, cientos de páginas) el índice basta y evita la infraestructura de embeddings — la wiki de Karpathy: ~100 artículos, ~400.000 palabras; más allá, buscador (**qmd**: local, keyword+vectorial+rerank, MCP para agentes); complementos: recortador web→Markdown, grafo de Obsidian, y la wiki como **repositorio git** con historial y ramas.
- **El argumento de fondo (la parte más valiosa)**: lo difícil de una base de conocimiento no es leer ni pensar, es **el mantenimiento** — «la gente abandona las wikis porque el coste de mantenerlas crece más deprisa que su valor. Un modelo no se aburre ni olvida una referencia cruzada y puede tocar quince archivos de una pasada». Reparto: persona elige fuentes, dirige el análisis, pregunta y piensa; el modelo, todo lo demás. Genealogía: **el Memex de Vannevar Bush (1945)** — «lo que Bush no resolvió es quién mantiene todo eso; eso lo hace el modelo». Y la idea adicional del hilo original: generar datos sintéticos de la wiki para fine-tuning (conocimiento en pesos) + «ve hueco para un producto de verdad».
- **Lo que NO dice (análisis del propio canal, con fuentes donde las hay) — 5 riesgos**: (1) **los errores se acumulan igual que los aciertos** (en RAG el error muere con la respuesta; en la wiki se vuelve base de lo posterior — la defensa es el diseño: fuentes inmutables, citas, lint — «pero alguien tiene que mirar»); (2) **escala** (el límite del índice ~100 fuentes; pérdida en medio de contexto largo — «parte de la infraestructura que querías evitar vuelve por la puerta de atrás»); (3) **coste** (se paga al ingerir, no al preguntar — 10-15 páginas por fuente; compensa en bases personales que crecen despacio, no a miles de documentos/día); (4) **deriva** (texto-del-modelo-a-partir-de-texto-del-modelo; Nature 2024: entrenar recursivamente con datos sintéticos degrada — «hace falta anclar en las fuentes originales»); (5) **el papel de la persona** — «si te limitas a echar documentos y no lees nunca la wiki, tienes una base que nadie ha comprobado; el pensamiento del lado humano no es un detalle: es la condición para que funcione».

## Notas críticas

- Fuente de máxima relevancia para ESTA wiki: el patrón descrito (3 capas fuentes/wiki/esquema, ingesta/consulta/lint, índice, registro de solo-adición, git, fuentes inmutables, respuestas-que-se-archivan, lint de contradicciones/huérfanas) **coincide operación por operación con el protocolo de este repositorio** (AGENTS.md, wiki/, index.md, log.md, lint, ingesta individual por defecto vs lotes con consolidación aplazada). El canal añade honestamente los 5 riesgos que el documento de Karpathy no trae — y que esta wiki ya gestiona parcialmente (fuentes en raw/ inmutables, citas, lint bajo demanda; pendiente: límite de escala del índice y la deriva). Subtítulos manuales, sin garbiñeos. Sin patrocinios.

## Cruces

- **La sede canónica del patrón LLM Wiki**: refuerza la página del patrón (ya con WL-611/614/620/624 + WL-846/849/871 como aplicaciones) — **×4+ aplicaciones, umbral sobradamente cerrado**; el encargo mismo la marca afín a [[agentes-de-codigo]]. Cruza [[obsidian-memoria-agentes]] (sede del patrón) y Memex (genealogía con WL-871 «llms.txt» como contra-ejemplo de Web-for-agents). Los riesgos (errores acumulados, deriva) dialogan con WL-869 (alucinación=probabilidad) y WL-863 (incertidumbre). Previsto agentes-de-codigo/ — prioridad de cableado en consolidación.

## Cableado

Sede del patrón: [[llm-wiki]] (creada en esta consolidación como página canónica, con esta fuente como origen); entidad [[chris-tech]] (parte 1).
