# Cómo AI sabe todo lo que dices

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=_s7UnVJq6k8)
- **Canal**: Platzi
- **Publicado**: 2026-12-12
- **Recopilado**: 2026-12-31
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 20:06

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Las gafas de Mark Zuckerberg no solamente toman fotos, sino que te están grabando todo el tiempo, pero ahora los AirPods también. Hay audífonos que están grabando el entorno todo el tiempo. Los modelos de voz se están volviendo tan buenos que están por todas partes.

[00:14] Por ejemplo, yo tengo un Tesla y en Tesla hay un botón de grog donde uno simplemente lo oprime y uno puede tener conversaciones muy buenas en tiempo real. Pero esto tiene efectos de segundo orden porque significa que todo lo que digas va a ser recordado por AI, no grabado, recordado. AI se va a acordar de todo lo que digas, incluso cuando no estás grabando, incluso cuando no estás recordando. Parte de esto es porque han cambiado mucho las arquitecturas de inteligencia artificial recientemente.

[00:42] En las primeras versiones, lo que había era un proceso en cascada. Primero los usuarios hablaban y eso lo recibía un modelo que transformaba la voz a texto. Ese texto era transcrito a lo que un modelo de texto normal podía entender y a partir de ahí, con su inteligencia, genera una respuesta en texto que luego se conectaba en cascada con otro modelo de texto a voz.

[01:04] Y así ocurrían las conversaciones. Luego se empezaron a entrenar modelos en tiempo real, modelos en vivo como Gemini 3.8 Live o ahora el Gemini 4 Live, etcétera, que en tiempo real hacen todo. El modelo tiene la inteligencia del texto y la inteligencia del audio integrados en los dos. De esa manera, cuando yo hablo, tengo una respuesta prácticamente inmediata porque el modelo nunca tiene esa conversión intermedia de voz a texto o texto a voz. Lo que hace el modelo en cambio es responder de una

[01:32] manera instantánea. Pero en ocasiones los modelos necesitan responder con más inteligencia. Entonces hay unos nuevos modelos de cascada intermedia que primero te responden en tiempo real con audio, pero si necesitan pensar más y necesitan prender la cadena de razonamiento o usar un modelo más inteligente, como típicamente lo llaman, entonces te dicen en voz alta, déjame pensar en esto un momento.

[01:53] Y luego de pensar en eso por un momento, ahí sí se ponen a procesarlo de voz a texto, texto razonamiento, razonamiento output de audio. Eso crea cosas muy interesantes. Si ustedes quieren implementar soluciones de este estilo, Platzi se los enseña. Todo esto lo explicamos en nuestro curso de fundamentos de LLMs, que a pesar de ser de fundamentos, es muy avanzado y un curso extremadamente popular. Hay varios modelos que ustedes pueden usar para implementar en sus proyectos. Les voy a

[02:18] mostrar un par de ejemplos el día de hoy en este programa. Por ejemplo, mi modelo favorito en este momento es de Microsoft, ¿quién lo diría? MAI, eso significa Microsoft AI. Whisper 2.5 es de los modelos más veloces y más precisos y funciona superbién en español. Lo más interesante que tiene este modelo es que es muy barato. El modelo es capaz de procesar voz a muy, muy, muy, muy bajo costo. De hecho, el cálculo es que hoy en día es posible transcribir todo el entorno que escuchan los oídos de una persona sin

[02:48] parar por un año entero, más o menos por 876 dólares, lo cual es un precio completamente razonable para una inmensa cantidad de personas. Y tengan en mente que hoy esto es apenas el inicio. Estos costos van a van a seguir bajando, van a seguir bajando, van a seguir bajando. Y My Whisper 2.5 es un modelo relativamente avanzado. Hace unas horas, antes de empezar a grabar este programa, Google anunció Gemini Transcribe Live 1 y Gemini Transcribe 1, que intenta ser aún más barato que el de Microsoft y que

[03:18] dice que es mucho mejor para cuando tiene que grabar en entornos que tiene grandes cantidades de ruido. De hecho, ellos dicen que ellos pueden grabar hasta 8 horas sin interrupciones, que esto es muy importante porque los, así como los modelos de lenguaje tienen la ventana de contexto y tienen como un millón de tokens y estas cosas, eh estos modelos tienen también una ventana de contexto, que en este caso están midiendo por horas de grabación.

