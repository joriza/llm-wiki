# Cómo medir componentes en una placa electrónica: lo que ningún tutorial te explica

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=xTpWXWoR2FI)
- **Canal**: TR3BOL ARGENTINA
- **Publicado**: 2026-08-24
- **Recopilado**: 2026-12-22
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 30:22

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] ¿Querés aprender a testear componentes de forma profesional? Antes de seguir, te adelanto que no es lo mismo medir en vacío, es decir, el componente suelto, que medirlo en la PCB. No es que el multímetro nos mienta, es que muchas veces lo podemos estar interpretando

[00:18] mal. En este video vas a aprender a medir los componentes principales de una placa, resistencias, capacitores, diodos, bobinas y con un multímetro común. No hace falta que tengas el último modelo. Pero sobre todo, vas a aprender lo que ningún tutorial te cuenta, experiencia real, criterio y

[00:38] sutilezas que son las que marcan la diferencia. Porque ahí es donde se pierden las horas y se cambian los componentes que en realidad estaban en buen estado, o viceversa, dejamos componentes que fallan. Soy Guada, fundadora y CEO de Treol Argentina. Con más de 700 desarrollos

[00:59] implementados para la industria, en más de 90 establecimientos y certificados por normas IPC CID, dejame que te cuente que en nuestros comienzos no solamente diseñábamos, sino que también reparábamos muchos equipamientos industriales existentes. Esas habilidades y experiencias nos fueron de

[01:18] gran utilidad para poder asentar las bases y conocimientos que aplicamos hoy a nuestros desarrollos. Todo lo que vas a ver en este video lo vamos a medir sobre placas nuestras, diseños reales que han sido probados, testeados y validados, no solo en nuestras instalaciones, sino también en industria

[01:36] y campo. Y además, en esta experiencia utilizaremos dos multímetros para medir uno con el otro y así puedas entender las diferencias cuando los colocamos en los diferentes modos. Y ahora sí, vayamos a todos nuestros experimentos, pero antes, si aún no lo has hecho, te

[01:55] invito a suscribirte a nuestro canal y a darle a la campanita para que no te pierdas de ningún contenido de valor que tenemos para vos. Pero antes de comenzar con cualquier técnica de medición que te vamos a enseñar en este vídeo, vamos a plantear tres reglas de seguridad. La primera, el

[02:15] circuito desenchufado siempre. Nunca midas resistencia, continuidad, un diodo ni capacitancia en un circuito energizado. Esas escalas inyectan su propia corriente. Si además hay tensión de afuera, en el mejor de los casos, la medición te da cualquier cosa. En el

[02:35] peor de los casos, te llevas puesta la protección de entrada del multímetro. Ojo con esto, el fusible interno que trae tu multímetro te salva solo en las escalas de corriente. Segunda regla, los capacitores guardan energía después de estar desenchufados y lo hemos visto en

[02:54] equipamientos abandonados hace años. Bancos de capacitores sin descargas que son muy peligrosos. Y una fuente conmutada de una PC, un televisor o una máquina industrial pueden estar cargadas a varios cientos de voltios, aunque los veas desenchufados. Y eso no te va a dar

[03:13] un cosquilleo, te va a tirar al piso. Antes de medir, descarga. De ahí viene la regla número tres, nunca descargues con un destornillador. Hacelo con una resistencia. El truco del destornillador cruzando los terminales te puede lastimar a vos y a los demás. Cuidemos,

[03:31] por favor, ante todo la seguridad. Luego de aplicar la resistencia al tipo y valor adecuado entre los terminales, te recomendamos que cuentes hasta 10 o 100 y recién ahí verifiques con el multímetro. Medí en continua que no haya tensión. Chequéalo dos veces. Y para más

[03:50] seguridad, espera 1 minuto y volvé a medir. Porque lo que nadie te dice es que los capacitores grandes se cargan solos después de haberse descargado. Este fenómeno se llama absorción dieléctrica. El dieléctrico devuelve carga que tenía atrapada. Un vas que dejaste en 0 puede estar en 30 V 1

[04:12] minuto después de que lo mediste. Por eso, en la práctica, la resistencia de descarga se tiene que dejar puesta mientras estás trabajando con la placa. No se saca hasta que terminaste. Ahora sí, con estas tres reglas bien claras y con un multímetro nos vamos a realizar todas nuestras mediciones.

