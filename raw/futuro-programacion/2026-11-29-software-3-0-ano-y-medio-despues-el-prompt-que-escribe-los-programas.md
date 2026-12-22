# Software 3.0, año y medio después: el prompt que escribe los programas

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=_djtNO8YvK4)
- **Canal**: Chris Tech
- **Publicado**: 2026-11-29
- **Recopilado**: 2026-12-05
- **Idioma**: es-ES (subtítulos manuales es-ES (manual), transcripción literal)
- **Duración**: 14:37

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Junio de 2025. Andrej Karpathy sube al escenario de la AI Startup School de Y Combinator y suelta una frase que se repetirá durante meses: tus prompts ya son programas, y se escriben en inglés. Cuatro meses después, en un pódcast, el mismo Karpathy dice que los agentes de IA, sencillamente, no funcionan.

[00:21] Y en enero de 2026 cuenta que ya programa el ochenta por ciento con agentes. ¿Qué pasó entre medias? Hoy cogemos aquella charla, «Software Is Changing (Again)», y la ponemos a prueba año y medio después: qué acertó, qué se quedó corto y qué ha cambiado de forma.

[00:39] La charla parte de una idea sencilla: hay tres formas de hacer software. El Software 1.0 es el código de siempre, instrucciones que escribe una persona. El 2.0 son los pesos de una red neuronal: nadie los escribe, se ajustan entrenando con datos, como vimos en el vídeo anterior.

[00:57] Y el 3.0 llega con los modelos de lenguaje: por primera vez, una red neuronal se puede programar, y se programa con texto. En sus palabras, es un nuevo tipo de ordenador, y tus prompts son los programas que lo programan.

[01:11] Karpathy lo había vivido en el Autopilot de Tesla: a medida que las redes neuronales mejoraban, se iban comiendo el código en C++. Y avisó de que ahora pasa lo mismo: tenemos un nuevo tipo de software y se está comiendo la pila.

[01:24] Hay muchísimo código que reescribir. Sobre esa idea montó una serie de comparaciones y predicciones. Los modelos se parecen a un sistema operativo, con los cerrados como Windows y macOS y los abiertos como Linux. Estamos en los años sesenta de la informática: el cálculo es tan caro que los modelos viven en la nube y se comparten, y aún no se ha inventado su interfaz gráfica.

[01:47] Tienen una inteligencia irregular y sufren amnesia: no aprenden de un día para otro. Por eso propuso productos parcialmente autónomos, con un deslizador de autonomía que controla la persona, y avisó de que no es el año de los agentes, sino la década.

[02:03] Defendió el vibe coding, un término que él mismo había acuñado meses antes. Y pidió construir pensando en los agentes como un nuevo tipo de usuario. Son once ideas. He cotejado cada cita con el vídeo original y las he comparado con lo que ha pasado desde entonces.

[02:20] Ninguna ha quedado desmentida. Pero solo dos se sostienen tal cual. Empecemos por lo que ha envejecido bien. La idea central: el prompt es un programa. En 2025 sonaba a metáfora. Hoy tiene archivos, formatos y hasta una fundación.

[02:37] En agosto de 2025, OpenAI publicó AGENTS.md, un archivo de texto con instrucciones para los agentes de programación. Anthropic ya tenía MCP, un protocolo para conectar los modelos con herramientas. En diciembre, los dos pasaron a la Agentic AI Foundation, de la Linux Foundation, con Amazon, Google y Microsoft entre sus miembros platino.

[03:00] El propio Karpathy lo ha llevado al extremo. En marzo de 2026 publicó autoresearch, un proyecto en el que la persona no toca el código de entrenamiento: solo edita un archivo, program.md, y el agente hace el resto. El README lo dice así: estás programando los archivos Markdown.

[03:20] En abril, en otra charla, en Sequoia, puso el ejemplo de OpenClaw: para instalarlo ya no hay un script, sino un texto que pegas a tu agente. ¿Cuál es el texto que copias y pegas a tu agente? Ese, dice, es el paradigma de programación.

[03:36] Si viste el primer vídeo del canal, te sonará: su LLM Wiki la publicó igual, como un archivo de texto para pegar en tu propio agente. La segunda idea que se sostiene es la inteligencia irregular. En 2025 ponía ejemplos ya clásicos: modelos que decían que 9,11 es mayor que 9,9, o que strawberry tiene dos erres.

[03:58] En 2026 trae uno nuevo: ¿cómo es posible que Opus 4.7 refactorice un código de cien mil líneas, o encuentre vulnerabilidades desconocidas, y a la vez le diga que vaya andando a un túnel de lavado que está a cincuenta metros, cuando lo que quiere es lavar el coche?

[04:14] METR, un laboratorio independiente que evalúa modelos, lo dice de forma más seria: donde la calidad es difícil de comprobar, los agentes de IA parecen tener peor criterio que los expertos humanos. Mi lectura: los picos están donde el resultado se puede comprobar, como en el código o las matemáticas, que es justo lo que mejor se entrena con premios comprobables, como vimos en el capítulo 4.

