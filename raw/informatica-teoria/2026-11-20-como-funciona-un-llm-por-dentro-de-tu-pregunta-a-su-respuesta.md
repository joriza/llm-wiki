# Cómo funciona un LLM por dentro: de tu pregunta a su respuesta

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=4J05_MfqiH0)
- **Canal**: Chris Tech
- **Publicado**: 2026-11-20
- **Recopilado**: 2026-12-05
- **Idioma**: es-ES (subtítulos manuales es-ES (manual), transcripción literal)
- **Duración**: 15:50

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Cuando le haces una pregunta a un modelo como ChatGPT, Claude o Gemini, la respuesta no está guardada en ningún sitio. El modelo no la busca. Calcula qué trozo de palabra podría venir a continuación, elige uno, lo añade a tu texto y vuelve a empezar.

[00:16] Así, trozo a trozo, hasta que decide parar. En los dos vídeos anteriores hablamos de tokens y de generar token a token como si fuera algo sabido. Hoy toca abrir la caja: vamos a seguir una frase desde que la escribes hasta que sale la siguiente palabra, paso a paso y sin fórmulas.

[00:33] Empecemos por el final, porque lo explica casi todo. Un modelo de lenguaje hace una sola cosa: recibe un texto y devuelve una probabilidad para cada posible trozo siguiente. GPT-2 lo planteaba así en 2019: la probabilidad de un texto es el producto de las probabilidades de cada pieza, sabiendo todo lo anterior.

[00:53] Para escribir una respuesta entera, ese paso se repite en bucle. El artículo que presentó el transformer en 2017, «Attention Is All You Need», lo llama autorregresivo: en cada paso, el modelo usa lo que ya ha generado como entrada para generar lo siguiente.

[01:08] Vamos a usar una frase de ejemplo durante todo el vídeo: «Fui al banco a sacar». Lo que queremos ver es cómo llega el modelo a la palabra «dinero». Son cinco etapas: trocear el texto, convertir cada trozo en números, pasar esos números por el transformer, sacar probabilidades y elegir.

[01:27] Vamos una a una. Un modelo no lee letras ni palabras. Lee tokens: trozos de texto que pueden ser una palabra entera, una parte de una palabra o un signo. Y cada token, para el modelo, es solo un número de una lista fija: el vocabulario.

[01:43] ¿Por qué trozos y no palabras? Porque una lista con todas las palabras posibles no cabe en ningún sitio, y siempre aparecería una nueva. En 2015, tres investigadores de la Universidad de Edimburgo propusieron, para la traducción automática, escribir las palabras raras como secuencias de subpalabras, con un método de compresión llamado byte pair encoding.

[02:04] La idea es sencilla: empiezas con las letras sueltas y vas fusionando la pareja que más se repite, una y otra vez, hasta tener un vocabulario del tamaño que quieras. GPT-2 aplicó esa idea directamente sobre los bytes del texto: parte de 256 piezas y termina con un vocabulario de 50.257.

[02:25] Así no hay texto que no se pueda escribir. Veamos nuestra frase. Con el tokenizador de GPT-3, «Fui al banco a sacar dinero» son diez tokens: «ban» y «co» van por separado, y «dinero» se parte en «din» y «ero». Con el de GPT-4o, que es el mismo que usa la familia GPT-5, son siete, y «banco»

[02:45] y «dinero» son una pieza cada una. Esto no es un detalle. Los tokenizadores no tratan igual a todos los idiomas. Un estudio de 2023 tomó las mismas frases traducidas a muchos idiomas y contó los tokens que necesitaba cada uno.

[03:01] Con el tokenizador de GPT-2, el español necesitaba casi el doble que el inglés. Con el de ChatGPT y GPT-4, un 55 % más. Un estudio publicado en septiembre de 2026 por CLEAR, una coalición por la igualdad de idiomas en la IA, hizo la misma cuenta con los tokenizadores actuales: con el de GPT-5, el español necesita un 31 % más.

