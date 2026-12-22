# Así pueden saber que usaste IA

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=ZFzkZnJbxGI)
- **Canal**: Marta Arroyo 🥷
- **Publicado**: 2026-12-02
- **Recopilado**: 2026-12-13
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 13:59

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Igual no lo sabes, pero cada vez que generas contenido con inteligencia artificial, este contenido lleva una marca. Una marca que la mayoría de las veces es invisible, pero que lo identifica como hecho con inteligencia artificial. Y sí, también aplica a los textos que generas con Claude, con ChatGPT o con Gemini. En este vídeo te voy a explicar cómo marcan sus textos Claude, ChatGPT y Gemini sin que te des cuenta y al final te cuento qué puedes hacer y qué modelos usar para evitarlo.

[00:27] Cuando oímos marca de agua, pensamos en un logo semitransparente en una esquina. Esa es solo una de las opciones, la más sencilla y evidente y aplica a las imágenes, pero hay más porque algunos modelos de inteligencia artificial introducen una señal en el contenido mientras lo crea. Da igual que sea audio, que sea vídeo o que sea texto.

[00:45] Sí, texto también. Tú no ves la marca, pero está ahí y puede ser detectada por quien tenga la clave. Vamos a empezar por los archivos de imágenes y vídeo. En imágenes de archivos con metadatos es fácil de ver. La forma más sencilla de marcar el contenido generado con inteligencia artificial es pegarle una etiqueta. Una etiqueta que va a los metadatos. No va dentro de la foto, sino en el archivo. Dentro de un MP4, un JPEG hay datos que no se ven, con qué cámara se tomó la imagen, cuándo se tomó,

[01:13] etcétera. Hay un estándar para esto que se llama C2PA. Las empresas de inteligencia artificial lo usan para añadir una ficha que dice qué modelo generó la imagen, pero este método enseguida se queda corto, ya que en cuanto haces una captura de pantalla de la imagen, pues tienes un archivo nuevo y hasta luego C2PA. Por tanto, idearon un método para incluir algo que no vaya pegado al archivo, sino dentro de la propia imagen. Eso hace, por ejemplo, SynthID, el sistema de Google DeepMind

[01:43] que OpenAI también usa ahora en sus imágenes. Este sistema lo que hace es cambiar muy ligeramente el color de muchos píxeles repartidos por toda la imagen. Son cambios súper sutiles que no vas a ver, pero juntos forman un patrón, una especie de firma invisible. Y para conseguirlo se entrenan dos redes neuronales la vez. Una aprende a meter la señal sin que se note y la otra aprende a encontrarla incluso después de comprimir la imagen, de recortarla o cambiarle el brillo. Ahora, aunque hagas

[02:10] una captura, la marca sigue ahí porque va embebida dentro de los propios píxeles. Con el audio pasa algo parecido. Un audio se puede representar como un espectrograma, una imagen de qué frecuencias suenan en cada momento. La marca se mete ahí y hace cambios que el oído no llega a percibir y, por tanto, lo mismo aplica a vídeos, porque los vídeos Al final, un vídeo no deja de ser una sucesión de imágenes con su sonido.

[02:35] Así que se marcan las dos cosas, por un lado la imagen y por otro lado el audio. Así que los archivos de vídeo, audio e imagen, vienen doblemente marcados. Por un lado, en los metadatos y, por otro lado, dentro del propio contenido, tanto en el audio como en las imágenes. ¿Y qué pasa con los textos que generas con inteligencia artificial y los pegas en otro sitio? ¿Cómo se marcan que están generados con inteligencia artificial?

[02:57] Aquí no se meten caracteres invisibles ni se añade nada. La marca está en el propio texto generado. Para ello, déjame explicarte cómo funcionan estos modelos de inteligencia artificial en 30 segundos, una cosa súper rápida. Un modelo de lenguaje genera texto palabra a palabra. En realidad son tokens, trozos de palabras, pero para entenderlo te voy a hablar de palabras. En cada paso mira todo lo que lleva escrito y calcula qué palabra puede venir después y con qué probabilidad. De entre las

[03:25] palabras candidatas con más probabilidad de ser la siguiente, elige una al azar según su probabilidad. La añade al texto y repite el proceso. Por eso un mismo prompt no da lugar siempre a la misma respuesta, tiene ligeras variaciones.

[03:40] Bueno, pues en ese momento, en el momento en el que el modelo de inteligencia artificial tiene todas las palabras candidatas para seleccionar la siguiente, ahí es cuando Claude o Gemini esconden la marca, su firma invisible.

[03:54] Por tanto, la marca no está en el texto, sino en qué palabras se eligen. Imagínate que tienes una amiga o un amigo y pactáis una lista. Cada vez que podáis elegir entre dos palabras equivalentes, usaréis una palabra de la lista. Entonces, escribes un texto y nadie que no conozca que tienes un código secreto de palabras con tu amigo, pues no hará nada porque no se cambia el significado del texto. Sin embargo, tu amigo con la lista en la mano cuenta cuántas veces has usado una palabra de