[03:44] Entonces la ventana de contexto funciona por completo hasta 8 horas de transcripción en el caso del modelo de Google. ¿Qué se puede hacer? Por ejemplo, se puede hacer un simulador en tiempo real como el que Platzi tiene en los cursos de inglés y otros cursos. En los en todos los cursos de inglés de Platzi tenemos estos simuladores que permiten a las personas practicar su conversación de inglés. Entonces, por ejemplo, este es de nuestro clase más básica, curso inglés básico A1 para

[04:08] principiantes. Miremos cómo funciona. Hi Freddy. I'm Sofia Ramirez. This is my first online English meetup. Nice to meet you. How are you? I am fine. Good. What's your name? My name is Freddy. F r e d d y. Nice to meet you, Freddy.

[04:34] How old are you? How dare you talk to me this way? I don't like you. Oh, sorry. I mean, just your age. How many years do you have? I think you're being discriminatory to me right now. I'm sorry, Freddy. I don't want that.

[04:52] En fin, y luego, por supuesto, nuestro sistema va a revisar el contenido de la llamada, me va a ranquear, va a ir viendo lo que estoy haciendo bien y todo lo demás. Todo esto funciona con estos modelos que les estoy mencionando por detrás, que son modelos en tiempo real de transcripción. Entonces, pues aquí me está diciendo las cosas que hice bien, cuáles clases debería repetir, etcétera.

[05:09] Modelos de transcripción y de voz en tiempo real salen todos los días, así como salen modelos de código, modelos de texto, etcétera, etcétera. Hoy en día, el que aparentemente tiene la menor cantidad de errores es el modelo que internamente usa Zoom para sus llamadas, seguido por el de Microsoft, seguido por el de Gemini que les conté, seguido por el de Grok. [se aclara la garganta] Pero así como en el mundo de los LLMs hay modelos abiertos, aquí también. Y esta semana salió un modelo que se llama

[05:32] Cohere Transcribe 2, que es increíble. Este modelo es realmente bueno. Miren que acá Cohere Transcribe 2 está muy cerca en resultados al de Zoom y supuestamente mejora al de Microsoft. Pero lo más interesante es que ese modelo tiene una versión que se llama Transcribe 2 Nano, muchísimo más pequeña, que usa mucho menos memoria RAM y que cabe en la memoria RAM de un computador normal. Lo que quiero que ustedes observen acá es que ustedes podrían poner a correr ese modelo en sus

[06:02] navegadores, en sus computadoras o teléfonos ahora mismo. Hay dos proyectos que les quiero mostrar. Uno de estos está acá en GitHub, que es de Simon Willison, que él es la persona que hizo Django en Python. Es cogir-transcribe-UI.

[06:15] Pero el otro es este, lo encuentran en Hugging Face, perdón, en Hugging Face. Se llama Earshot. Earshot pone a correr este modelo en sus navegadores. Simplemente lo descargan a la memoria RAM y ya está. Yo tengo este computador en el que estoy haciendo esta transmisión en vivo que luego va a quedar en YouTube. Es un Apple eh MacBook Pro M4 Max con 36 GB en RAM. Es un computador decente con una GPU buena, no es increíble. Y en este mismo instante estoy corriendo múltiples de estos modelos además de grabar este

[06:46] video. Entonces observemos. Esto que ustedes están viendo acá es la transcripción en tiempo real de todo este programa de Platzi Live desde que arranqué. Observen cómo me autodetecta diferentes voces. Detectó la voz de Ofelia, detectó que la voz de Juan Explosions que está detrás del streaming es diferente y el resto del tiempo está detectando mi voz.

[07:04] Y aquí está, por supuesto, hablando. A la derecha ustedes ven el script en tiempo real hablando y a la izquierda tienen el transcript. Y ahí va a continuar. Yo puedo cambiarle aquí al timeline para entender en qué momento se dijo qué cosa. Y todo esto es un proyecto open source que no está corriendo en un servidor. Esto está corriendo en mi máquina, yo no estoy gastando tokens. Y aquí está WhisperFlow. Otra herramienta que corre en tu teléfono o en tu computadora que inicialmente era una herramienta para

[07:36] transcribir lo que tú decías a texto y reemplazar tu teclado por transcripción de voz. Yo la uso todo el tiempo, es muy buena. También puedes usar la que es nativa del navegador, pero esa herramienta tiene una opción que se llama Notetaker. Y aquí pueden ver como el Notetaker está traduciendo una vez más en tiempo real esta misma conversación. Ojo, Notetaker usa dos modelos de WhisperFlow. Uno es un modelo local que está generando la primera versión de las voces que yo tengo, y

