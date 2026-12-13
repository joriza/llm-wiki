# Así aprende una IA por dentro, explicado desde cero

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=HGKGbF-Bpgo)
- **Canal**: Variable Oculta
- **Publicado**: 2026-12-03
- **Recopilado**: 2026-12-13
- **Idioma**: es-419 (subtítulos manuales es-419 (manual), transcripción literal)
- **Duración**: 22:18

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Nadie le enseñó a una inteligencia artificial a responderte. No existe un programador que haya escrito, línea por línea, qué decir cuando le preguntas algo. Lo que hay adentro son números. GPT-3, un modelo de 2020, tiene 175.000 millones. Si escribieras uno por segundo, sin parar, tardarías más de cinco mil años. Y al principio todos estaban puestos al azar. Basura.

[00:24] Y de alguna forma, esos números se acomodaron solos hasta que la basura empezó a responder. La pregunta es cómo. Porque lo que hicieron esos números, en el fondo, fue equivocarse miles de millones de veces, y aprender de cada error. Pero ¿cómo aprende de un error algo que ni siquiera sabe qué es un error?

[00:42] La respuesta tiene la forma de una bola rodando por una montaña que nadie puede ver. Y para entenderla vas a tener que pensar como pensaron cuatro personas que nunca se imaginaron que estaban construyendo una inteligencia artificial. Una de esas ideas tiene casi doscientos años.

[00:58] Y otra, aunque no lo parezca, le dio a la IA un Premio Nobel… de Física. Pero antes de la montaña hay que entender la pieza más pequeña de todas. Y esa pieza se le ocurrió a un chico que se refugiaba en las bibliotecas.

[01:15] Detroit, años treinta. Según contó después su amigo Jerome Lettvin, un chico de unos 12 años se metió a una biblioteca huyendo de unos bravucones y se quedó adentro hasta que cerraron. En los estantes encontró los Principia Mathematica de Bertrand Russell, tres tomos que intentaban reducir toda la matemática a lógica pura. Los leyó en unos días, les encontró errores y le escribió a Russell para contárselos.

[01:38] Russell le respondió invitándolo a estudiar con él en Inglaterra. El chico no pudo aceptar porque tenía 12 años. Se llamaba Walter Pitts. A los 15 se escapó de casa, terminó en Chicago y allí conoció a Warren McCulloch, un neurofisiólogo con una pregunta en la cabeza. ¿Y si una neurona fuera, en el fondo, un interruptor lógico?

[02:01] La idea es que una neurona suma lo que le llega de otras, y si esa suma pasa un umbral, se dispara. Con algo tan simple ya se puede razonar. Mira esta neurona. Cada entrada pesa uno y el umbral está en uno y medio, así que con una sola señal no le alcanza, y solo se enciende cuando llegan las dos a la vez. Acaba de hacer, sin saberlo, la regla lógica del "y", el AND.

[02:23] Bájale el umbral a medio y basta una señal para encenderla. Ahora hace el "o", el OR. En 1943, McCulloch y Pitts publicaron que, encadenando interruptores así, se puede construir cualquier operación lógica. Había nacido la neurona artificial.

[02:39] Ojo con una idea muy repetida, que la IA "piensa como un cerebro". Es una imagen bonita. También es engañosa. Esto es una caricatura de una neurona real, y sus autores lo sabían. Y hay algo más importante. Esos pesos y ese umbral los acabamos de poner nosotros, a mano. Esta neurona no aprende nada.

[03:00] Para que aprendiera hizo falta alguien que no venía de las matemáticas. Venía de la psicología. El 8 de julio de 1958, el New York Times publicó que la Marina de Estados Unidos había presentado "el embrión de una computadora electrónica" que algún día podría caminar, hablar, ver, escribir, reproducirse y ser consciente de su existencia.

[03:26] No hizo ninguna de esas cosas. Lo que sí hacía era más modesto y, mirado con calma, más importante. Su creador, el psicólogo Frank Rosenblatt, de Cornell, la llamó perceptrón. Era una neurona como la de Pitts, pero sus pesos se corregían solos. En la demostración recibía tarjetas marcadas a la izquierda o a la derecha, y después de unas cincuenta pruebas ya sabía distinguirlas.

[03:49] Veamos cómo, en vivo. Tomemos la neurona del AND, pero esta vez sin darle los pesos. Empieza en cero, sin saber nada. Le mostramos un caso donde debía encenderse, y no se enciende. Se equivocó por uno. Antes de ver cómo lo resolvió Rosenblatt, piénsalo tú. La neurona tiene dos pesos. ¿Cuál subirías? ¿Uno, el otro, o los dos?

