# La LLM Wiki de Karpathy, explicada por dentro

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=eirfonOgFU4)
- **Canal**: Chris Tech
- **Publicado**: 2026-11-15
- **Recopilado**: 2026-12-05
- **Idioma**: es-ES (subtítulos manuales es-ES (manual), transcripción literal)
- **Duración**: 12:14

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Si le pasas tus documentos a una IA y le haces una pregunta, la IA vuelve a leerlos desde cero cada vez. No aprende nada de la pregunta anterior. Andrej Karpathy propone darle la vuelta: que la IA no busque en tus apuntes, sino que los escriba, los ordene y los mantenga al día.

[00:18] Lo llama una «LLM Wiki», y en este vídeo vamos a ver qué es exactamente, cómo funciona por dentro y dónde se puede romper. Primero, quién lo dice. Andrej Karpathy fue miembro fundador de OpenAI, dirigió la inteligencia artificial de Tesla de 2017 a 2022 y diseñó el primer curso de aprendizaje profundo de Stanford.

[00:39] Cuando cuenta cómo trabaja, mucha gente técnica le presta atención. El 2 de abril de 2026 publicó en X un hilo titulado «LLM Knowledge Bases», bases de conocimiento con modelos de lenguaje. Contaba algo que le estaba resultando muy útil: usar modelos de lenguaje para construir bases de conocimiento personales sobre los temas que investiga.

[01:01] Y añadía un detalle revelador: una buena parte de los tokens que gasta ya no va a manipular código, sino a manipular conocimiento. El hilo se movió muchísimo. Dos días después, el 4 de abril, publicó una versión mejorada, y no la publicó como código ni como aplicación.

[01:18] La publicó como lo que él llama un «archivo de idea»: un documento de texto, en GitHub, pensado para copiarlo y pegarlo en tu propio agente de IA. Su razonamiento es que, con agentes capaces de programar, ya tiene menos sentido compartir la aplicación concreta: compartes la idea y el agente de cada uno la adapta y la construye.

[01:39] Esto, por cierto, ya es interesante por sí solo. No hay repositorio que instalar ni librería que actualizar. Hay un texto que describe un patrón, y la implementación la escribe tu agente. Para entender lo que propone, hay que entender contra qué lo compara.

[01:53] Hoy, la forma habitual de que un modelo responda sobre tus documentos es lo que se llama RAG, generación aumentada con recuperación. El término viene de un artículo de 2020: el modelo, antes de responder, busca fragmentos relevantes en un índice externo y los usa como contexto.

[02:11] Karpathy pone como ejemplos NotebookLM, la subida de archivos de ChatGPT y la mayoría de sistemas RAG. Su crítica es concreta: en ese esquema, el modelo redescubre el conocimiento desde cero en cada pregunta. Si una respuesta necesita juntar cinco documentos, el modelo encuentra los fragmentos y los recompone cada vez.

[02:31] Nada se acumula. La alternativa es meter una capa en medio. En lugar de buscar en los documentos originales al responder, el modelo va construyendo y manteniendo, poco a poco, una wiki: un conjunto de archivos Markdown enlazados entre sí, que se sitúa entre tú y tus fuentes.

[02:48] Cuando llega un documento nuevo, el modelo no se limita a guardarlo. Lo lee, extrae lo importante y lo integra en la wiki que ya existe: actualiza las páginas de personas, de conceptos y de temas, señala dónde el dato nuevo contradice algo anterior y revisa las síntesis.

[03:05] Karpathy lo resume en una frase: la wiki es un artefacto persistente que se acumula. Las conexiones ya están hechas. Las contradicciones ya están señaladas. Cuando preguntas, el trabajo de síntesis ya está adelantado. Y propone una analogía que a cualquiera que programe le sonará: Obsidian, el editor de notas, es el entorno de desarrollo; el modelo es el programador, y la wiki es el código.

[03:30] Tú no escribes la wiki, o casi nunca. Tú la lees. La escribe el modelo. Si lo pensamos como programadores, RAG se parece a interpretar: cada pregunta procesa las fuentes en crudo. La wiki se parece más a compilar: el trabajo caro se hace una vez, al entrar cada documento, y luego se consulta el resultado.