[08:03] luego, cuando yo deje de grabar, va a mandarlo a la nube; va a mandarlo a servidores de WhisperFlow donde un modelo de inteligencia artificial más avanzado va a verificar el transcript y le va a agregar mejores notas de grabación, en qué segundo se dice cada palabra, quiénes son los diferentes dueños de las voces, etcétera.

[08:20] Y todo esto me está permitiendo a mí grabar básicamente cualquier reunión de mi vida. Mucha otra gente usa Granola. Granola corre también en el teléfono, corre en el navegador, corre en el computador y toma notas constantemente.

[08:31] Captura notas de las llamadas por Zoom, captura notas de lo que tú hablas en el mundo real, etcétera. Recientemente hubo un estudio en Estados Unidos donde se le preguntaron a 500 empleados si estaban usando notas o si veían el uso de notas en reuniones con inteligencia artificial. Un tercio de las personas dijeron que habían usado un anotador o que un anotador había estado en sus reuniones y solamente a un tercio de ellos les pidieron permiso antes de grabar. No se pide permiso. Y la cosa se

[08:55] pone peor. Mi fabricante favorito de audífonos, Nothing, los que hacen estos Nothing, los Nothing Ear, me encanta esta marca, la amo, me fascina. Ellos lanzaron un nuevo eh unos nuevos audífonos, los Nothing Ear Note, que tienen grabación constante con transcripción en tiempo real que queda dentro de la app de Nothing. Entonces ustedes usan audífonos de toda la vida y sin necesidad de sacarse los audífonos, mientras tengan los audífonos, el micrófono de los audífonos captura todo

[09:22] el ruido que tus oídos típicamente capturarían y graba todo lo que dices. Y si no es suficiente y quieres un micrófono aún más avanzado, la caja con la que tú cargas los audífonos se vuelve un micrófono. Y a mí esto no me gusta.

[09:36] Nada de lo que yo les acabo de decir me hace feliz, de hecho me genera una especie de horror cósmico inconcebible porque primero que todo porque no se puede evitar. Esto son cosas que pues que ya pasaron, pero es porque esto habla de que este es el fin de la privacidad.

[09:51] Ahora sí en serio. Y ojo, yo sé que aquí hay cínicos que dicen que eso ya ha pasado y que cuando yo hablaba, pero es que ustedes no entienden. Mucha gente creía que cuando hablaban con un amigo de una marca de panties, no, es que estoy usando los panties de teflón y de repente llegaban a la casa y les empezaban a salir anuncios de panties de teflón, eso es porque él les había escuchado el micrófono. Eso es mentira.

[10:13] Eso es porque uno no entiende cómo funcionan los algoritmos de recomendación del comercio electrónico. Lo que realmente pasó es que los sistemas de publicidad tienen el grafo de tu red social muy claro. Ni siquiera tienen que entenderlo porque está estructurado en una red neuronal hace mucho tiempo, mucho antes de ChatGPT.

[10:31] Entonces, estos sistemas hace rato que ya saben quiénes son tus amigos y la probabilidad de que si un amigo tuyo compra algo, tú también lo compres. Entonces, cuando tu amigo se compró los pantis de teflón, te empezaron a salir anuncios a ti incluso antes de que tuvieras la conversación donde tu amigo te contó de los pantis de teflón.

[10:48] Entonces, esa es la razón, no es porque te hablaron, no necesitaban escuchar el micrófono. Pero ahora sí. Ahora sí están escuchándose todos los micrófonos y los datos son completamente caóticos. No es como que se los esté llevando todo Microsoft o Sam Altman o Dariba Modei o Elon Musk o cosas por el estilo. A veces quedan grabados en el computador de un usuario, a veces depende de la suscripción que tú tengas, a veces, ¿qué pasa si el transcribir es copiado y pegado entre diferentes LLMs? Es muy

[11:18] caótico y no es legalmente claro. Entonces es difícil ponerle reglas por más Unión Europea que uno pueda hacer. También es el fin de la memoria imperfecta, porque ahora uno puede hacer un total recall, uno puede hacer un recordatorio perfecto y absoluto de en tal fecha pasó tal cosa, tal cual como episodio de Black Mirror. Y quiero reiterar, los cínicos están equivocados.

[11:41] Esto nunca había pasado. Esto no era tecnológicamente posible. La razón por la que esto es alarmante son dos. Una, porque ahora sí se puede. Y dos, porque la ciencia ficción y los anuncios de Google y de Facebook les han hecho creer que ya se podía. Entonces esto viene nuevo y prenormalizado.