[04:14] Rosenblatt propuso corregirla así. Representado matemáticamente, a cada peso le sumas un pasito, eta, multiplicado por el error y por la entrada que le llegó. La tasa de aprendizaje, eta, decide qué tan brusca es cada corrección.

[04:30] En este caso suben los dos, porque las dos entradas estaban encendidas. Y aquí está el detalle. Solo se corrigen los pesos de las entradas que estaban encendidas, porque si una entrada vale cero, multiplicar por ella da cero. Tiene sentido, no le echas la culpa a quien no participó. Y si la neurona acierta, el error es cero y no se toca nada. Pasan los ejemplos una y otra vez, y los pesos, solos, terminan donde tienen que estar.

[04:53] Eso es aprender, en su versión más pequeña. Equivocarse y corregir un poquito en la dirección correcta. Los periódicos se volvieron locos. Y justo cuando parecía que las máquinas iban a aprenderlo todo, apareció un problema tan pequeño que cabía en una hoja.

[05:10] Piensa en un menú que dice postre o fruta, una de las dos. Si eliges una sola, cumples la regla. Si no eliges nada, o si quieres las dos, no. Esa regla tiene nombre en lógica, el "o exclusivo", o xor. Pongamos cada caso como un punto. Los que cumplen la regla quedan en dos esquinas opuestas, y los que no, en las otras dos.

[05:35] Lo que hace un perceptrón, visto así, es trazar una sola línea recta y decir de qué lado va cada cosa. Ahora te toca a ti. Traza una línea recta que deje los azules de un lado y los rojos del otro. No es que no estés viendo bien. No se puede.

[05:55] En 1969, Marvin Minsky y Seymour Papert, del MIT, publicaron un libro llamado Perceptrons donde demostraban con rigor que un perceptrón de una sola capa no puede resolver problemas como este. Y aquí hay un matiz que casi siempre se cuenta mal. Ellos sabían que con más capas el problema se podía resolver. Su duda era otra. Nadie conocía una forma de entrenar esas capas, y ellos eran muy escépticos de que existiera. Pero lo que mucha gente se llevó del libro fue una versión más simple, que las redes neuronales no servían. El dinero y el

[06:28] interés se fueron a otra parte, y a esa época se la conoce como el primer invierno de la IA. Para ver por qué tenían razón a medias, mira lo que pasa con dos capas. Una neurona del medio revisa que hayas elegido al menos algo. La otra revisa que no hayas pedido las dos cosas. Y la neurona final solo dice que sí cuando las dos del medio están de acuerdo. Recorre los cuatro casos y obtienes exactamente la regla del menú. Cero, uno, uno, cero.

[06:55] Cada neurona del medio traza su propia línea, y entre las dos atrapan a los azules. Pero fíjate en algo. Esos pesos los puse yo, a mano. Y esa era justo la duda de Minsky y Papert. Construirla a mano se puede. ¿Cómo aprende la red esos pesos sola, cuando tiene capas en el medio?

[07:15] Con una sola neurona era fácil, porque teníamos la respuesta correcta y la respuesta de la neurona, y su diferencia era el error. Pero las neuronas del medio no tienen respuesta correcta. Nadie le dijo a la neurona intermedia qué debía responder. Lo único que sabemos es que la salida final se equivocó.

[07:31] Así que a la fórmula de Rosenblatt, para ellas, le falta justo la pieza clave. Piensa cómo lo resolverías tú. Una idea que se le ocurriría a cualquiera es probar. Mueves un peso un poquito, vuelves a correr la red y miras si el error total subió o bajó.

[07:51] Si bajó, ese peso iba bien encaminado. Lo devuelves a su lugar y pasas al siguiente. Funciona, pero haz la cuenta. Para dar un solo paso necesitas correr la red una vez por cada peso. Una red moderna tiene millones, a veces miles de millones de pesos. Sería como revisar un auto de un millón de piezas desarmándolo pieza por pieza cada vez que hace un ruido raro.

[08:15] Y hay un segundo problema, más traicionero. La neurona de Pitts es un escalón, o vale cero o vale uno. Si mueves un peso un poquito, la salida casi nunca cambia. Sigue en cero, o sigue en uno. Es como intentar averiguar hacia dónde baja el suelo parado en un escalón perfectamente plano. No hay pendiente que sentir.

[08:33] Dos problemas. Repartir la culpa entre neuronas que no tienen respuesta correcta, y hacerlo sin probar peso por peso. Y para lo primero, la red tenía que poder sentir una pendiente. La pieza que faltaba llevaba más de cien años guardada en un cajón de la astronomía.

