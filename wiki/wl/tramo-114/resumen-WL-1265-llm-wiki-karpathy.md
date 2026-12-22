# WL-1265 — La LLM Wiki de Karpathy, explicada por dentro (Chris Tech)
![Thumbnail](https://i.ytimg.com/vi/eirfonOgFU4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-15-la-llm-wiki-de-karpathy-explicada-por-dentro.md (YouTube eirfonOgFU4, canal Chris Tech, 2026-11-15, es-ES con subs manuales, 12:14).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — explica el patrón «LLM Knowledge Bases» de Karpathy (2 abril 2026, hilo en X + «archivo de idea» en GitHub para pegar en tu agente).

## Qué es

Explicación del patrón que Karpathy llama **LLM Wiki**: invertir el flujo de RAG. En lugar de que el modelo busque en documentos crudos en cada pregunta (NotebookLM, subida de archivos de ChatGPT), el modelo **construye y mantiene** una wiki de Markdown enlazada que se interpone entre el usuario y sus fuentes. Analogía central: RAG = interpretar (se procesa la fuente en cada pregunta); wiki = compilar (el trabajo caro se paga al ingerir, y luego se consulta el resultado). Obsidian es el IDE, el modelo el programador, la wiki el código.

## Conceptos clave

- **Tres capas**: fuentes crudas inmutables (verdad de referencia, nunca se editan) → wiki generada por el modelo (resúmenes, entidades, conceptos, comparativas, overview, síntesis) → esquema (AGENTS.md/CLAUDE.md con convenciones y pasos, ajustable con el uso).
- **Tres operaciones**: ingesta (una fuente puede tocar 10–15 páginas; Karpathy prefiere de una en una), consulta (responde citando páginas; si la respuesta es buena, se archiva como página nueva — también las preguntas se acumulan) y lint (contradicciones, páginas huérfanas, afirmaciones obsoletas, huecos).
- **Índice + registro cronológico de solo adición** como piezas mínimas; a escala de ~100 fuentes / cientos de páginas el índice basta sin infraestructura RAG (su wiki: ~100 artículos, ~400.000 palabras). Para escalar: `qmd`, buscador local de Markdown (keyword + vectorial + reranking, usable como servidor MCP).
- **Tesis de fondo**: lo que mata a las wikis es el coste de mantenimiento; un modelo no se aburre y puede tocar 15 archivos de una pasada, así que el mantenimiento baja a casi cero. El humano elige fuentes, dirige análisis y piensa; el modelo hace el resto. Conexión con el **Memex** de Vannevar Bush (1945): lo que Bush no resolvió es quién mantiene todo eso.
- **Riesgos (análisis del autor, no del documento)**: los errores también se acumulan (un mal resumen ingerido contamina lo posterior); el límite de escala del índice; el coste se paga al ingerir; la deriva (texto del modelo a partir de texto del modelo — cf. estudio de Nature 2024 sobre colapso de datos sintéticos recursivos); y el papel humano insustituible como condición de funcionamiento.

## Relacionado

- El propio repositorio llm-wiki es una implementación de este patrón (raw/, wiki/, index.md, log.md, dominios, lint).
- Contraste con RAG clásico: [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]].