[04:37] Para esta experiencia es importante que entiendas cómo funciona tu multímetro. En realidad, no importa mucho qué modelo tengas para estas mediciones sencillas, casi cualquier multímetro de buena calidad te va a servir. Lo que sí importa es que mínimamente tenga estas

[04:54] cuatro posiciones porque son las que vas a utilizar en el experimento. En primer lugar, el modo tensión, que se encuentra normalmente en el lado derecho de nuestro multímetro. Nosotros utilizaremos el lado continuo para esta experiencia. Los utilizaremos para delatar a cada uno cuando los ponemos en

[05:13] los modos de continuidad y diodo. Luego tenemos el modo resistencia, que normalmente se encuentra en el lado izquierdo de nuestro multímetro. Si giramos la perilla, podemos configurar en las distintas escalas de ohm. Por ejemplo, en el modelo UT33DT, el que tengo acá a mi izquierda, la

[05:36] escala mínima es de 200 ohm, mientras que en este otro multímetro, el UT890 de más, es de 600 ohm. En este caso tenemos una mejor resolución para bajas resistencias que en este caso si bien este modelo es menos complejo no será de utilidad para resistencias menores el

[05:56] tercer modo que vamos a utilizar es el modo de continuidad es el que tiene el simbolito de la onda de sonido en este modo si unimos las puntas debe de sonar o pitar y ojo este pitido significa que hay menos de 150 ohms entre las puntas dependiendo del modelo y esto no es lo

[06:18] mismo que estar en corto un corto es cero ohms por ejemplo si nosotros medimos la bobina de un relé es de 64,8 ohms y depende de tu instrumento puede sonar o no en este caso no va a sonar porque está limitada a 150 ohms el cuarto modo que vamos a utilizar es el modo diodo se encuentra en la misma

[06:42] ubicación que el modo continuidad solo que debemos seleccionarlo desde el botón amarillo y en la pantalla veremos el simbolito del diodo en este caso para los dos multímetros es exactamente igual solo que el simbolito se encuentra arriba esta es la escala más útil y la

[06:59] más subestimada lo que hace es inyectar una corriente chiquitita y mostrarte la caída de tensión de lo que tenés adelante no te la muestra en ohms te la muestra en volts con esta escala es que nosotros podemos testear diodos transistores leds mosfets y también micrófonos

[07:21] ahora que conocemos los cuatro modos de medición principales para estos experimentos vamos a conocer cuánta tensión nos entrega a través de este multímetro el modo diodo y continuidad de este otro lo primero que vamos a hacer es colocar en modo continuidad nuestro multímetro y en modo tensión el

[07:43] otro. Luego, para verificar, debemos unir las puntas positivas y negativas para cerrar el circuito. En este caso, el tester UT33D, el que tengo a mi izquierda, en modo continuidad nos está entregando 2.09 V. Ahora, le vamos a pedir a Emma que nos cambie a modo diodo para ver cuánta

[08:03] tensión nos entrega. En este caso, en el modo diodo tenemos 2.254 V de tensión entregada. Vayamos ahora a invertir el experimento. Colocamos en modo continuidad el tester UT890D, de más, y el otro tester en tensión. En este caso, el valor más cercano va a ser de 20 V. Volvemos a repetir el mismo

[08:25] procedimiento, uniendo las puntas positivas y negativas, y vemos que tenemos una tensión de 1.2 V para el modo de continuidad, y ahora, para el modo diodo, gracias, Emma, de 2.99 V. Déjame en los comentarios si alguna vez habías medido la tensión que te entrega tu multímetro en los distintos

[08:49] modos. Si prestaste atención, la diferencia entre el modo diodo y continuidad en este multímetro es mucho menor que en este otro, en el cual obtuvimos una tensión de 1.2 V y de casi 3 V. Estas diferencias las vas a ver reflejadas en los experimentos que te vamos a mostrar a continuación.

[09:10] Y antes de avanzar con nuestras pruebas, quiero comentarte un chequeo que pocas personas hacen antes de medir, y es verificar tu propio multímetro. Colocándolo en el modo continuidad, debemos unir las puntas y debe pitar, pero además, debe marcar 0,0. En este caso, corroboramos que este multímetro