[08:52] Estás en una montaña, con los ojos vendados y en plena niebla, y quieres llegar al punto más bajo. No ves nada. ¿Qué haces? Tanteas con el pie, sientes hacia dónde baja más empinado y das un pasito para ese lado. Y repites. No necesitas ver el valle, solo la pendiente que tienes bajo los pies.

[09:15] En octubre de 1847, el matemático Augustin Cauchy presentó en la Academia de Ciencias de París una nota de tres páginas. Su problema eran las órbitas de planetas y cometas, que dependen de varias incógnitas a la vez, y despejarlas a mano era imposible.

[09:30] Su método fue exactamente el de la montaña. Medir cuánto te equivocas, ver hacia dónde baja más rápido esa equivocación y dar un paso hacia allá. Hoy lo llamamos descenso del gradiente. Para usarlo en una red, el error tiene que convertirse en una montaña, y para eso hay que medirlo con un número. Una forma muy usada, y la que usaron en el artículo de 1986 que veremos en un momento, es restar la respuesta de la red menos la respuesta correcta y elevarla al cuadrado.

[09:56] ¿Por qué al cuadrado? Mira estos dos ejemplos. Uno se pasó por uno y el otro se quedó corto por uno. Si los sumas tal cual, se cancelan y la red creería que lo hizo perfecto. Al cuadrado, los dos cuentan. Y de paso, un error de tres pesa nueve. Los errores grandes duelen mucho más que los chicos, que es justo lo que queremos.

[10:15] Ahora, la pendiente. En matemática, la pendiente en un punto tiene nombre, la derivada. Dice cuánto cambia el error si mueves un peso un poquito. Fíjate que es exactamente lo que intentábamos medir a mano moviendo perillas, solo que la derivada se calcula con una fórmula, sin tener que probar.

[10:34] Con muchos pesos tienes una pendiente por cada uno, y todas juntas forman una flecha que apunta hacia donde el error sube más rápido. Esa flecha es el gradiente. Para bajar, das un paso en la dirección contraria. Y aquí pasa algo bonito. Si haces esta cuenta para una neurona sencilla, derivando el error al cuadrado, lo que sale es casi letra por letra la regla de corrección que vimos hace un rato. El error multiplicado por la entrada. Esa regla no estaba puesta por capricho. Es lo que sale cuando bajas la montaña del error con el método de Cauchy.

[11:06] Cauchy quería ubicar cometas. Dudo mucho que tuviera en sus planes enseñarle a una máquina a reconocer tarjetas. Para que la red pudiera sentir pendientes había que quitar el escalón. La solución fue cambiarlo por una curva suave con forma de ese, la sigmoide. Pasa de cero a uno poco a poco, así que si mueves un peso un poquito, la salida también cambia un poquito. Ahora sí hay pendiente que sentir. A estas curvas que deciden cuánto se enciende una neurona se las llama funciones de activación.

[11:40] Quedaba el problema de fondo, las neuronas del medio. Para entender cómo se resolvió conviene pensar en engranajes. Si una vuelta del primer engranaje hace girar dos veces al segundo, y cada vuelta del segundo hace girar tres veces al tercero, entonces una vuelta del primero produce seis vueltas del último. Dos por tres. El efecto de una pieza sobre la última se obtiene multiplicando los efectos de cada paso intermedio. Eso es la regla de la cadena del cálculo.

[12:08] Hagámoslo con números en la red más pequeña posible. Entra un uno y pasa por un peso de 0,5, así que a la neurona del medio le llega 0,5. De ahí pasa por un peso de 2, y a la salida llega un uno. Queríamos que diera dos. Se quedó corta por uno, y con el error al cuadrado a la mitad, eso vale 0,5.

[12:30] La culpa del segundo peso depende de dos cosas, cuánto se equivocó la salida y cuánto le llegó desde atrás. Menos uno por 0,5. Menos 0,5. Ahora el peso escondido. Su efecto sobre la salida pasa por el segundo peso, que funciona como un engranaje y lo multiplica por dos. Su culpa es el error, por ese engranaje, por la entrada. Menos dos. Cuatro veces más que el otro.

[12:55] ¿Cuatro veces más? No me creas, comprobémoslo. Muevo el peso escondido apenas una centésima y el error baja casi dos centésimas. Ahora muevo el otro la misma centésima y el error baja medio centésimo. Cuatro veces menos, tal como predijo la cuenta. Y fíjate que lo que hicimos con la fórmula de los engranajes lo hicimos sin tener que probar.

