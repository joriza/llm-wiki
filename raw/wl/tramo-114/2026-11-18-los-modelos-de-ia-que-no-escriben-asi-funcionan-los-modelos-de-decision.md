# Los modelos de IA que no escriben: así funcionan los modelos de decisión

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=Be1gj7aDU5w)
- **Canal**: Chris Tech
- **Publicado**: 2026-11-18
- **Recopilado**: 2026-12-05
- **Idioma**: es-ES (subtítulos manuales es-ES (manual), transcripción literal)
- **Duración**: 14:00

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Cada vez que un agente de IA decide qué herramienta usar, si un mensaje es spam o qué modelo debe contestar, lo normal es preguntárselo a un modelo de lenguaje y esperar a que escriba la respuesta. Para obtener un «sí» o un «no», eso es como pedirle a alguien una redacción para saber si está de acuerdo.

[00:19] En los últimos dos meses ha aparecido una familia de modelos que no escribe nada: recibe preguntas cerradas y devuelve directamente la probabilidad de cada respuesta. Empezó en septiembre con un modelo llamado Jev, y en la última semana Google, Perplexity y Liquid han sacado el suyo.

[00:36] Vamos a ver de dónde sale, cómo funciona por dentro y qué dicen de verdad las pruebas. Un modelo de lenguaje genera texto token a token: cada trozo de palabra que sale es una pasada completa por el modelo, y el siguiente trozo espera a que termine el anterior.

[00:52] Para escribir un artículo, eso tiene sentido. Para elegir entre tres opciones, es mucho trabajo para muy poca información. Y si el modelo razona antes de contestar, puede escribir cientos de tokens que nadie va a leer antes de llegar a la palabra que importa.

[01:08] El problema es que los agentes toman muchísimas decisiones de este tipo. Google pone ejemplos en su anuncio: elegir qué herramienta usar, comprobar si algo cumple una política, decidir a qué modelo mandar una consulta o valorar si un contexto sirve.

[01:23] Son decisiones pequeñas, cerradas, y se repiten en cada paso. Hay dos costes más. El primero, el precio: TypeSafe, la empresa de la que hablaremos enseguida, recuerda que los modelos de lenguaje cobran la salida a unas cinco veces el precio de la entrada.

[01:39] El segundo, el formato. Si le pides a un modelo que conteste «sí» o «no», a veces contesta «Sí, claro, porque…», o se inventa una opción que no estaba en la lista. Y entonces tu código tiene que interpretar lo que ha escrito.

[01:53] Todo esto tiene una fecha de salida. El 15 de septiembre de 2026, una empresa llamada TypeSafe presentó Jev. El anuncio lo firma su fundador, Diogo Almeida. TypeSafe no lo vendió como un modelo de lenguaje más rápido. Lo presentó como una clase nueva de modelos, a los que llama «System One».

[02:12] El nombre viene del Sistema 1 de Daniel Kahneman, el de Pensar rápido, pensar despacio: el pensamiento rápido e intuitivo, frente al lento y deliberado. Y la definición cabe en una línea: entra un estado sin estructurar y salen decisiones tipadas con probabilidades.

[02:28] Lo de «tipadas» es la clave. Las respuestas posibles se definen antes de preguntar, así que el modelo no puede devolver algo fuera de la lista. TypeSafe lo dice así: el modelo nunca comete errores de tipo. A cambio, renuncia a escribir texto libre.

[02:45] Sus cifras de salida: entre 70 y 500 milisegundos por respuesta, 4,2 céntimos de dólar por millón de tokens de entrada y la salida gratis. Para entrenarlo, dicen haber creado un método propio, aprendizaje por refuerzo para decisiones calibradas.

[03:01] Eso sí, no he encontrado ningún artículo técnico que lo explique. Las preguntas son de tres clases: sí o no, opción múltiple y puntuación sobre una escala. Un ejemplo. Llega un mensaje a soporte. En una sola llamada preguntas: ¿es urgente?, ¿a qué departamento va?, ¿cuánto enfado hay, del uno al cinco?

[03:21] Y recibes tres respuestas, cada una con su probabilidad. Ahora, la pregunta que hay que hacerse: ¿Jev revolucionó esto? Vamos a separar lo que se puede comprobar de lo que es opinión. Lo comprobable es lo que pasó después.

[03:35] En tres semanas salieron los primeros rivales. El 30 de septiembre, Fastino presentó GLiDE y lo comparó directamente con Jev; su API, dicen, sigue «el esquema de los modelos System One». El 8 de octubre, Celeris sacó su primer modelo con un titular que lo dice todo: «un 60 % más rápido que Jev», y con un formato de petición que sigue la convención «systemone», con el nombre que puso TypeSafe, para que quien ya use otro modelo de decisión solo tenga que cambiar la dirección.