[03:25] Ha mejorado, pero la diferencia sigue ahí. Y como se paga por token, y la memoria del modelo también se mide en tokens, eso se traduce en más coste, más espera y menos texto en la ventana de contexto. Los tokenizadores más nuevos han mejorado.

[03:40] El lema de este canal, «Lo que pasa en tecnología, sin humo», son trece tokens con el tokenizador de GPT-3 y ocho con el de GPT-4o y GPT-5. Ahora nuestra frase es una fila de números del vocabulario. Pero un número así no significa nada por sí mismo: es solo una posición en la lista.

[04:00] El siguiente paso convierte cada token en algo con lo que se pueda calcular: un vector, es decir, una lista larga de números. El modelo tiene una tabla con una fila por cada token del vocabulario, y simplemente copia la fila que toca.

[04:15] A esa fila se le llama embedding. ¿Cómo de larga es? En el transformer original, 512 números. En DeepSeek-V4-Pro, de abril de 2026, 7.168. En Muse Spark Open, el modelo abierto que Meta publicó en octubre, 8.192. Curiosamente, menos que los 12.288 de GPT-3, de 2020: estos modelos no han crecido alargando el vector, sino por otro lado, como veremos enseguida.

[04:46] Esos números no los pone nadie a mano: se ajustan durante el entrenamiento, que dejamos para otro vídeo. ¿Y qué significan? No hay un número que diga «esto es un animal» o «esto es dinero». Lo que importa es dónde cae cada vector respecto a los demás.

[05:01] En 2013, un equipo de Google mostró que, si al vector de «rey» le restas el de «hombre» y le sumas el de «mujer», el vector más cercano es el de «reina». Las palabras parecidas acaban cerca, y algunas relaciones se convierten en direcciones dentro de ese espacio.

[05:17] Pero quedan dos problemas. El primero: la tabla da el mismo vector a «banco» en «un banco de peces», en «me senté en el banco» y en «fui al banco a sacar». El vector de partida no sabe de qué banco hablamos. Eso lo arreglará el transformer.

[05:32] El segundo es el orden. El transformer, por diseño, mira todos los tokens a la vez y no sabe cuál va primero. Los autores de 2017 lo resolvieron sumando a cada vector una señal de posición hecha con senos y cosenos de distintas frecuencias.

[05:48] En 2021 se publicó otra técnica, llamada RoPE, que codifica la posición como un giro del vector, y es la base de lo que se usa hoy, con matices. DeepSeek-V4 solo gira una parte de cada vector. Muse Spark Open deja sin posición una de cada cuatro capas.

[06:06] Y Kimi K3 no pone ninguna señal de posición explícita en sus capas de atención global. Llegamos al corazón. Un transformer es una pila de capas iguales, una encima de otra. El original tenía seis. DeepSeek-V4-Pro tiene sesenta y una.

[06:23] Muse Spark Open, sesenta y dos. Y cada capa hace dos cosas. La primera es la atención. Cada token mira a los demás de la frase y decide cuánta información toma de cada uno. Es lo que resuelve lo del banco: el vector de «banco»

[06:38] recoge información de «sacar», y se desplaza hacia el banco del dinero, no hacia el de sentarse. El cálculo concreto, con sus consultas, claves y valores, merece un vídeo propio, así que hoy nos quedamos con la idea. Hay una regla importante.

[06:53] En un modelo que escribe, cada token solo puede mirar hacia atrás, nunca a los que vienen después. El artículo de 2017 ya enmascaraba la atención de su decodificador para que ninguna posición viera las siguientes, y los modelos GPT se construyeron solo con esa mitad: un decodificador de transformer.

[07:12] Tiene lógica: si el modelo pudiera ver la palabra siguiente, no tendría nada que predecir. Por cierto, eso es justo lo que cambiaban los modelos de decisión del capítulo anterior: quitaban esa regla para que cada token viera todo el texto.

[07:26] La segunda parte de cada capa es una red que trabaja con cada token por separado, la llamada red feed-forward. Un artículo de 2020 propuso una forma de entenderla: funciona como una memoria de pares clave-valor. Las claves reconocen patrones del texto, y los valores empujan hacia las palabras que suelen seguir a esos patrones.