[09:30] está funcionando correctamente. En caso de que nos marque otro valor, esta la puede estar en mal estado, y todas las mediciones que vas a realizar a continuación pueden no ser muy adecuadas o correctas. Esto es algo que en 30 segundos lo podés verificar y te ahorra después muchos dolores de cabeza.

[09:48] Vayamos a chequear el otro multímetro, cual también nos da 0.0. En el caso de que realices este chequeo y no te dé el valor de 0.0, tenemos dos alternativas. Podemos restar el valor que nos dé a todas nuestras mediciones pequeñas. La otra alternativa es que si tu multímetro

[10:08] tiene tecla de ril o 0, apretala con las puntas unidas y ya automáticamente te lo cera y te lo descuenta. En este caso este multímetro no lo tiene, pero te lo menciono para que lo tengas en consideración. Vayamos ahora a la medición de los componentes. Es importante que

[10:29] entendamos que no es lo mismo medir un componente solo que medirlo en una placa junto con otros componentes, ya que estas mediciones se van a ver afectadas. Vayamos ahora a ver el caso de las bobinas realizando mediciones de distintos tipos de bobinas, bobinas THT,

[10:49] bobinas SMD que hemos desoldado de unas de nuestras placas y bobinas THT tipo resistencias. Cuidado con estas bobinas porque suelen ser las que más problemas nos traen, ya que como vamos a ver ahora en el experimento de medición, cuentan con una resistencia interna bastante

[11:08] elevada. Muchas veces las colocamos para filtrar la alimentación, pero al haber picos de consumo, su caída es tan grande que genera que el microcontrolador se resetee. Una bobina, como bien sabemos, es un conductor enrollado. Como no está circulando corriente, no genera un campo

[11:27] y se y se comporta simplemente como si fuera un cable con una resistencia muy bajita. Para medir una bobina lo vamos a colocar en modo resistencia en la escala más baja. En este caso este instrumento tiene una escala de 600 ohm. En este caso este componente por catálogo tiene una

[11:47] resistencia interna de 0.12 ohm. Como este instrumento tiene una escala mínima de 600 ohm, tiene una resolución muy baja para un componente que por catálogo tiene una resistencia interna de 0.12 ohm. Por lo tanto vamos a cambiar el multímetro para verificar si medimos

[12:06] algo. Con este multímetro que tiene una escala más pequeña de 200 ohm, vamos a poder apreciar mejor la lectura. En este caso vemos una medición de 0.1 ohm, mucho más acertada que la del multímetro anterior. Ahora vamos a continuar midiendo la bobina SMD, vamos a seguir

[12:25] con el multímetro que tiene una mejor resolución. También nos entrega una medición de 0.1 ohm y por último vamos a medir la bobina tipo resistencia, la cual vamos a ver que es bastante elevada. Nos da 5.5 ohm. Otra bobina que podemos medir es la que se encuentra dentro del relé para su

[12:46] activación, en este caso con 5 veces C. Ahora vamos a medir la resistencia interna que tiene. También colocamos el instrumento en modo resistencia en la escala más baja, vemos que el relé tiene una resistencia de 64.9 ohm. Y me dirás, ¿por qué te muestro esto? Porque ahora hemos medido los

[13:08] componentes en vacío, pero vamos a medir los componentes en la placa, lo cual es totalmente diferente. Seguramente ahora quieras que pasemos a realizar la medición de los componentes sobre la placa, pero antes vamos a ver cómo se realiza la medición de algunos componentes más, como son los diodos.

[13:32] Recordemos que los diodos son dispositivos que permiten el paso de la corriente en un solo sentido. En este tipo de diodos hay una forma muy sencilla de saber cuál es el cátodo, negativo, y el ánodo, positivo. El cátodo negativo tiene una línea pintada o una banda gris, negra o blanca, no sé

[13:53] si la alcanzan a ver, alrededor de su cuerpo. De este lado, entonces, se va a encontrar el cátodo, que es negativo. El ánodo positivo es el lado que no tiene ninguna línea. ¿Cómo funciona la polarización? El comportamiento del diodo va a cambiar por completo según

[14:10] cómo lo conectemos. Por ejemplo, para el caso de una polarización directa, si nosotras conectamos el ánodo del lado positivo al positivo y el cátodo al polo negativo, vamos a ver que la electricidad sí puede pasar a través del diodo. Y ahora lo vamos a medir. En el caso de que lo coloquemos con una