[04:24] la lista, una de las palabras pactadas. Si te dejas la lista en casa y escribes un texto, pues coincidirá más o menos la mitad de las veces con las palabras de la lista, pero si estás escribiendo el texto usando esa lista, ese código secreto, habrá muchas más palabras que coincidan y cuanto más largo sea el texto, más coincidencias habrá con palabras de la lista y más fácil será detectar que ese texto se ha generado según el código que has acordado con tu amigo. Con esto más o menos te puedes

[04:51] hacer una idea de cómo funcionan las marcas de agua que introducen los modelos de inteligencia artificial en los textos. La marca de que el texto ha sido generado por inteligencia artificial está en la elección de las propias palabras del texto, pero como imaginarás, un modelo de lenguaje no tiene una lista de sinónimos que usar, sino que elige entre decenas de miles de opciones. ¿Cómo marcan el texto entonces Claude, Gemini y ChatGPT? Google y Anthropic usan el mismo método o casi.

[05:18] El que usa Gemini se llama y Google Deep Mind lo publicó en 2024 y Anthropic marca los textos de Claude con una versión propia de ese método. La pieza central se basa en que en lugar de elegir al azar la siguiente palabra directamente dentro de las candidatas más probables, el modelo organiza una especie de eliminatoria entre las opciones. Además, hay una clave secreta que es la misma que se utiliza después para detectar si el texto ha sido marcado y generado por inteligencia

[05:46] artificial y que decide quién gana cada enfrentamiento entre las palabras candidatas. Te lo voy a explicar con el ejemplo del propio paper. El texto es mi fruta tropical favorita es y el modelo después, cuando va a elegir la siguiente palabra, le da un 50% de probabilidad a mango, un 30% de probabilidad a lichi, un 15% de probabilidad a papaya y un 5% de probabilidad a durian. En esta eliminatoria, el modelo no elige una palabra al azar, sino que de todas las candidatas hace varios sorteos para

[06:17] montar el cuadro y las enfrenta por parejas. Mango era la más probable, así que aparece varias veces. Entonces, ¿quién decide qué palabra gana cada enfrentamiento? La clave secreta. Funciona como un árbitro con unas preferencias que solo conoce la empresa que ha diseñado esa clave y que cambian según las palabras que van antes. Leída por una persona, la frase es normal, pero a lo largo de un texto largo, las palabras que aparecen son una y otra vez las elegidas a partir de la clave. Así

[06:45] que quien conoce la clave detecta la marca de que el texto ha sido generado utilizándola. Esto no modifica el significado del texto generado porque solo se elige entre las palabras que el modelo ya había preseleccionado como candidatas, así que una palabra que no elegiría nunca no llega a entrar. Google lo comprobó con unos 20 millones de respuestas desde Gemini, la mitad con marca y la mitad sin ella, y los usuarios no notaron la diferencia. Para ver si un texto tiene marca, el detector

[07:13] toma el texto, recalcula con la clave los ceros y unos de cada palabra en todas las rondas y hace la media. Un texto escrito por una persona no tiene ninguna relación con la clave, por lo que sus ceros y unos son como lanzar una moneda normal al aire. La media sale cerca de 0,5. Un texto marcado como generado por inteligencia artificial está hecho de palabras que ganaron las eliminatorias anteriores y esos torneos premiaban los unos. Es como tener una moneda ligeramente trucada a la hora de

[07:42] elegir la siguiente palabra que genera el modelo de inteligencia artificial. Y esto tiene sentido, porque con pocas tiradas no se distingue si la moneda está trucada. Con pocas palabras no se puede saber con certeza si un texto ha sido generado por inteligencia artificial. Si sacas con una moneda seis caras de 10 veces que tiras la moneda, puede ser perfectamente normal. Sin embargo, si sacas 600 caras de 1000 tiradas, pues ya a sospechar de la moneda. Por eso, cuanto más largo es el

[08:11] texto que generas, más fácil es detectar si ha sido generado por inteligencia artificial o no. Según el paper de Google, con un modelo pequeño la marca se detecta en alrededor del 22% de los textos de 50 tokens, en la mitad con textos de 100 tokens y en cerca del 87% cuando el texto tiene 400 tokens.

[08:32] OpenAI, por su lado, usa un método que se llama text grain. En cada paso el modelo calcula las probabilidades de la siguiente palabra, como hace normalmente. A partir de ellas la clave secreta prepara varias versiones de esas probabilidades, cada una inclinada hacia palabras distintas. Imagina que tienes un calendario secreto que cada día dice día azul o día rojo. Los días azules te vistes de azul y los rojos te vistes de rojo. Al final del año has llevado los dos colores casi por igual, así que