[12:01] Y como está prenormalizado, porque la gente es tonta y sobre gente la gente es tonta cuando se siente muy inteligente. ¿Eso cómo aplica a mí? La introspección viene en el siguiente programa de Platzi Live. Hoy no vamos a hablar de eso, hoy a hablar de que esa sensación de superioridad nos impide aprender y en este caso esto es algo nuevo que hay que aprender. Nunca había pasado porque nunca había sido económicamente viable y tecnológicamente posible en escala lograrlo. No con este nivel de calidad,

[12:30] no con este nivel de simpleza, no con esta escala, no con tan poco uso de la batería, no con tan alta precisión, no tan distribuido. Es increíble. De hecho, estoy seguro que en este momento ya hay mensajes en el chat o en los comentarios diciendo lo mucho que esto ya se podía hacer. Esto no se podía hacer. Esto es nuevo y como es nuevo, hasta ahora vamos a empezar a ver los efectos de segundo orden. Hasta ahora vamos a empezar a ver las cosas que no sabemos que hay bien. Y no puedes elegir no ser parte. Esa es la

[13:01] otra cosa que es bien No lo puedes simplemente decir, esto no me gusta, entonces, ¿saben qué? Me voy de internet y no quiero que me graben porque no lo puedes elegir. No se puede elegir porque todo el mundo lo va a hacer. Uno cuando sale a la calle no puede elegir que 30 cámaras de la ciudad lo esté grabando a uno o que un helicóptero esté ni siquiera es un helicóptero porque ahora la policía tiene drones con cámaras gran angulares de ultra alta resolución grabándonos todo el tiempo y luego volviendo a darle

[13:28] replay a los movimientos de todos los seres humanos en una ciudad, que eso es hoy en día trivial. Entonces esto cómo cambia la cultura, empezando por cosas simples. ¿Cómo cambia, por ejemplo, en tu oficina la cultura de las reuniones? La cultura de las reuniones en tu compañía no va a cambiar ya mismo, va a cambiar cuando empiecen a haber consecuencias. Es decir, apenas dos o tres personas de tu equipo de trabajo empiecen a recibir regaños o sean despedidos o tengan algún otro tipo de consecuencia negativa por

[13:56] algo que dijeron hace semanas en una reunión que un transcript permitió que emergiera, ahí es donde de repente todo el mundo va a entender. Ah, yo debo cuidar mucho mis palabras cuando hable en las reuniones porque todo lo que diga ahora sí en serio puede ser usado en mi contra. Otro es que va a aumentar el valor de reunirte en persona sin teléfonos. Ustedes van a sentir, oye, podemos hablar, pero podemos como caminar y tener el celular en airplane mode y no tener dispositivos, porque te

[14:26] quiero contar algo profundo, te quiero contar algo interno mío que que no quiero que nadie más sepa. Y en un rato les quiero contar antes de que se acabe el video algo que tiene que ver con eso y conmigo que me rayó mucho en las últimas semanas, pero sí, es completamente real.

[14:42] Es completamente real. Es va a haber mucho más valor. Imagínense el valor de ir a caminar por la montaña, de irse a dar un paseo en el borde del mar, de ir a un parque, pero sin internet, sin teléfonos. También esto va a crear muy probablemente un teatro de cumplimiento y reuniones sombra. El teatro de cumplimiento es que como uno sabe que todo queda grabado, uno empieza a pensar lo que va a decir en la reunión y las reuniones dejan de ser auténticas y se vuelven simplemente un checklist que por

[15:09] detrás un LLM está automáticamente vigilando de las personas. Y luego las las conversaciones duras uno las tiene lejos de los teléfonos, uno las tiene en el pasillo, en la terraza, en el cafecito, alejado del transcribo oficial de la compañía. Esto, que curiosamente debería aumentar la transparencia de la compañía, lo que realmente va a terminar haciendo es creando estructuras de poder que ocurren más en la sombra, haciendo que el poder esté aún más opaco, lo cual es un efecto

[15:38] colateral curioso. También va a crear una destrucción de la mentoría honesta. Si yo sé que me están grabando, yo no te voy a decir la verdad de una manera tan transparente y cruda, muy probablemente voy a cuidar de una manera muy particular mis palabras. Entonces, las personas que se sienten frágiles, esto va a ser algo muy positivo porque entonces nunca van a ser violentados de manera verbal, pero para el resto de las personas van a perder una oportunidad gigantesca de obtener una perspectiva

