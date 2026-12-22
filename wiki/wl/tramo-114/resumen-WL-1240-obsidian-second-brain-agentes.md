# WL-1240 — Obsidian es increíble: Apréndelo ahora gratis con certificado incluido (HolaMundo)
![Thumbnail](https://i.ytimg.com/vi/SQUiLmKH5Cc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-22-obsidian-es-increible-aprendelo-ahora-gratis-con-certificado-incluido.md (YouTube SQUiLmKH5Cc, canal HolaMundo, 2026-09-22, es/subs automáticos es, 61:00).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — curso de Obsidian como sistema de gestión del conocimiento (vault, Markdown, grafo, plugins) con segundo nivel de integración con agentes de IA.

## Qué es

Curso de ~1 hora de Nicolás Schurmann sobre Obsidian, presentado no como "reemplazo de Notion" sino como infraestructura para construir un **sistema de gestión del conocimiento** (no una base de datos): acumular, mantener, recuperar, podar y conectar información propia, primero para el usuario y después para sus **agentes de IA**. Recorre instalación, Markdown, vaults, metodología Second Brain y el patrón LLM Wiki.

## Conceptos clave

- **El problema real**: la información se fragmenta (Notion, Drive, chats con ChatGPT, notas sueltas) y guardar no equivale a recuperar; a escala de miles de notas, pegarlas a un chat con LLM deja de escalar porque el contexto se agota. La solución es una **base de conocimiento estable, consultable, organizada y actualizada** que también sirva a los agentes, evitando repetirles convenciones y decisiones de cada proyecto.
- **Obsidian**: trabaja sobre archivos **Markdown** en un *vault*, que es simplemente un directorio local (textos, imágenes, PDFs). Sin nube obligatoria ni formato privativo: si se abandona la herramienta, los datos siguen ahí. Sincronizar cuesta desde 4 USD/mes (Obsidian Sync), pero hay alternativas (Git). Privacidad por diseño → compatible con **modelos locales** (Qwen, Gemma) vía plugin de chat tipo VS Code.
- **Markdown básico**: títulos con `#`, separadores `---`, cursiva/negrita/tachado, listas anidadas, checklists, citas, código inline y bloques con resaltado de lenguaje, tablas con alineación, modo fuente (*source mode*) para editarlas a mano.
- **Vínculos**: `[[nota]]`, alias con `|`, enlaces a encabezados con `#heading`, enlaces externos. Grafo visual de conexiones, canvas (pizarras libres), vistas/tablas, propiedades y metadatos, y ecosistema de plugins (calendario, Kanban, tareas).
- **Second Brain (Tiago Forte)**: ciclo **CODE** — Capturar, Organizar, Destilar, Expresar — con filtro permanente «¿lo voy a usar? ¿cuándo?». Organización **PARA**: *Projects* (con fecha de fin), *Areas* (responsabilidades perpetuas), *Resources* (interés futuro sin agenda), *Archive* (cerrado). Un `inbox/` numerado `00` como punto único de volcado, incluido vía *daily notes*.
- **Agentes sobre el vault**: se abre el agente de terminal (Claude Code, Codex, OpenCode, Pi — "da exactamente lo mismo") en el directorio del vault con un prompt que codifica la metodología PARA; el agente crea notas en `inbox/`, y bajo petición las clasifica, fusiona y enlaza, generando también archivos de instrucciones persistentes (reglas, formato de nota, convenciones, destilación progresiva). Tres niveles: humano escribe/lee; agente escribe y humano lee; humano conversa y el agente escribe/consulta (sistema RAG).
- **LLM Wiki (Andréj Karpathy)**: patrón de conocimiento personal para copy-pastear al agente — el agente guarda y lee notas Markdown, con operaciones de *ingesta* (leer fuente → discutir → página de resumen → índice → entidades → log), *query* (buscar páginas, sintetizar con citas) y *link/lint* periódico (contradicciones, páginas huérfanas, conceptos sin página). Casos de uso: aprendizaje (patrones de software), salud (métricas de wearables con avisos proactivos), productividad (pomodoro integrado), coordinación de equipos (lectura de Slack/Discord/WhatsApp).

## Relacionado

- Es literalmente la metodología sobre la que está construida esta wiki (proyecto llm-wiki): misma operación de ingesta, índice, log y lint. **Par directo** — sirve como fuente externa que describe el patrón desde la perspectiva de un creador de contenido.
- Cruza con [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]]: mismo eje "conocimiento local + RAG + modelos locales".
- Consolidación aplazada: entidad Karpathy / Second Brain / PARA, concepto LLM Wiki.