[09:00] nadie va a notar nada en tu ropa. Es decir, el significado del texto no va a cambiar, pero quien tiene el calendario ve que casi siempre llevabas el color que tocaba en el calendario. Es decir, tu texto estaba generado por inteligencia artificial. Text grain, el algoritmo de OpenAI, hace lo mismo con las palabras. Una vez generado el texto quien tiene la clave ve que las palabras coinciden con la que tocaba muchas más veces de lo que daría el azar. Es decir, que para detectar si fue generado por

[09:29] inteligencia artificial necesitas la clave. Bueno, si has llegado hasta aquí ya tienes clarísimo cómo funciona el proceso por el que los modelos de inteligencia artificial marcan el texto que han generado. Una marca invisible que tú no vas a poder ver. Ya sabes que la marca se crea cuando el modelo selecciona las palabras que genera. Cada palabra que genera y es detectada por la clave es una señal de que el texto podría haber sido generado por inteligencia artificial. Cuanto más

[09:53] fuerte es la señal mayor es la seguridad que tiene el detector de que el texto ha sido generado con inteligencia artificial, pero puedes debilitar esa señal y, por tanto, reducir la seguridad que tiene el detector al marcar el texto como generado por inteligencia artificial. Primero, como te decía antes, si el texto es muy corto, no puede haber suficiente señal. Cuanto más largo sea el texto, mayor es la probabilidad de que el detector sea capaz de identificar si ha sido generado

[10:21] con inteligencia artificial. Segundo, en los casos en los que solo hay una posibilidad para la siguiente palabra, el texto en estos casos es casi fijo o muy estructurado, no hay posibilidad de aplicar todo el proceso que introduce la marca dentro de la siguiente palabra.

[10:37] Pasa, por ejemplo, en matemáticas que las fórmulas son las que son, el siguiente token que va a generar está determinado, o a la hora de generar código, que son estructuras fijas y que si tiene un grado de elegir una palabra en lugar de otra, es posible que el código no funcione. En esos casos, el modelo no tiene libertad a la hora de generar las palabras, por lo que no puede dejar esas pistas que lo identifica como generado por inteligencia artificial. Tercero, si editas el texto que ha generado la

[11:07] inteligencia artificial, vas a debilitar esa señal. OpenAI dice que cambiar el 10% de las palabras por sinónimos baja la detección de alrededor del 92% al 66% y si cambias un 25% de las palabras por sinónimos, la detección va a bajar al 17 %. O sea, que casi no va a poder detectarlo. Y cuarto, si pasas el texto por otro modelo para reescribirlo o traducirlo, ese modelo va a elegir sus propias palabras con otra clave o sin ninguna y la marca original se pierde.

[11:38] Así que ya sabes, la marca se va a borrar quitándole lo que la hace detectable. O son textos cortos o contenido fijo como la generación de código o editar el texto que ha generado el modelo de lenguaje a fondo o usar otro modelo de por medio para reescribirlo manteniendo el mismo significado. Y muy importante, la marca dice que un modelo eligió esas palabras, no dice quién tuvo la idea. Si escribes un texto y le pides a Claude que lo traduzca, la traducción lleva marca de generado por inteligencia artificial,

[12:09] aunque tú escribieras el texto original, porque en este caso Claude ha elegido cada palabra. Si por el contrario solo le pides que pula un texto que ha escrito tú, va a cambiar muy poquitas palabras, entonces puede incluir la marca en partes que tocó. Y al revés, que no se detecte la marca de generado por inteligencia artificial no demuestra que lo escribiera una persona. Puede venir de un modelo que no marca, puede venir de un modelo abierto que corre en el ordenador de alguien o de un texto

[12:37] muy muy editado. Por eso ninguna de las dos empresas abre su detector de texto a cualquiera. OpenAI lo limita a investigadores y organizaciones aprobadas y Anthropic a reguladores, medios, investigadores y centros educativos que lo soliciten. Y una cosa más, tal vez te interese saber que estas grandes empresas de inteligencia artificial han decidido marcar los contenidos generados por sus modelos por la Ley Europea de Inteligencia Artificial, pero no todos los modelos marcan el texto generado por

[13:08] inteligencia artificial de la misma manera, aunque, como te digo, es obligatorio según la Ley Europea de Inteligencia Artificial. Google marca el texto de Gemini desde 2024. Anthropic empezó a marcar el texto de sus modelos a partir de Opus 4.7 en agosto de 2026 en todo el mundo y añade la ficha C2PA a los archivos que genera Claude. Pero aunque OpenAI marca sus imágenes con C2PA y C2PA el texto de ChatGPT y Codex solo se marca en la Unión Europea y en su API es opcional. Así que nada, que sepas que

[13:42] cuando generes el próximo texto con ChatGPT, Claude o Gemini va a haber una marca que eventualmente se va a poder leer. Está marcado como generado por inteligencia artificial.