[03:50] Vamos a lo concreto. El patrón tiene tres capas. La primera son las fuentes en bruto: artículos, documentos, notas, transcripciones. Es tu material de partida y es inmutable: el modelo las lee, pero nunca las modifica. Esa es la verdad de referencia.

[04:06] La segunda es la wiki: las páginas que genera el modelo. Resúmenes de cada fuente, páginas de entidades y de conceptos, comparativas, una visión general y una síntesis. Esta capa es entera del modelo. La tercera es el esquema.

[04:22] Es un documento de configuración, del tipo de un CLAUDE.md o un AGENTS.md, que le dice al modelo cómo está organizada la wiki, qué convenciones sigue y qué pasos dar en cada tarea. Según Karpathy, el esquema es lo que convierte al modelo en un mantenedor disciplinado y no en un chatbot genérico.

[04:41] Y no está escrito en piedra: tú y el modelo lo vais ajustando con el uso. Sobre esas tres capas, hay tres operaciones. La primera es la ingesta. Añades una fuente y le pides al modelo que la procese. El modelo la lee, comenta contigo lo principal, escribe una página de resumen, actualiza el índice, revisa las páginas de entidades y conceptos afectadas y apunta lo que ha hecho en un registro.

[05:05] Según el documento, una sola fuente puede tocar entre diez y quince páginas de la wiki. Karpathy dice que prefiere ingerir las fuentes de una en una y seguir el proceso de cerca, aunque también se puede hacer por lotes.

[05:17] La segunda es la consulta. Le preguntas algo a la wiki. El modelo busca las páginas relevantes, las lee y responde citándolas. La respuesta puede ser texto, una tabla comparativa, una presentación o un gráfico. Y aquí está el truco que cierra el círculo: si la respuesta es buena, se guarda en la wiki como una página nueva.

[05:37] Así, también tus preguntas se acumulan, no solo tus fuentes. La tercera es el mantenimiento. Karpathy la llama lint, como las herramientas que revisan el código en busca de errores. De vez en cuando, le pides al modelo un chequeo de salud de la wiki: contradicciones entre páginas, afirmaciones que se han quedado viejas, páginas huérfanas sin enlaces, conceptos que se mencionan pero no tienen página propia y huecos que se podrían cubrir con una búsqueda en la web.

[06:04] En el hilo original añade que los modelos son bastante buenos sugiriendo nuevas preguntas que investigar. Faltan dos piezas pequeñas que hacen que todo esto sea manejable. La primera es un índice, un archivo que lista cada página con un enlace y un resumen de una línea, agrupadas por categoría.

[06:22] El modelo lo actualiza en cada ingesta y lo lee primero al responder. La segunda es un registro cronológico, al que solo se añaden entradas: cada ingesta, cada consulta y cada revisión. Si cada entrada empieza igual, con la fecha y el tipo de operación, se puede filtrar con las herramientas de siempre de la terminal.

[06:40] Y aquí viene un dato que llama la atención. Karpathy dice que, a escala moderada, con unas cien fuentes y unos cientos de páginas, el índice basta y evita montar la infraestructura de RAG con embeddings. En el hilo original da la cifra de su wiki de investigación: unos cien artículos y unas cuatrocientas mil palabras.

[07:00] Cuando la wiki crece, recomienda añadir un buscador. Menciona qmd, un buscador local para Markdown que combina búsqueda por palabras clave, búsqueda vectorial y reordenación con un modelo, y que se puede usar desde la terminal o como servidor MCP para agentes.

[07:16] Lo demás son complementos: un recortador web que convierte artículos a Markdown, la vista de grafo de Obsidian para ver qué páginas son centrales y cuáles están aisladas, y el hecho de que la wiki es simplemente un repositorio git de archivos Markdown, con su historial y sus ramas.

[07:32] El argumento de fondo es sencillo, y creo que es la parte más valiosa del documento. Lo difícil de una base de conocimiento no es leer ni pensar. Es el mantenimiento. Actualizar enlaces, mantener los resúmenes al día, comprobar que una página nueva no contradice diez antiguas.

[07:49] Karpathy lo dice así: la gente abandona las wikis porque el coste de mantenerlas crece más deprisa que su valor. Un modelo no se aburre, no se olvida de actualizar una referencia cruzada y puede tocar quince archivos de una pasada.

