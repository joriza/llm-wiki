# El lago de datos de tus agentes: qué es un agent lake y por qué LangChain apuesta por él

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=3YelQjapueA)
- **Canal**: Articulator ES
- **Publicado**: 2026-11-27
- **Recopilado**: 2026-11-29
- **Idioma**: es (subtítulos manuales es (manual), transcripción literal)
- **Duración**: 10:47

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:01] Cada vez que un agente trabaja, deja un rastro, y ese rastro vale oro, si sabes qué hacer con él. LangChain propone una idea nueva para aprovecharlo: el Agent Lake, un lago de datos pensado para agentes. Es un artículo de Sam Crowder, de LangChain, y hoy te lo cuento en español.

[00:18] Empecemos por la traza. La traza de un agente es el registro oficial de lo que hizo. Guarda qué quería el usuario, qué pasos dio el agente y qué resultado consiguió. Lo más sencillo es usarla para depurar, ver la secuencia de pasos y encontrar dónde se torció.

[00:33] Pero las trazas son cada vez más largas, porque los agentes hacen más cosas. Cada vez hay más, porque los agentes llegan a producción. Revisarlas a mano ya no escala. Para usar esas trazas y mejorar los agentes de forma continua, LangChain dice que hacen falta dos cosas.

[00:50] La primera, una base de datos eficiente, optimizada para trazas de agentes. La segunda, lo que ellos llaman cómputo inteligente, algo capaz de consultar y procesar esas trazas. Llevan casi dos años trabajando en las dos.

[01:05] La primera gran pieza que lanzaron fue SmithDB, una base de datos hecha a medida para trazas. En los últimos meses se han centrado en la segunda, el cómputo inteligente. ¿Por qué hace falta inteligencia para analizar datos?

[01:17] Porque una traza no es una tabla de números, es el rastro de un razonamiento sin estructura, escrito en lenguaje natural. Para entenderlo, hace falta algo que también razone. Aquí viene la analogía. En la ingeniería de datos tradicional, existe el lago de datos, un almacén compartido con todos los datos de la empresa, sobre el que distintos motores consultan y procesan.

[01:40] Construyendo LangSmith, se dieron cuenta de que su plataforma estaba convergiendo hacia lo mismo. Por debajo, un corpus compartido de datos de agentes, guardado en SmithDB. Y por encima, muchas formas distintas de cómputo inteligente trabajando sobre él.

[01:55] ¿Y por qué no usar los lagos de datos de siempre, como Snowflake o Databricks? Según LangChain, porque ni su almacenamiento ni su cómputo están pensados para estos datos. Cada vez más de lo que genera una empresa serán trazas de agentes.

[02:09] Por eso creen que hace falta un tipo nuevo de plataforma. Le ponen nombre, Agent Lake. Su definición es esta. Una plataforma que combina almacenamiento optimizado para trazas de agentes con cómputo inteligente, para consultarlas, analizarlas y aprender de ellas.

[02:25] ¿Para qué? Para que los agentes mejoren de forma continua. Veamos qué hay dentro del lago. Casi todo son trazas. Una traza registra cada paso de una ejecución, la entrada del usuario, cada llamada al modelo, cada llamada a una herramienta y la salida final.

[02:42] Cuando la conversación tiene varios turnos, las trazas se agrupan en hilos para leer la interacción completa de una vez. ¿Cuántas trazas? Según LangChain, su lago, LangSmith, recibe trazas de miles de millones de ejecuciones de agentes al mes.

[02:58] Algunos clientes, como Clay, les envían cientos de millones de eventos al día. Esa escala es la razón de SmithDB. LangChain la presenta como la base de datos más rápida del sector para trabajar en tiempo real sobre trazas de agentes.

[03:13] Pero en el lago no solo hay trazas, también hay resultados. La traza te enseña cómo trabajó el agente. El resultado te enseña el impacto de ese trabajo. Hay dos formas de pensar en los resultados: a qué trazas corresponden y de dónde salen.

[03:27] Primero, ¿a qué corresponden? Algunos resultados van uno a uno con una traza o con un hilo. Por ejemplo, un pulgar abajo en una respuesta dice que esa respuesta, en ese turno, fue mala. Una nota baja para una conversación entera dice que todo el hilo fue malo.

[03:44] Otros resultados se relacionan de muchos a muchos. LangChain acaba de añadir a LangSmith un tipo de agente para programar. Uno de los resultados que miden ahí son los pull requests que se aceptan y se fusionan. Pero un mismo hilo puede abrir muchos pull requests que acaban fusionados.

[03:59] Al revés, en un mismo pull request pueden haber trabajado muchos hilos. Segundo, ¿de dónde salen? A veces vienen directamente del usuario, como ese pulgar abajo. Otras veces se obtienen observando el sistema con el que trabaja el agente, el código fusionado o un fragmento que alguien copió.

[04:17] También se pueden generar solos, con un modelo que hace de juez. Por último, los propios desarrolladores pueden etiquetar los hilos a mano, en colas de anotación. Esta es la clave. Un agent lake no solo guarda trazas, también guarda resultados, porque al final, con los resultados es como mides el retorno de la inversión.

[04:36] Como sabes si tus agentes funcionan, o si de verdad están mejorando. Pasemos al cómputo inteligente. Según LangChain, los equipos que llevan agentes a gran escala lo necesitan para dos cosas. Primero, para bajar al detalle y encontrar las trazas que interesan.

[04:52] Segundo, para automatizar con inteligencia el ciclo de mejora del agente. En el esquema se ve el bucle completo. Los agentes en producción mandan trazas al lago. Las herramientas las analizan y de ahí salen mejoras que vuelven a los agentes.