[07:47] Estas redes se llevan unas dos terceras partes de los parámetros del modelo. Y según ese mismo trabajo, las capas de abajo detectan patrones superficiales, y las de arriba, patrones de significado. En los modelos grandes de hoy, esta red ya no es una sola.

[08:02] Se parte en muchas redes más pequeñas, llamadas expertos, y un selector decide qué expertos usa cada token. Muse Spark Open tiene 256 expertos en cada una de estas capas y cada token pasa solo por 8. DeepSeek-V4-Pro tiene 384, más uno compartido que trabaja siempre, y usa 6.

[08:24] Lo último: ninguna capa sustituye el vector. Cada una le suma su aportación, gracias a lo que se llama una conexión residual. Imagínalo como un documento compartido que pasa por sesenta y dos manos, y cada una añade sus notas sin borrar las anteriores.

[08:40] Al final de la pila, el vector de cada token ya no dice solo qué palabra es, sino qué papel juega en esa frase. ¿Y dónde está lo que el modelo sabe? En los parámetros: todos los números de esas tablas y capas. Muse Spark Open tiene 816.000 millones.

[08:58] DeepSeek-V4-Pro, 1,6 billones, de los nuestros: un millón seiscientos mil millones. Y Kimi K3, de la empresa china Moonshot AI, 2,8 billones. Pero gracias a los expertos, cada token solo usa una parte: 42.000 millones en Muse, 49.000 millones en DeepSeek y 104.000 millones en Kimi.

[09:21] De los modelos cerrados, como ChatGPT, Claude o Gemini, no hay cifras: sus empresas no publican la arquitectura. Por eso aquí usamos modelos abiertos. Una cosa más. Tu pregunta se procesa de golpe, con todos sus tokens a la vez.

[09:36] Esa capacidad de trabajar en paralelo fue la gran ventaja del transformer frente a los modelos anteriores, que tenían que leer en orden. Lo que no se puede hacer en paralelo es la respuesta, como vamos a ver. Después de la última capa tenemos un vector por cada token de «Fui al banco a sacar».

[09:52] Para predecir lo que viene, el modelo usa solo el del último, que gracias a la atención ya ha recogido lo que necesitaba del resto. Ese vector se multiplica por una matriz que da una puntuación a cada token del vocabulario.

[10:04] Con el vocabulario de GPT-2, eran 50.257 puntuaciones. Con el de DeepSeek-V4, unas 128.000. Con el de Muse Spark Open, 202.048. Después, una función llamada softmax convierte esas puntuaciones en probabilidades: todas positivas, y que suman uno.

[10:25] El artículo de 2017 lo describe así: una transformación lineal aprendida y una softmax para obtener las probabilidades del siguiente token. Y un detalle curioso: en ese modelo, la matriz de salida era la misma tabla de embeddings de la entrada.

[10:40] La tabla que convierte palabras en vectores servía también para volver de los vectores a las palabras. No todos los modelos actuales lo hacen: en Muse Spark Open son dos matrices separadas. Para nuestra frase, el resultado podría parecerse a esto: «dinero», un sesenta por ciento; «el», un doce; «la», un ocho; «efectivo», un cinco; y una cola larguísima de miles de opciones con probabilidades minúsculas.

[11:06] Ojo: estos números son de ejemplo, no los he medido en ningún modelo. Pero la forma suele ser esa: unas pocas opciones se llevan casi todo, y el resto se reparte entre decenas de miles. Ya tenemos la lista. Ahora hay que elegir.

[11:20] La opción obvia es quedarse siempre con la más probable. Parece lo sensato, pero para escribir no funciona bien. En 2019, un grupo de investigadores estudió este problema y lo llamó degeneración del texto: buscar el texto más probable da resultados sosos y repetitivos, que se quedan atascados en bucles.

[11:39] Y apuntaron algo revelador: el texto que escriben las personas casi nunca es el más probable. Por eso se sortea. El modelo tira un dado cargado: «dinero» sale el sesenta por ciento de las veces; «efectivo», el cinco. Y para controlar ese sorteo hay dos mandos habituales.