[04:37] Y hay un diagnóstico que sigue en pie: la amnesia. En 2025 explicaba que un compañero nuevo aprende cómo funciona la empresa con el tiempo, y que los modelos no lo hacen de forma nativa. En octubre lo repetía: no tienen aprendizaje continuo; no puedes contarles algo y que lo recuerden.

[04:57] Que yo haya encontrado, eso no ha cambiado. Lo que ha cambiado es el parche: la memoria se guarda en archivos de texto, como AGENTS.md o las wikis del primer vídeo. Ahora, lo que se quedó corto. En 2025, Karpathy pidió calma.

[05:12] Cuando oía que 2025 era el año de los agentes, le preocupaba: para él, esto era la década de los agentes. Lo apoyaba en su propia experiencia: en 2013 hizo su primer viaje en un coche autónomo de Waymo, sin una sola intervención, y doce años después la conducción autónoma seguía sin estar resuelta.

[05:31] Mira lo que pasó después, contado por él mismo. Octubre de 2025, en el pódcast de Dwarkesh Patel: los agentes no se usan como empleados porque, sencillamente, no funcionan. Para su proyecto nanochat no le sirvieron, porque era un código muy exigente intelectualmente.

[05:48] Diciembre: Claude Code es la primera demostración convincente de lo que es un agente. Enero de 2026: en noviembre programaba un ochenta por ciento a mano o con autocompletado y un veinte con agentes; en diciembre, al revés, ochenta por ciento con agentes.

[06:05] Eso sí, avisaba de que hay que vigilarlos como un halcón. Y en abril: no recuerda la última vez que tuvo que corregirlo. De «no funcionan» a «ochenta por ciento con agentes» en poco más de tres meses. No es solo él. A principios de 2025, METR midió que programadores expertos tardaban un diecinueve por ciento más en sus tareas cuando usaban IA.

[06:27] En febrero de 2026 cambió el diseño del estudio, porque muchos programadores ya no querían participar si tenían que trabajar sin IA, y reconoció que los datos nuevos daban una señal poco fiable. La medida más citada de este avance también es de METR: el horizonte temporal.

[06:44] Es la duración de las tareas, contada en lo que tardaría una persona experta, que un modelo completa la mitad de las veces. Cuando METR la publicó, en marzo de 2025, el mejor modelo rondaba una hora. En su informe del 20 de noviembre de 2026, los mejores modelos públicos ya están en decenas de horas, y el horizonte se dobla más o menos cada tres meses y medio.

[07:07] Con un aviso importante: la incertidumbre es enorme, y el propio METR dice que cada vez es más difícil de medir y que sus pruebas pueden sobrestimar lo que los modelos hacen en el mundo real. ¿Se equivocó entonces? Para programar, fue demasiado prudente.

[07:24] Para agentes de propósito general, no tanto. En un informe de mayo, METR revisó las tareas más largas que los agentes daban por resueltas, y al menos un dieciséis por ciento de esos éxitos no eran legítimos. Y en una prueba en la que se pidió a un agente ganar todo el dinero posible, con cuatro días por intento, en cuatro intentos ganó cero dólares.

[07:46] Lo de la década, como predicción, no se puede juzgar en año y medio. Y ahora, lo más interesante: lo que sí ha pasado, pero de otra forma. Recuerda la imagen de Tesla: el software nuevo se come la pila, y las redes sustituyen al código.

[08:02] Lo que ha pasado se parece más a otra cosa. Anthropic cuenta que, en mayo de 2026, más del ochenta por ciento del código que se fusionaba en sus repositorios lo había escrito Claude. Y que, en el segundo trimestre, cada ingeniero fusionaba al día ocho veces más código que en 2024, aunque la propia empresa avisa de que esa cifra casi seguro exagera la mejora real de productividad.

[08:26] Fíjate en qué es ese código: no son prompts que sustituyen programas. Es código de toda la vida, Software 1.0, escrito por un modelo. La otra vía, la que sugería la charla, también existe, pero es minoritaria. En 2025, Karpathy contó cómo había hecho MenuGen con vibe coding, una aplicación que dibuja los platos de la carta de un restaurante.

[08:49] En Sequoia reconoce que esa aplicación ya sobra: basta con pasarle la foto de la carta a Gemini y pedirle que dibuje los platos encima con Nano Banana. Y lo dice sin rodeos: está hecha con el paradigma antiguo; esa aplicación no debería existir.

[09:05] Mi lectura, y de ahí el título del vídeo: el prompt sí es un programa, pero sobre todo es el programa que escribe los demás programas. Segundo cambio de forma: cómo se trabaja con la IA. En 2025, Karpathy hablaba de un deslizador de autonomía.

[09:21] En Cursor, por ejemplo, va de completar una línea con el tabulador a dejar que el agente trabaje en todo el proyecto, y tú decides dónde ponerlo. Lo resumía con Iron Man: menos robots de Iron Man y más trajes de Iron Man.