[16:01] muy muy muy especial y muy única de alguien más. Y hay una cosa que ustedes de pronto no han pensado y es la implicación legal. Ustedes han visto que a veces tenemos acceso a unos correos privados de la industria de la tecnología. Por ejemplo, tenemos acceso a este correo de Elon Musk, donde Elon Musk le envía los founders originales de OpenAi, entre ellos Greg Brockman, Sam Altman, Ilya Sutskever, Mira Murati, este correo donde les dice que ya no se aguanta más y que OpenAI tiene que ser una non

[16:29] profit o que abran otra cosa, pero que no se pongan a jugar con su plata. O este correo de Sam Altman donde Sam, esto es un mensaje de texto realmente, le pregunta, mira, oye, direccionalmente cómo van? Sati y los otros están ansiosos, direccionalmente muy mal.

[16:41] Okay, pueden terminar rápido, hay mucha presión de Microsoft por un update. Y mira le dice Sam, esto es muy malo, antes de que lo lo lo despidieran. Esto es un proceso que se llama Discovery. Discovery es un concepto legal, es el proceso a través del cual las cortes y los juzgados le exigen a las compañías y a los individuos que reciben una demanda que entreguen a la corte toda la evidencia.

[17:05] Y uno está legalmente obligado a entregarla. De esa manera, de repente, en cortes legales terminan los chats de Slack de una compañía, terminan las capturas de pantalla de WhatsApp de alguien. Esto puede pasar. Esto va a colapsar Discovery si de repente los transcripts de las reuniones también aparecen, porque por ahora las reuniones solamente aparecen en las notas que alguien tomó, pero nunca en un transcript de muy alta resolución. Esto también es, damas y caballeros, el fin

[17:33] del chisme casual. Este es uno que a mí me duele mucho y les prometí que les iba a contar de esto. El hace unas semanas me vi con alguien cercano con quien tuve una conversación personal profunda. Y en un punto le hice el chiste, oye, no me estarás grabando con tu granola, ¿verdad? Y esta persona se puso nerviosa como jajaja. Y luego pasó que personas importantes de mi vida se enteraron de una manera tergiversada, como una versión horrible de lo que yo dije. Y fue como, wow, esta persona en la que yo

[18:01] confié probablemente sí estuvo grabando algo porque fue como con una precisión muy alta y fue a tratar de joderme la vida. Y me recordó, uno ahora no puede asumir en ninguna reunión con nadie que no lo están grabando. Hay gente que usa granola todo el tiempo en su teléfono y se les olvida que está prendido y autodetecta el micrófono, entonces probablemente para contar un chisme la cultura va a cambiar y ahora nos toca decir, oye, te quiero hablar de algo personal, pero estás seguro que nada en

[18:31] tu teléfono o en tu o en tu reloj o en tus gafas o en tus audífonos está grabando. Y eso es muy Pero entonces también viene un último factor, un último efecto de segundo orden que yo lo llamo la hipervaloración de la experiencia humana cruda.

[18:49] Porque si todo esto pasa, no vamos a valorar nada más que el mundo donde esto no ocurre. Yo no olvido que hace unos años yo estuve en Burning Man, en la mitad del desierto y eso me tuvo sin internet por ocho o nueve días, que es la mayor cantidad de tiempo que he estado sin internet.

[19:06] Y fue espectacular. Los primeros dos o tres días me resistí mucho, pero luego sentí como mi cerebro se desinflamaba. Yo necesito volver a repetir una experiencia así, se las recomiendo a todos ustedes. No tienen que ir a Burning Man, no tienen que ir a la mitad del desierto en medio de un montón de hippies, pero vale por completo la pena desconectarse a internet y empezar a tener, sobre todo con nuestro grupo de amigos, familiares y allegados, tiempos de de verdad dejar nuestro dispositivo

[19:32] de vigilancia absoluta en la casa. Estos son los dispositivos muy útiles, estas son tecnologías muy interesantes y muy poderosas que pueden hacer cosas maravillosas como los simuladores para los cursos de inglés u otros simuladores que tienen las clases de Platzi.

[19:44] Pero esto de la grabación absoluta no, no veo cómo no va a tener efectos de segundo orden negativos para la humanidad. Lo bueno es que tenemos agencia y decisión y podemos elegir cuando no ser parte de ello, pero no se trata de pedir el favor, se trata de realmente alejarnos, por lo menos en momentos específicos, de ese pedazo de internet y la tecnología.