[04:06] Perplexity escribe en su anuncio que Decider está inspirado en Jev. Google, en su API, llama a las preguntas de sí o no con la misma palabra que usa TypeSafe, «noul». Y el índice independiente de Artificial Analysis incluye una prueba basada en un banco de pruebas de TypeSafe.

[04:23] Mi lectura: Jev no inventó la técnica, pero sí el molde. Puso el nombre, la forma de la API y la vara de medir que el resto ha copiado. En ese sentido, sí abrió la categoría. Pero hay tres matices. El primero, clasificar texto con modelos y dar una probabilidad se hace desde hace años.

[04:42] Perplexity, de hecho, define su modelo como un clasificador de propósito general. Lo nuevo es que no entrenas uno por tarea: las categorías se las das en la pregunta. El segundo, hoy Jev ya no gana: GLiDE y Celeris dicen superarlo en sus propias pruebas, y en el índice independiente de noviembre no aparece entre los primeros.

[05:03] Y el tercero, TypeSafe llegó a decir que Jev «no puede alucinar». Lo que garantiza es el formato: la respuesta siempre está en la lista, pero puede ser la equivocada. Y en noviembre llegó la segunda ola. Celeris sacó su segunda versión el 5, Google lanzó Gemini Decision 1 el 11, Perplexity publicó Decider v1.3 el 12, con los pesos abiertos, HeyGen tiene el suyo en su documentación y Liquid AI sacó d1.2 el 16.

[05:32] Google lo resume en una frase: en lugar de generar la respuesta token a token, su modelo puntúa las opciones candidatas en una sola pasada. Pero quien mejor cuenta la receta es Perplexity, que ha publicado cómo construyó Decider.

[05:46] Paso uno: no parten de cero. Parten de un modelo de lenguaje generativo ya entrenado. La versión grande se apoya en un modelo Qwen de 27.000 millones de parámetros, y la versión Flash, en uno de 4.000 millones. Paso dos: le añaden un token marcador.

[06:02] En el punto donde aparece, una capa lineal, una cabeza de decisión, lee las puntuaciones de las respuestas. No se genera nada: se lee el estado interno del modelo y se convierte en probabilidades. Paso tres: cambian cómo mira el modelo.

[06:17] En un modelo de lenguaje normal, cada token solo ve los anteriores, porque está pensado para escribir de izquierda a derecha. En Decider, las capas de atención completa pasan a ser bidireccionales: cada token ve todo el texto, antes y después.

[06:32] Es como leer el examen entero antes de contestar, en vez de ir adivinando palabra a palabra. Paso cuatro: aíslan las preguntas. La entrada ve todas las preguntas, pero cada pregunta solo ve la entrada y a sí misma, no a las demás.

[06:46] Así una respuesta no contamina a la siguiente. HeyGen lo deja claro en su documentación: las preguntas de una misma llamada no se influyen; si una depende de otra, hay que hacer otra llamada. Y eso tiene consecuencias prácticas.

[06:59] La entrada se procesa una vez y la comparten todas las preguntas. Google cobra la entrada común una sola vez por llamada, y cada pregunta solo suma sus propios tokens. Admite hasta mil preguntas sobre la misma entrada, y dice que la latencia se queda casi plana de una a cien preguntas, con contextos de hasta 16.000 tokens.

[07:19] Por la misma razón, la salida no se cobra. No hay salida que generar. Google cobra 10 céntimos de dólar por millón de tokens de entrada y cero por la salida. Celeris, 0,4 céntimos por millón, también con la salida gratis.

[07:34] Para terminar, Perplexity destila: entrena el modelo pequeño para imitar las probabilidades del grande. Uno para decisiones finas y otro para volumen. Todos estos modelos devuelven, con cada respuesta, una confianza entre cero y uno.

[07:49] Y aquí está la segunda idea importante: que esa confianza esté calibrada. Calibrado significa que, cuando el modelo dice estar seguro al 80 %, acierta más o menos ocho de cada diez veces. TypeSafe lo plantea como objetivo de diseño: más confianza tiene que significar más acierto.

[08:08] Para conseguirlo, entrena con lo que llama aprendizaje por refuerzo para decisiones calibradas. ¿Para qué sirve? Para poner un umbral. Por encima, el sistema actúa solo. Por debajo, manda el caso a una persona o a un modelo más caro.

[08:22] Google lo vende justo así: tu código puede desviar los casos ambiguos a un plan B o a un revisor humano. Perplexity añade el matiz honesto: el umbral adecuado depende de cada aplicación y hay que ajustarlo con ejemplos etiquetados propios.

[08:37] La mejor prueba que he encontrado de esto con Jev no es de TypeSafe. Es un experimento publicado en GitHub por un desarrollador independiente: casi 18.500 correos y una pregunta de sí o no a Jev: ¿esto es spam? Sin ningún ejemplo de entrenamiento, con la pregunta a secas acertó el 96 %, y con unos criterios más detallados, el 98,3 %.