[11:56] El primero es la temperatura. Antes de la softmax, las puntuaciones se dividen por un número. Si es menor que uno, la probabilidad se concentra en las opciones favoritas. Si es mayor, se reparte y las raras ganan peso. Temperatura baja: más previsible.

[12:11] Temperatura alta: más variado, y con más riesgo de decir tonterías. Aunque el mismo trabajo avisa de que bajarla demasiado vuelve a traer las repeticiones. El segundo es el top-p, o muestreo de núcleo, que propuso ese mismo trabajo.

[12:25] Te quedas con las opciones más probables hasta juntar, por ejemplo, el noventa por ciento de la probabilidad, y sorteas solo entre ellas. Así cortas la cola de opciones absurdas sin volverte repetitivo. Esto explica algo que habrás notado: si haces la misma pregunta dos veces, la respuesta cambia.

[12:42] No es que el modelo dude. Es que cada token se sortea. Elegido «dinero», se añade al final del texto y vuelta a empezar: «Fui al banco a sacar dinero» entra otra vez para predecir lo siguiente. Por eso la respuesta va apareciendo poco a poco en la pantalla.

[12:58] Y por eso es la parte lenta: tu pregunta se procesa de una vez y en paralelo, pero la respuesta exige una pasada completa por cada token, una detrás de otra. Para no repetir todo el cálculo en cada paso, los sistemas guardan en memoria unos resultados intermedios de la atención de los tokens anteriores.

[13:16] Es lo que se llama la caché KV. ¿Y cuándo para? Cuando elige un token especial que significa «fin del texto», o cuando llega a un límite de longitud. En los modelos de chat hay más marcas de este tipo. En Muse Spark Open, cada mensaje empieza con una marca de inicio y el nombre de quién habla, y acaba con una marca de cierre.

[13:36] Las respuestas del modelo dicen además a quién van: a la persona, o al propio modelo cuando razona. Es decir: para el modelo, una conversación entera es un solo texto largo con marcas, y su trabajo sigue siendo el mismo.

[13:50] Predecir lo que viene. Con este recorrido en la cabeza, varias rarezas de los modelos dejan de ser un misterio. Uno: contar letras. Si le preguntas a un modelo cuántas erres tiene «ferrocarril», él no ve once letras. Con los tokenizadores de OpenAI, ve cuatro piezas: «fer», «roc», «arr»

[14:09] e «il». La primera doble erre queda partida entre dos piezas. Para contestar, el modelo tiene que haber aprendido cómo se deletrea cada una. Dos: por qué escribir es más lento y más caro que leer. En el capítulo anterior vimos que la salida suele costar varias veces más que la entrada.

[14:26] Ahora se entiende mejor: la entrada se procesa en paralelo, y la salida, token a token. Tres: las alucinaciones. El modelo no consulta una base de datos de hechos antes de cada token. Elige piezas probables según lo que aprendió.

[14:41] Casi siempre, lo probable y lo cierto coinciden. Cuando no, sale un texto fluido y seguro de sí mismo, pero falso. Cuatro: la memoria tiene un límite. GPT-3 trabajaba con 2.048 tokens de contexto. Hoy, DeepSeek-V4, Muse Spark Open y Kimi K3 llegan a un millón.

[15:00] Todo lo que el modelo sabe de tu conversación tiene que caber ahí. Y por eso, como vimos en el primer vídeo, hay quien propone que la IA no relea tus documentos cada vez, sino que los resuma y los ordene. En resumen: tu texto se trocea en tokens.

[15:14] Cada token se convierte en un vector. El transformer, capa a capa, mezcla esos vectores para que cada uno entienda su contexto. El último se convierte en una probabilidad para cada pieza del vocabulario. Se sortea una, se añade al texto, y vuelta a empezar.

[15:29] Nada más, y nada menos. Hoy me he saltado a propósito dos cosas que merecen su propio vídeo: cómo se calcula la atención, con sus matrices, y cómo se entrena un modelo para que esas probabilidades salgan bien. Las fuentes, como siempre, en la descripción.

[15:43] Nos vemos en el siguiente.