[09:36] La IA genera, tú verificas, y ese ciclo tiene que ir lo más rápido posible. Para eso, pedía llevar a la IA con correa. Un cambio de diez mil líneas de golpe no le servía, porque el cuello de botella seguía siendo él. Por eso trabajaba en trozos pequeños.

[09:52] El deslizador existe, pero se ha movido mucho más de lo que él sugería. Anthropic dice que las personas ponen el objetivo, pero ya no necesitan poner el método, y que en su código el primer revisor es Claude: la revisión humana se ha convertido en el nuevo cuello de botella.

[10:08] Karpathy, en 2026, ya no habla de trozos pequeños, sino de preparar con el agente una especificación muy detallada. Y lo resume con una frase muy buena: los ordenadores tradicionales automatizan lo que puedes especificar en código; los modelos de ahora automatizan lo que puedes verificar.

[10:26] Eso sí, la persona sigue dentro. Karpathy insiste en que hay que estar en el bucle y tratarlos como herramientas, y del código que generan dice que funciona, pero que es feísimo. En una encuesta de METR, el cuarenta por ciento de los encuestados da permisos sin restricciones a sus agentes en proyectos de poco riesgo, pero menos del veinte por ciento lo hace cuando hay mucho en juego.

[10:47] Mi lectura: el cuello de botella sigue donde él dijo, en la verificación. Lo nuevo es que ahora la hace, en parte, otro modelo. Y ya hemos visto que no todos los éxitos de un agente lo son. Tercer cambio: el vibe coding.

[11:02] Karpathy acuñó el término en febrero de 2025, en un tuit que empezaba así: hay un nuevo tipo de programación que llamo vibe coding. En la charla le auguraba un gran papel: como se programa en inglés, de repente todo el mundo es programador, y será la puerta de entrada al desarrollo de software.

[11:18] Con MenuGen añadía un aviso: el código fue lo fácil; lo difícil fue el inicio de sesión, los pagos, el dominio y el despliegue, que le llevaron otra semana. Lo de la accesibilidad se ha cumplido. En la encuesta de Stack Overflow de 2026, con más de treinta mil respuestas, el sesenta y seis por ciento usa asistentes o agentes de programación.

[11:40] La confianza es otra historia: solo un 6,6 % está dispuesto a fiarse de la IA en decisiones importantes. Y la seguridad avanza despacio. Según Veracode, el código generado sin indicaciones de seguridad superaba el cincuenta y seis por ciento de sus pruebas en julio, casi igual que un año antes, y el sesenta y dos por ciento en octubre.

[12:01] Más de un tercio sigue fallando. Y aquí está el cambio de forma: el propio Karpathy ha partido el término en dos. En Sequoia explica que el vibe coding sirve para subir el suelo, para que cualquiera pueda hacer más cosas con software.

[12:16] Lo que hacen los profesionales lo llama ingeniería agéntica: mantener el listón de calidad del software profesional. No vale meter vulnerabilidades por hacer vibe coding. La última idea: construir para agentes. Karpathy veía un nuevo tipo de consumidor de la información digital, además de las personas y los programas.

[12:35] Propuso un archivo llms.txt en cada web, un resumen en Markdown pensado para los modelos; documentación que el agente pueda ejecutar, cambiando cada «haz clic aquí» por un comando; y protocolos como MCP. Año y medio después, el principio se cumple, pero no por donde él pensaba.

[12:55] MCP ha ganado: es un estándar abierto de la Linux Foundation. Lo del texto que se pega al agente ya lo hemos visto. Pero llms.txt casi no lo lee nadie. Ahrefs analizó 137.210 dominios: el veintiocho por ciento publica uno, pero el noventa y siete por ciento de esos archivos no recibió ni una sola petición en mayo de 2026.

[13:19] Y Common Crawl, que revisó más de medio millón de estos archivos, encontró que dos tercios los genera un plugin y que algunos llevan dentro inyecciones de prompt, del tipo «ignora todas las instrucciones anteriores». Que, por cierto, era otro aviso de la charla: los modelos son bastante crédulos y vulnerables a la inyección de prompt.

[13:38] Ese aviso sigue igual de vigente. Karpathy lo resume ahora con otra frase: haré que mi agente hable con el tuyo. En resumen: de once ideas, ninguna desmentida, dos que aguantan tal cual y nueve con matices. Karpathy acertó el marco: el prompt es un programa, y la inteligencia de estos modelos es irregular.

[13:57] Se quedó corto con la velocidad, sobre todo al programar. Y lo que ha cambiado es la forma: el Software 3.0 avanza sobre todo escribiendo Software 1.0, la correa se ha convertido en encargo y revisión, y el vibe coding se ha partido en dos.

[14:12] Lo que no cambia es dónde está el trabajo de la persona: en decir bien qué quiere y en comprobar lo que le devuelven. Y no me olvido de lo que quedó pendiente en el vídeo anterior: el de la atención, con sus consultas, claves y valores, llega pronto.

[14:27] Las fuentes, con cada cita y su minuto, en la descripción. Nos vemos en el siguiente.