[09:01] Un clasificador clásico entrenado con unos 14.800 correos etiquetados sacó el 98,4 %: empate estadístico. Lo interesante es la calibración. De los correos a los que Jev dio menos de un 10 % de probabilidad de spam, solo lo eran el 0,1 %.

[09:19] De los que puntuó por encima del 90 %, lo eran el 99,9 %. Y si mandas a revisión humana solo la franja dudosa, entre el 30 y el 70 %, que es el 4,6 % de los correos, el resto queda con un 99,5 % de acierto. El propio autor avisa de que es un experimento, no un banco de pruebas: una sola pasada, con un solo conjunto de datos y una pregunta afinada después de ver los errores.

[09:47] Artificial Analysis, por su parte, mide la calibración con una fórmula que premia acertar, pero también ser humilde cuando no sabes: equivocarse diciendo «estoy al 90 %» puntúa mucho peor que equivocarse diciendo «estoy al 50 %».

[10:02] Ahora, los números, con cuidado. Casi todos los que circulan los publica quien vende el modelo, medidos en sus condiciones: Celeris dice 40 milisegundos de mediana; Google, de 150 a 250. Por eso merece la pena mirar al único árbitro externo que hay por ahora: el índice de decisión de Artificial Analysis.

[10:24] Su segunda versión salió el 8 de noviembre, con un 45 % de pruebas privadas para que no se puedan preparar de antemano. El resultado tiene dos caras. La primera: los modelos de lenguaje generales siguen sacando más nota.

[10:38] Los mejores modelos de decisión llegan a 73 puntos; Claude Haiku 5.5 y GPT-6 Luna, en su modo máximo, a 77 y 76. La segunda cara es el precio. GPT-6 Luna cuesta 1.530 dólares por millón de tareas y tarda más de 11 segundos en cada una.

[10:58] Drex Max, uno de los dos modelos de decisión empatados en cabeza, cuesta 102 dólares y tarda 275 milisegundos. Unas quince veces más barato y unas cuarenta veces más rápido, a cambio de unos pocos puntos. Hay un detalle del mismo informe que me parece la mejor lección del vídeo.

[11:17] Drex Max acierta el 97 % de las respuestas sueltas. Pero en la prueba de documentos, donde cada documento solo cuenta si aciertas sus quince preguntas, aprueba el 63 %. Un 97 % suena a fiable. Cuando encadenas quince decisiones, ya no tanto.

[11:35] El propio índice avisa de dos trampas más. Algunos modelos parecen muy consistentes porque se abstienen mucho, y no contestar también es una forma de no contradecirse. Y el precio por token engaña: un modelo que cobra el documento entero en cada pregunta acaba costando bastante más que otro que lo cobra una vez.

[11:53] Por cierto, el índice ya va por la versión 2.1, y Liquid asegura que su d1.2-ultra encabeza esa clasificación con 75 puntos. Es la cifra de Liquid; habrá que ver cómo evoluciona. Con todo esto, ¿qué son exactamente y para qué sirven?

[12:11] Primero, lo que no hacen. No escriben. No resumen, no traducen, no programan. Celeris permite pedir una frase de justificación, pero no hay razonamiento largo. Las opciones también tienen tope: en Google, entre dos y 255 por pregunta, el mismo límite que TypeSafe, que propone hacerlo en dos fases si necesitas más.

[12:31] Y las preguntas no se hablan entre sí, así que la lógica encadenada requiere varias llamadas. Segundo, un aviso económico: TypeSafe reconoce que sus precios podrían estar subvencionados y que no está demostrado que se puedan mantener.

[12:45] Y tercero, dónde creo que encajan: delante. Un modelo rápido y barato que decide lo fácil, y que deja pasar a un modelo de lenguaje, o a una persona, solo lo que de verdad necesita pensar. Sistema 1 delante, Sistema 2 detrás.

[13:00] Google ya cuenta un caso: usa su modelo de decisión para enrutar consultas en Gemini Notebook, con hasta un 40 % menos de latencia en las preguntas del día a día. Además, no hace falta depender de una API. Los pesos de Decider están publicados con licencia Apache, así que se puede probar en tu propia máquina.

[13:18] En resumen: los modelos de decisión renuncian a escribir para contestar preguntas cerradas en una sola pasada, con una probabilidad calibrada por respuesta. Por dentro son un modelo de lenguaje con una cabeza de decisión, atención bidireccional y preguntas aisladas.

[13:34] Son mucho más baratos y rápidos, pero los grandes modelos siguen acertando algo más, y un 97 % por respuesta no es un 97 % por tarea. Si tienes un agente que pregunta «sí o no» a un modelo grande en cada paso, puede que estés pagando una redacción por cada monosílabo.

[13:52] Las fuentes están en la descripción. Nos vemos en el siguiente.