[13:17] Ahora damos el paso de verdad, con una tasa de aprendizaje de 0,1. El segundo peso sube a 2,05 y el primero a 0,7. Volvemos a correr la red y la salida sube a 1,435. El error cae de 0,5 a 0,16, en un solo paso. Lo potente es que esto no se hace peso por peso. El error se calcula una vez en la salida y viaja hacia atrás, capa por capa, multiplicándose en cada engranaje y repartiéndose según cuánto influyó cada conexión. Con una sola pasada hacia atrás obtienes la pendiente de todos los pesos a la vez. Con la sigmoide,

[13:55] en cada engranaje aparece un factor más, su propia pendiente, pero la lógica es la misma. Por eso se llama retropropagación, en inglés backpropagation. La culpa se propaga hacia atrás. Paul Werbos la describió en su tesis doctoral en Harvard en 1974, pero casi nadie le prestó atención. En octubre de 1986, David Rumelhart, Geoffrey Hinton y Ronald Williams publicaron en la revista Nature el artículo que la puso en el centro, usando justo el error al cuadrado que vimos. Y mostraron algo todavía más sorprendente. Las neuronas del medio,

[14:30] sin que nadie se lo pidiera, aprendían por su cuenta a detectar rasgos útiles del problema. Y el problema de la hoja, el que había congelado todo, la red lo aprendía sola, partiendo de pesos al azar. Pero cuando empezaron a entrenar redes de verdad apareció un problema práctico. Ese mismo 1986, en un informe técnico de la Universidad Carnegie Mellon, David Plaut, Steven Nowlan y el propio Hinton describieron que la superficie del error está llena de barrancos, valles largos y angostos que le complican la vida al descenso simple.

[15:05] Veamos por qué con un valle de juguete, donde una dirección es diez veces más empinada que la otra. Arrancamos aquí y damos pasos de Cauchy. Mira la columna de b. Cambia de signo en cada paso. Como esa pared es tan empinada, la pendiente es grande, el paso se pasa de largo y cae del otro lado del valle. Mientras tanto, en la dirección a, que es por donde está la salida, avanza despacito. Zig, zag, zig, zag. Para que el error baje de una centésima necesita 24 pasos.

[15:35] Piensa en una canica rodando por ese valle. Una liviana rebota en cada pared. ¿Qué haría distinto una bola pesada? La bola pesada tiene inercia. Lo que ganó en la bajada la sigue empujando hacia adelante, y los empujones de lado a lado, que van una vez para cada lado, se cancelan entre sí.

[15:54] En 1964, el matemático soviético Boris Polyak publicó un método para acelerar este tipo de cálculos que hoy se conoce como el método de la bola pesada. A cada paso de Cauchy le sumas una parte del paso anterior, como si la bola recordara su velocidad.

[16:09] Con eso, en nuestro valle de juguete, y guardando la mitad de la velocidad anterior, llega en 13 pasos en vez de 24. En el aprendizaje automático a esto se le llama momentum, justo la palabra que usa la física para la cantidad de movimiento.

[16:23] Una advertencia honesta. Más inercia no siempre es mejor. Si en este mismo ejemplo guardas casi toda la velocidad, la bola se pasa de largo y tarda 69 pasos. Elegir bien esos números sigue siendo parte del oficio. Este valle lo puedes mover tú mismo, con y sin bola pesada; te lo dejo en la descripción para que pruebes qué pasa al cambiar la inercia.

[16:47] Con todo esto, uno pensaría que bastaba con apilar más y más capas. Pero cuanto más profunda era la red, peor aprendían las primeras capas. Casi no se movían. La culpa viaja hacia atrás multiplicándose en cada engranaje, y uno de esos engranajes es la pendiente de la sigmoide. El problema es que esa pendiente, en el mejor de los casos, vale 0,25. Un cuarto.

[17:12] Pasa por cinco capas y la culpa queda multiplicada por un cuarto cinco veces. Eso da una milésima, en el mejor caso. A las primeras capas les llega un susurro. Es como el juego del teléfono descompuesto, pero donde cada persona además habla cuatro veces más bajo.

[17:27] En 1991, Sepp Hochreiter, un estudiante alemán, identificó formalmente este problema en su tesis de diploma. Hoy se lo conoce como el gradiente que se desvanece. Una de las soluciones que terminó imponiéndose es casi ridículamente simple. Si la entrada es negativa, la neurona da cero. Si es positiva, la deja pasar tal cual. Se llama ReLU, y en la parte encendida su pendiente vale exactamente uno, así que la culpa pasa por ese engranaje sin achicarse.