[05:07] Al principio de LangSmith, los desarrolladores repasaban las trazas una por una, para comprobar que el modelo seguía las instrucciones en cada paso. A gran escala, eso ya no es posible. Hacen falta formas automáticas de encontrar las trazas con más señal, en medio de un océano de datos.

[05:24] El punto de partida son los evaluadores en línea. Revisan las trazas a medida que llegan y marcan las más útiles para mejorar el agente. LangSmith trae un conjunto de prompts de evaluación ya afinados. Miden la seguridad, como la fuga de datos personales o la inyección de prompts.

[05:40] Miden la toxicidad y los sesgos. Miden la calidad, como las alucinaciones y la corrección. Y miden la conversación, la satisfacción del usuario y los errores que percibe. Eso sí, no conviene usarlos a ciegas. Los evaluadores en línea son clave para juzgar cómo rinde tu agente, así que asegúrate de que captan señales interesantes para tu caso.

[06:02] Si no las captan, ajústalos. Hay un obstáculo. Usar un LLM como juez en cada traza de producción sale caro. En septiembre, la empresa TypeSafe presentó los modelos de decisión, una forma nueva de evaluar trazas de producción a menor coste.

[06:19] LangSmith ya ofrece varios para clasificar trazas de forma asequible. Y estas evaluaciones baratas pero inteligentes son un área en la que LangChain sigue investigando. Los evaluadores dejan una nota en cada traza. Y eso hace muy fácil encontrar las trazas relevantes.

[06:35] Basta con filtrar por esa nota. Pero tiene una pega. Tienes que decidir de antemano qué señales quieres medir. Y si mañana te interesa algo que no previste... Para eso está AI Search, buscar en las trazas en lenguaje natural, en el momento sin haber creado antes un evaluador.

[06:53] Sobre los resultados de la búsqueda pasa un modelo de decisión, rápido y barato, que añade un filtro semántico. Así puedes pedir cosas como hilos en los que el usuario se frustró o trazas que contienen datos personales.

[07:08] Y estos filtros semánticos se pueden combinar con consultas estructuradas normales, para búsquedas todavía más potentes. Por ejemplo, las conversaciones de ayer, con más de 10 pasos, en las que el usuario acabó frustrado.

[07:21] La conclusión de esta parte. Un agent lake tiene que permitir buscar en las trazas rápido y con inteligencia. Los evaluadores en línea y AI Search ponen esa inteligencia. Encontrar las trazas con señal es una parte del ciclo de mejora del agente, pero después queda trabajo.

[07:37] Alguien tiene que entender qué significan y decidir qué cambiar en el agente. Con los volúmenes de sus clientes, LangChain dice que eso también hay que automatizarlo, y para eso han construido sus propios agentes. El primero es Insights.

[07:52] Te enseña cómo usa la gente tu agente de verdad. Le haces una pregunta sobre tu tráfico, por ejemplo. ¿Dónde falla mi agente? Insights agrupa las trazas recientes en categorías. Sigue clasificando las conversaciones nuevas a medida que llegan.

[08:05] Así ves qué tipos de peticiones van a peor. El segundo es LangSmith Engine, que busca problemas concretos que arreglar. Cada cierto tiempo revisa tus trazas y agrupa los fallos que se repiten en incidencias. Para decidir dónde mirar, usa las notas de los evaluadores y las opiniones de los usuarios.

[08:25] Si le conectas un repositorio, Engine busca la causa raíz y propone un arreglo en forma de pull request. Desde la versión 2, puede probar ese arreglo con un conjunto de evaluaciones antes de que tu equipo lo vea. Según LangChain, Engine ya ha analizado más de 60 millones de trazas de producción entre todos sus clientes.

[08:46] Y si el agente sigue cometiendo los mismos errores después de ajustar su arnés? Entonces el siguiente paso suele ser entrenar un modelo a medida. Y los datos para hacerlo ya están en el lago. SmithTune es una herramienta de terminal que ajusta un modelo con tus mejores trayectorias, usando Fireworks o Baseten.

[09:04] Después lo compara en LangSmith con el modelo base. Lo probaron con el propio Engine. Ajustaron Kimi K3 con las trayectorias de uno de sus agentes. Lo midieron en IssueBench, su benchmark interno para detectar y agrupar problemas en trazas, y solo en una parte.

[09:20] El modelo ajustado sacó 96. Kimi K3 sin ajustar, 90. Y GPT-5.6 Sol, 87. ¡Ojo! Es su benchmark y su tarea. Insights, Engine y SmithTune son ejemplos de cómputo inteligente que corren sobre las trazas para automatizar más partes del ciclo de mejora.

[09:41] Y todos se pueden usar con los evaluadores en línea. De hecho, juntos funcionan mejor. Las notas de los evaluadores les ayudan a filtrar y agrupar los problemas más rápido y con más precisión. El lago no deja de llenarse.

[09:55] Cuanto más trabajo hacen los agentes en una empresa, más datos generan. Y esos datos valen muchísimo, porque sirven para mejorar a los propios agentes. LangChain lo llama ser dueño de tu inteligencia. Para eso necesitas un lago que haga dos cosas.

[10:10] Guardar todos esos datos de forma eficiente y poner cómputo inteligente encima para hacer girar el ciclo de mejora. En resumen, el valor no está en cada traza, sino en todo lo que puedes hacer encima de ellas. Trazas y resultados en un mismo lago y agentes que lo analizan para mejorar a otros agentes.

[10:27] Si te ha sido útil, dale a me gusta y suscríbete al canal para no perderte el próximo vídeo. Y cuéntame en los comentarios, ¿qué harías tú con las trazas de tus agentes? ¡Hasta pronto!