[14:30] polarización inversa, es decir, esta puerta se cierra, el diodo va a bloquear la electricidad y no dejará pasar la corriente. Para poder medir este diodo, vamos a colocar en modo continuidad, tocar el botón de select y medir. Cuando medimos con polarización directa,

[14:51] ten en cuenta que en el modo diodo vamos a tener la medición en voltaje. Allá arriba vas a poder ver la unidad. En este caso, 0.578 cuando lo colocamos en polarización directa, permitiendo así que eh los electrones puedan pasar a través del diodo. Si realizamos el experimento al

[15:11] revés, con una polarización invertida, vamos a ver que el instrumento de medición no detecta nada. Vayamos rápidamente a ver otros ejemplos de diodo como son los diodos LED. Este caso es exactamente similar al anterior, solo que cuando permite la circulación de la corriente en una polarización

[15:32] directa, vamos a ver que el LED se enciende. ¿Cómo podemos identificar en estos casos cuál es el cátodo y cuál es el ánodo? Vamos a ver, no sé si se alcanza a ver que en el costado hay una parte del diodo que tiene una ranurita. La parte más recta es la que suele corresponder normalmente al cátodo

[15:53] negativo y la parte más panseadita es la que corresponde al ánodo positivo. Otra manera de poder identificar el ánodo y el cátodo suele ser que internamente las patitas del cátodo suelen tener un cuerpo más robusto que las patitas del ánodo. En este caso ahí se puede

[16:13] apreciar muy bien, tendríamos el cátodo negativo del lado derecho y el ánodo positivo del lado izquierdo. Para chequear si esto está correcto podemos medir. Recordad que para polarización directa conectamos cátodo negativo al terminal negativo del multímetro y ánodo positivo a la punta positiva del

[16:34] instrumento. En este caso vemos que nos da una medición de 1.862 V. Es correcta nuestra lectura visual del LED. Ahora tenemos casos en el cual esta regla no se cumple como pasa con este LED que si nosotros observamos vemos que la parte más panseada, más gordita, es la de la derecha, entonces

[16:55] podríamos asumir que estamos teniendo el ánodo del lado derecho, el ánodo negativo, y el cátodo del lado izquierdo. Entonces haríamos la medición de la misma manera. Vamos a ver en este caso que no hay conducción de la corriente. Por lo tanto esto no se cumple para este LED, pero si te queda

[17:14] la duda siempre la regla que sí funciona es la de la ranurita. Aquí se puede apreciar que la cara plana está en realidad de este lado, que es nuestro ánodo negativo. Ahora, si medimos, vamos a ver que el instrumento nos va a dar un valor de medición. 1.595 y no sé si se alcanza a ver que enciende

[17:37] el LED de color rojo. ¿Qué pasa si nosotros queremos medir en nuestra PCB un diodo? Estos cuatro de acá son diodos SMD. Lo que hemos hecho nosotros es desoldar este que está acá para poder realizar la medición del componente en vacío y comparar los resultados con la medición del

[18:00] componente directamente en la placa. En este caso, en este diodo SMD, no sé si se alcanza a ver que lo hemos extraído de la placa. Del lado derecho se puede ver la línea que nos marca el cátodo negativo. En esa dirección vamos a conectar el multímetro para poder realizar la medición del componente.

[18:20] Colocamos el componente sobre la mesa en la misma orientación y procedemos con la medición. Vamos a ver que obtenemos un valor de 0.490 V. Si medimos en el sentido contrario, en polarización invertida, vamos a ver que el instrumento de medición nos va a dar OL.

[18:44] Ahora sí, realizamos esta misma medición del diodo en nuestra PCB trébol. Si realizamos la medición directamente en la placa, vemos que de un valor de 0.490 V bajó a 0.058. Veamos con otro diodo, 0.059 y el tercer diodo también nos da 0.058. ¿Qué pasa si lo medimos con polarización

[19:11] invertida? En este caso nos da el mismo valor, 0.058, el segundo 0.058, igual que con polarización directa, y ya nos podemos imaginar lo que va a dar el tercer diodo, 0.058 V. Conclusión, este diodo, a simple vista, pareciera que está conduciendo en ambos sentidos, no está cumpliendo su