[17:55] A veces, en ciencia, la gran idea es quitar en vez de poner. Durante años todo esto funcionó en problemas chicos. La prueba de fuego llegó en 2012, en un concurso de reconocimiento de imágenes llamado ImageNet, con más de un millón de fotos para entrenar y mil categorías. Alex Krizhevsky, Ilya Sutskever y Geoffrey Hinton, el mismo de 1986, se presentaron con una red profunda que juntaba casi todo lo que vimos. Retropropagación, momentum y neuronas ReLU, que según su propio artículo entrenaban varias veces más

[18:26] rápido que las anteriores. Todo en dos tarjetas gráficas de las que se usaban para videojuegos. El segundo mejor equipo se equivocó en el 26,2 % de las imágenes. Ellos, en el 15,3 %. Unos cuatro de cada diez errores menos. Ese año, mucha gente que había dejado de creer en las redes neuronales volvió a mirarlas.

[18:46] ¿Y qué aprenden de verdad todas esas capas? En 2013, Matthew Zeiler y Rob Fergus, de la Universidad de Nueva York, se asomaron dentro de una red de imágenes ya entrenada y encontraron algo precioso. Nadie se lo había pedido, pero las primeras capas habían aprendido a detectar bordes y manchas de color. Las del medio combinaban esos bordes en texturas y partes. Y las últimas, en objetos completos. Cada capa construye sobre la anterior, como las piezas de esta historia.

[19:13] El mismo ciclo, con otras piezas encima, está detrás de lo que reconoce tu voz, de lo que traduce un texto y de lo que te recomienda el siguiente video. Y también de los modelos de lenguaje con los que conversas. En su etapa más larga de entrenamiento, el ejercicio es casi infantil. Se le muestra un texto, tiene que adivinar la palabra que sigue, se mide cuánto se equivocó, la culpa viaja hacia atrás y los números se ajustan un poquito. Y eso se repite sobre una cantidad enorme de texto.

[19:41] Y llegó a lugares que nadie esperaba. Durante unos cincuenta años, predecir cómo se pliega una proteína a partir de sus piezas fue uno de los grandes problemas abiertos de la química y la biología. En 2020, Demis Hassabis y John Jumper presentaron AlphaFold, un modelo de IA que lo logró, y que desde entonces han usado más de dos millones de personas en 190 países.

[20:02] En octubre de 2024, en la misma semana, la Academia Sueca dio dos premios relacionados con esto. El Nobel de Química, en parte a Hassabis y Jumper por predecir la estructura de las proteínas. Y el Nobel de Física a John Hopfield y a Geoffrey Hinton, por usar herramientas de la física para crear los métodos en los que se basa el aprendizaje automático de hoy.

[20:23] Ya ves. No era que en física se les acabaran los temas. Y lo mejor es que este ciclo no es un secreto guardado en un laboratorio. Hoy puedes entrenar una red pequeña en tu propia computadora con herramientas gratuitas, y ver con tus ojos cómo la bola baja por la montaña.

[20:39] Ahora la parte honesta. Cómo aprende una red lo sabemos con detalle, y es lo que acabas de ver. Lo que todavía se investiga es por qué funciona tan bien. Las montañas de las redes modernas tienen millones de direcciones, y uno esperaría que estuvieran llenas de pozos donde quedarse atrapado. En la práctica, el descenso suele encontrar caminos que llevan a soluciones útiles. Hay varias explicaciones serias en discusión, y ninguna cierra el tema todavía.

[21:05] Y hay una pregunta todavía más cercana. ¿Tu cerebro aprende así? Durante décadas se pensó que la retropropagación era imposible en un cerebro, porque las neuronas reales no parecen mandar el error hacia atrás de esta forma. En 2020, el propio Hinton y un grupo de investigadores publicaron en Nature Reviews Neuroscience que el cerebro podría hacer algo parecido por otros caminos. Es una propuesta. Nadie lo sabe todavía.

[21:29] Lógica, psicología, matemáticas, cálculo y física. Ninguna de esas personas estaba pensando en máquinas que conversan. Cada una resolvía el problema que tenía delante. Nada de esto se inventó de golpe. Quizá alguna idea en la que alguien trabaja hoy, en un cuaderno o en una tesis que casi nadie lee, sea la pieza que falta en algo que todavía no existe.

[21:52] Quizá sea la tuya. Por cierto, te dejé un recurso para que juegues con todo esto. La montaña, la bola pesada y la red que aprende el xor, en la descripción. Cambia los números, rómpelas. Es la mejor forma de que se te quede.

[22:11] Y en el próximo video, una nave de la NASA que se perdió en Marte por un error de unidades.