[08:04] Si el mantenimiento cuesta casi cero, la wiki sigue viva. El reparto de trabajo queda claro. A la persona le toca elegir las fuentes, dirigir el análisis, hacer buenas preguntas y pensar qué significa todo. Al modelo, todo lo demás.

[08:19] Karpathy, además, conecta la idea con algo de 1945: el Memex de Vannevar Bush. Bush describió en un ensayo una máquina imaginaria para guardar los libros, documentos y notas de una persona, y recorrerlos siguiendo rastros de asociaciones entre ellos.

[08:36] Según Karpathy, lo que Bush no resolvió es quién mantiene todo eso. Y su respuesta es que eso lo hace el modelo. En el hilo original iba un paso más allá: planteaba generar datos sintéticos a partir de la wiki y ajustar un modelo con ellos, para que el conocimiento quede en sus pesos y no solo en su ventana de contexto.

[08:56] Y cerraba diciendo que ve hueco para un producto de verdad, en lugar de un apaño de scripts. Hasta aquí, lo que dice Karpathy. Ahora, lo que no dice. Su documento no trae advertencias sobre errores ni sobre alucinaciones, así que esta parte es análisis mío, apoyado en fuentes donde las hay.

[09:14] El primer riesgo es el más serio: los errores se acumulan igual que los aciertos. En RAG, si el modelo resume mal un documento, el error se queda en esa respuesta. En una wiki, si resume mal al ingerir, ese resumen pasa a ser parte de la base, y las páginas que se escriban después pueden apoyarse en él.

[09:33] Lo que se acumula es lo bueno y también lo malo. La defensa está en el propio diseño: las fuentes en bruto no se tocan nunca, cada página puede citar de dónde viene y el chequeo de salud busca contradicciones. Pero alguien tiene que mirar.

[09:48] El segundo es la escala. El propio Karpathy pone el límite del índice en unas cien fuentes. Más allá, el modelo ya no puede leer el índice entero y quedarse con todo. Además, se sabe que los modelos usan peor la información cuando está en medio de un contexto largo que cuando está al principio o al final.

[10:07] Por eso, a partir de cierto tamaño, vuelves a necesitar un buscador, y parte de la infraestructura que querías evitar vuelve por la puerta de atrás. El tercero es el coste. En RAG, el trabajo se paga al preguntar. Aquí se paga sobre todo al ingerir: si una fuente toca diez o quince páginas, cada documento nuevo implica leer y reescribir varias.

[10:29] Para una base personal que crece despacio, compensa. Para miles de documentos al día, habría que hacer números. El cuarto es la deriva. Si las respuestas buenas se guardan como páginas nuevas, con el tiempo la wiki tiene cada vez más texto escrito por el modelo a partir de texto escrito por el modelo.

[10:47] Y la idea de entrenar con datos sintéticos de la propia wiki tiene un aviso conocido: un estudio publicado en Nature en 2024 mostró que entrenar modelos de forma recursiva con datos generados por modelos degrada los resultados, porque se van perdiendo los casos poco frecuentes.

[11:04] No es lo mismo que una wiki, pero apunta en la misma dirección: hace falta anclar todo en las fuentes originales. Y el quinto es el papel de la persona. El patrón funciona porque alguien elige qué entra y lee lo que sale.

[11:17] Si te limitas a echar documentos y no lees nunca la wiki, tienes una base de conocimiento que nadie ha comprobado. El propio reparto de Karpathy deja el pensamiento del lado humano. Eso no es un detalle: es la condición para que funcione.

[11:32] En resumen: la LLM Wiki propone que la IA no busque en tus documentos cada vez, sino que mantenga una wiki enlazada en Markdown, con tres capas, fuentes, wiki y esquema, y tres operaciones, ingerir, consultar y revisar.

[11:48] La apuesta es que el mantenimiento, que es lo que mata a las wikis, ahora cuesta casi cero. El riesgo es que los errores también se acumulan, así que las fuentes originales y tu revisión siguen siendo la base. Si quieres probarlo, el documento está enlazado en la descripción: está pensado para pegarlo en tu agente y adaptarlo a tu tema.

[12:07] Nos vemos en el siguiente.