[19:35] función correctamente, o podemos creer que está dañado. Pero en realidad lo que está pasando es que se ve afectado por el comportamiento de la bobina de nuestro relé. Lo que pasa es que en nuestra PCB, y lo decimos con conocimiento de causa, porque hemos realizado nosotros mismos el diseño, el

[19:54] diodo está colocado en antiparalelo con la bobina, donde el diodo cumple la función de rueda libre, con la función de evitar sobrepicos, que si te interesa saber más detalles del funcionamiento, te dejamos el vídeo por acá arriba para que puedas profundizar todos estos conceptos.

[20:13] Ahora vamos a ver más en detalle por qué ocurre este fenómeno. Como la bobina del relé está conectada en antiparalelo con el diodo de nuestra PCB, esto es equivalente a si colocásemos un diodo y una bobina enrollados uno con el otro y midiéramos. Y este fenómeno ocurre

[20:33] principalmente por esta regla, lo de baja impedancia tapa a lo de alta impedancia. En este caso, la bobina tiene mucha menos impedancia que el diodo. Y entender esto te puede dar una gran diferencia y orientación a la hora de reparar o de testear tu PCB. En este caso, vamos a poder medir la bobina

[20:55] desde nuestra PCB directamente, pero para poder obtener la información de si el diodo está funcionando correctamente, lo vamos a tener que desoldar, como hicimos anteriormente, para poder realizar su medición correctamente. Esto aplica para una placa SMD donde el diodo

[21:12] es superficial, pero si nosotros tenemos una PCB, como en el caso de las placas que realizábamos anteriormente, y tenemos un diodo THT, simplemente levantando una de las patas, nosotros vamos a poder medir el valor de este componente. Y por último, para que nos dé una

[21:31] medición similar a la de la PCB, vamos a realizar lo mismo que con la bobina, pero directamente con el mismo relé. Podemos observar que obtenemos la misma medición, 0.056 en un sentido y 0.056 en el otro sentido, exactamente igual que si estuvieran directamente en la

[21:53] PCB. Este es un caso muy sencillo, ya que como es un diseño nuestro, conocemos muy bien cómo están conectados los componentes, pero hay que tener en cuenta que cuando estemos reparando o trabajando con una PCB que no conocemos por completo, pueden haber pistas o conexiones que afecten en nuestras

[22:10] mediciones. Por lo tanto, ten siempre en cuenta la regla de que rige el componente de menor impedancia. Déjame saber en los comentarios si estás aprendiendo cosas que no sabías, aunque parezcan muy simples, sobre los instrumentos de medición y los componentes. Y además, por supuesto, no

[22:27] olvides de suscribirte a nuestro canal si te está gustando todo este contenido que estamos creando para vos. Otro elemento importante de verificar en tus circuitos es el capacitor, siempre con las medidas de seguridad que recomendamos al principio de este video.

[22:47] Por más de que parezca un capacitor de tamaño chico, puede tener una capacidad considerable. Y es una falta habitual en los diseños que vemos que los capacitores se eligen muy al límite de su tensión de trabajo y con el tiempo se van degradando. Por eso es importante

[23:05] verificar su capacidad de carga y descarga y confirmar que no estén abiertos ni en cortocircuito. Para poder realizar esta medición debemos colocar el instrumento en modo continuidad como explicamos al principio del video y lo colocamos directamente en paralelo con el capacitor y vamos a escuchar un

[23:25] pitido cuya duración es proporcional a la capacidad del componente. Cuando el pitido cese invertimos la polaridad y repetimos la prueba. Deberíamos escuchar el pitido cada vez que cambia de polaridad. Para estas mediciones vamos a cambiar de tester ya que este tiene un pitido

[23:46] continuo, así podemos evitar confusiones. Vamos a medir este capacitor de 220 microfaradios.

[24:03] Ahora vamos a medir este capacitor de 470 microfaradios, su pitido es más largo, no necesariamente tiene que ser el doble. Y por último vamos a medir este capacitor que es de 10 microfaradios para verificar que el pitido sea mucho más cortito que en los anteriores.

[24:34] Ahora, muy importante, no confundas esto que te estoy enseñando con medir capacitancia. El test de pitido es un test cualitativo de carga, no nos da un valor. Un capacitor puede pasar este test de pitido y darnos un sonido y aún así estará arruinado, ya sea porque perdió capacidad o aumentó su

