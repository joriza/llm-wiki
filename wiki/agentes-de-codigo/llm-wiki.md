# LLM Wiki — la IA que no busca en tus documentos: los mantiene

- **Tipo**: página de concepto (sede canónica del patrón).
- **Dominio**: `agentes-de-codigo/`.
- **Creada**: 2026-12-05 (consolidación T63 relevo 3, tramo 112 — PRIORIDAD 1 de cableado: el patrón con el que está construida ESTA wiki).
- **Fuente canónica**: [[resumen-WL872-llm-wiki-karpathy-chris-tech]] (Chris Tech, parte 1 — la explicación del hilo «LLM Knowledge Bases» de Andrej Karpathy, 2-abr-2026, publicado como «archivo de idea» para pegar en tu propio agente, no como aplicación).
- **Aplicaciones en la wiki**: [[resumen-WL846-ia-te-va-a-reemplazar-que-hacer-soy-dalto]] (WL-846 — los 3 agentes con la wiki como fuente de verdad y ahorro de tokens) · [[resumen-WL849-shirudo-escudo-ia-kernel-pelado-nerd]] (WL-849 — el flujo agéntico genera→testea→aplica contra la fuente de verdad) · [[resumen-WL871-software-30-karpathy-chris-tech]] (WL-871 — AGENTS.md/autoresearch/program.md: «estás programando los archivos Markdown»; la amnesia parcheada con memoria en archivos de texto) · [[obsidian-memoria-agentes]] (la sede histórica del patrón en este repositorio) · esta misma wiki (ver «Implementación de referencia»).

## Qué propone (contra RAG)

RAG (2020; NotebookLM, subida de archivos de ChatGPT) hace que el modelo **redescubra el conocimiento desde cero en cada pregunta** — «si una respuesta necesita juntar cinco documentos, los recompone cada vez. Nada se acumula». La LLM Wiki invierte el flujo: el modelo **lee, extrae, integra y mantiene** una wiki de Markdown enlazados que se sitúa entre la persona y sus fuentes. La analogía de Karpathy: **Obsidian es el entorno de desarrollo; el modelo es el programador; la wiki es el código — tú casi nunca la escribes, la lees**. RAG ≈ interpretar; la wiki ≈ compilar (el trabajo caro se hace al entrar cada documento).

## Las 3 capas

1. **Fuentes en bruto** — inmutables, la verdad de referencia: el modelo las lee, jamás las modifica.
2. **La wiki** — resúmenes por fuente, páginas de entidades y conceptos, comparativas, visión general, síntesis.
3. **El esquema** (CLAUDE.md/AGENTS.md) — organización, convenciones y pasos por tarea: «lo que convierte al modelo en un mantenedor disciplinado y no en un chatbot genérico»; se ajusta con el uso.

## Las 3 operaciones

- **Ingesta**: leer, comentar lo principal con la persona, escribir el resumen, actualizar el índice, revisar entidades/conceptos afectados, registrar — «una sola fuente puede tocar entre diez y quince páginas»; preferible una-en-una (también se puede por lotes).
- **Consulta**: responder citando páginas; **el truco que cierra el círculo: si la respuesta es buena, se archiva como página nueva — también las preguntas se acumulan**.
- **Lint**: chequeo de salud — contradicciones, afirmaciones viejas, páginas huérfanas, conceptos sin página, huecos investigables («los modelos son bastante buenos sugiriendo nuevas preguntas»).

## Las 2 piezas pequeñas

**Índice** (cada página con enlace y resumen de una línea, leído primero al responder; suficiente hasta ~100 fuentes/~400.000 palabras — la wiki de Karpathy) y **registro cronológico de solo-adición** (fecha + tipo de operación, filtrable desde la terminal). La wiki entera es un **repositorio git** con historial y ramas; a mayor escala, un buscador local (qmd: keyword+vectorial+rerank, MCP para agentes).

## El argumento de fondo

«La gente abandona las wikis porque el coste de mantenerlas crece más deprisa que su valor. Un modelo no se aburre ni olvida una referencia cruzada y puede tocar quince archivos de una pasada» — si el mantenimiento cuesta casi cero, la wiki sigue viva. Genealogía: el **Memex** de Vannevar Bush (1945) — «lo que Bush no resolvió es quién mantiene todo eso; eso lo hace el modelo». Reparto: la persona elige fuentes, dirige el análisis, pregunta y piensa; el modelo, todo lo demás.

## Los 5 riesgos que Karpathy no trae (análisis de Chris Tech — la contraparte necesaria)

1. **Los errores se acumulan igual que los aciertos** — en RAG el error muere con la respuesta; en la wiki se vuelve base de lo posterior. Defensa: fuentes inmutables, citas por página, lint — «pero alguien tiene que mirar».
2. **Escala**: el índice basta hasta ~100 fuentes; más allá vuelve la infraestructura que se quería evitar («por la puerta de atrás») — y la información en medio de contexto largo se usa peor.
3. **Coste al ingerir** (10-15 páginas por fuente): compensa en bases personales que crecen despacio, no a miles de documentos/día.
4. **Deriva**: texto-del-modelo-a-partir-de-texto-del-modelo (Nature 2024: el entrenamiento recursivo con datos sintéticos degrada) — anclar en las fuentes originales.
5. **El papel de la persona** no es un detalle: es la condición — «si te limitás a echar documentos y no leés nunca la wiki, tenés una base que nadie ha comprobado».

## Implementación de referencia

**Este repositorio implementa el patrón operación por operación**: `AGENTS.md` (esquema), `raw/` (fuentes inmutables) + `wiki/` (páginas de fuente/concepto/entidad) + `index.md` (índice) + `log.md` (registro de solo-adición), ingesta individual por defecto (completa: resumen + concepto + entidad + índice + registro) vs por lotes con consolidación aplazada, lint bajo demanda (contradicciones, huérfanas, enlaces cruzados), git como historial, y respuestas valiosas que se archivan como páginas. La wiki de Karpathy (~100 artículos, ~400.000 palabras) y esta wiki son instancias independientes del mismo patrón — la coincidencia es el mejor indicador de que el patrón es el óptimo natural para «segundo cerebro mantenido por agentes».

## Ver también

[[agentes-de-codigo]] (el patrón en modo desarrollo: WL-846/849) · [[obsidian-memoria-agentes]] (sede histórica) · [[chris-tech]] (el canal que lo documenta) · [[delegacion-cognitiva-ia]] (el mantenimiento delegado como caso general) · [[ia-seguridad]]/[[soberania-computacional]] (procedencia y posesión del conocimiento).

## WL-611 (tramo 98, 2026-12-05, T70)

WL-611 ([[resumen-WL611-rsc-brain-llm-wiki-vs-rag-eric-risco]], agentes-de-codigo/) — Eric Risco: LLM Wiki vs RAG — la fuente del tramo 98 que anticipa el patrón LLM Wiki (WL-872 lo documenta completo). Es la 1.ª fuente del corpus en el tema. Cruza [[obsidian-memoria-agentes]].