[24:59] resistencia interna, llamada ESR, y es la falda número uno en capacitores electrolíticos. En este caso, este multímetro tiene la opción de medir capacitancia con una escala de hasta 100 mF. Esto nos va a permitir poder hacer pruebas con varios de los capacitores que tenemos. Recordemos que para

[25:22] capacitores electrolíticos es importante que respetemos la polaridad. Donde se encuentra la franja blanca es el negativo y del otro lado vamos a medir el positivo. Para este capacitor de 10 μF realizamos la medición. Esperamos un ratito y nos da 10.05 μF. Este capacitor está en óptimas

[25:45] condiciones. Probemos con este capacitor de chuc chuc chuc 470 μF. Recordemos respetar la polaridad. 471 μF. Perfecto. Y por último, vamos a realizar una prueba con este capacitor MK, el cual no tiene una polaridad, por lo tanto, vamos a medirlo directamente y es un capacitor de 100 nF.

[26:14] Si lo medimos del otro lado, da prácticamente el mismo valor, por lo que está en óptimas condiciones. Si te está gustando este vídeo, déjanos saber en los comentarios si querés que te enseñemos cómo armar tu propio instrumento de medición, tanto para medir inductancia como capacitancia. Y,

[26:36] por supuesto, no olvides de suscribirte a nuestro canal para que no te pierdas de ningún contenido de valor que tenemos para vos. Con un comportamiento similar al de un capacitor, podemos medir directamente una placa desde la bornera de alimentación, en este caso 5 VCC, en la

[26:58] bornera reforzada verde. Una buena práctica que enseñamos en nuestros cursos es que agregues capacitores en la entrada de la alimentación, así como filtros bien calculados. Por lo tanto, esta placa se va a comportar desde la bornera como un capacitor elevado. Vamos a comprobarlo.

[27:27] ¿Y para qué nos sirve realizar este experimento? Principalmente porque al observar el pitido, nosotros vemos que el capacitor se carga y se descarga, pero si el pitido no cesara nunca, significa que existe un cortocircuito en la alimentación de nuestra PCB. Datazo.

[27:49] Ahora que sabemos que la placa no está en cortocircuito, podemos hacer pruebas de continuidad en cada una de las redes de nuestra placa. Por ejemplo, te mostramos únicamente para el caso de GND. Para eso, vamos a fijar la punta negativa de nuestro tester en el negativo o GND de nuestra bornera, que

[28:08] la vincula con la red de GND de toda la placa. Dejamos firme la punta en este lugar y con la otra punta medimos continuidad en todos los puntos de GND de la PCB. Vayámoslo viendo juntos. Por ejemplo, en este punto tenemos continuidad. GND. No sé si se alcanza a ver.

[28:33] Perfecto. En los demás puntos no debería de haber continuidad. De esta manera te aseguras que no están en cortocircuito las demás señales o alimentaciones, Y que si tienes conducción en todos los mismos puntos de la red. Es decir, que no se ha cortado ninguna pista ni camino

[28:56] en nuestra PCB. Por supuesto, todo esto es un punto de partida para este fascinante mundo en miniatura. Hay muchísimos más componentes y cosas que podemos ir ampliando. Si te interesa, por supuesto, puedes dejarnos en los comentarios. Y además, si quieres profundizar e ir un paso más allá para

[29:15] vos diseñar estas propias placas que tengan tu logo y que hagan todas las funcionalidades que vos quieras, puedes empezar ya mismo con nuestro curso de diseño de PCB esencial, si estás comenzando y nunca utilizaste un software de diseño, o nuestro curso de diseño de PCB avanzado, si ya te animas

[29:32] a dar el salto a SMD y a comunicaciones y alimentaciones más robustas e industriales. Gracias por quedarte hasta el final de este video. Espero que hayas aprendido muchísimo y te hayamos agregado muchísimo valor para que puedas aplicar todas estas mediciones en todos tus

[29:54] circuitos. Recordad, si quieres llevar un paso más allá tus proyectos, puedes capacitarte con nosotros en nuestros cursos de diseño esencial y avanzado para llevar tus proyectos al siguiente nivel. Si te ha gustado este video, déjamelo saber en los comentarios. Y por

[30:12] supuesto, no dejes de compartirlo con todas aquellas personas a las cuales les puede ser de muchísima utilidad. Nos vemos en los próximos videos. Chao, chao.
