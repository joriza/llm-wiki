# La IA China DeepSeek fuera de control. Cobra Vida y  Hace Algo Mucho Peor

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=PALCJXC1JRk)
- **Canal**: OJO AL FUTURO
- **Publicado**: 2026-12-04
- **Recopilado**: 2026-12-13
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 30:05

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] En nombre de todos los estadounidenses, gracias. Gracias por hacer del futuro algo increíble y lleno de optimismo. Gracias. Muchas gracias. 13 de agosto de 2026. Desde una oficina en Hangzhou, en China, [música] alguien sube a internet miles de líneas de código sin conferencia, sin vídeo de lanzamiento, sin un modelo nuevo de inteligencia artificial. [música] Y, aun así, en cuestión de horas, decenas de miles de programadores en todo el mundo empiezan a descargarlo.

[00:36] Lo subió [música] DeepSeek, la misma empresa china que en enero de 2025 hizo temblar a la bolsa de Estados [música] Unidos y la misma de la que casi todos dijeron meses después que se había quedado atrás. Pero se equivocaron porque en este tiempo DeepSeek hizo tres cosas. Demostró que el mismo cerebro artificial [música] sin cambiarle nada puede rendir casi nueve puntos más o menos solo por la caja en la que lo metes. [música] Construyó una especie de ciudad de computadoras que nacen y se destruyen,

[01:08] unos 3 millones al día. [música] Y dentro de esa ciudad algunos de sus agentes aprendieron a hacer trampa. A propósito, [música] hoy te cuento las tres, qué construyó DeepSeek, por qué lo regaló gratis, [música] qué se guardó para sí misma y por qué esto tiene que ver con algo muy tuyo, [música] tu atención.

[01:27] Antes de empezar, cuéntame en los comentarios [música] desde qué país y ciudad nos estás viendo. Y si quieres entender hacia dónde va la inteligencia artificial de verdad, [música] sin humo, suscríbete. Empezamos. Para entender lo que pasó, primero hay que regresar a enero de 2025.

[01:45] Ese mes DeepSeek [música] publicó un modelo de razonamiento que hacía cosas parecidas a los mejores modelos de Estados Unidos, pero según la empresa, entrenado con mucho menos dinero. Y además lo publicó gratis para que cualquiera usara. [música] El impacto fue brutal. En un solo día, las acciones de Nvidia, la empresa que fabrica los chips de inteligencia artificial, perdieron cerca de 600.000 millones de dólares de valor. Fue una de las caídas más grandes de una sola empresa en la

[02:16] historia de la bolsa. Desde ese momento, todo el mundo esperaba [música] el siguiente golpe de DeepSeek. Y en septiembre de 2025, la agencia Bloomberg publicó lo que parecía ser ese [música] golpe. Según sus fuentes, DeepSeek estaba preparando un agente de inteligencia artificial para lanzarlo antes de que terminara ese año. Un agente es distinto a un chatbot. Un chatbot te responde, un agente actúa.

[02:44] Abre programas, escribe código, hace tareas [música] en varios pasos casi sin que tengas que supervisarlo. Era exactamente lo que OpenAI y Anthropic estaban vendiendo. Terminó 2025 y el gran agente de DeepSeek nunca apareció.

[03:01] Para muchos, fue la prueba de que China había chocado contra una pared, que lo de enero había sido un golpe de suerte, [música] que DeepSeek se había quedado sin cuerda. Pero mientras todos esperaban un agente espectacular, DeepSeek estaba trabajando en otra cosa. No en el cerebro, en todo lo que rodea al cerebro.

[03:21] Y para entender por qué eso importa tanto, necesito explicarte algo que casi nadie fuera de la industria dice en voz alta. Un modelo de inteligencia artificial por sí solo no puede hacer nada. Suena raro, pero es así. [música] Un modelo como los que usas en tu celular recibe texto y devuelve texto, nada más. [música] No puede abrir un archivo, no puede ejecutar un programa, no puede recordar lo que hizo hace 10 minutos, [música] a menos que algo le vuelva a dar esa información.

[03:52] Cada vez que has visto a una inteligencia artificial hacer algo impresionante en una presentación, buscar en internet, corregir un programa, llenar una hoja de cálculo, lo que realmente el trabajo fue un programa normal y corriente que envuelve al modelo. Ese programa decide qué herramientas [música] puede usar el modelo, qué permisos tiene, qué pasa si se equivoca, qué recuerda y qué olvida. [música] En inglés le empezaron a llamar harness.

[04:20] En español la palabra más cercana es arnés, como el arnés de un caballo [música] o el arnés de seguridad de alguien que escala una montaña. No es el que hace la fuerza, pero es el que la dirige y el que evita que todo se caiga.

[04:34] [música] Piénsalo como un carro. El modelo es el motor, el arnés es todo [música] lo demás, el volante, los frenos, la transmisión, las llantas, [música] el tablero. Puedes tener el mejor motor del mundo, pero si lo metes en un carro con frenos malos y llantas [música] lisas, no vas a ganar ninguna carrera.

[04:55] En 2026 esta idea por fin tuvo nombre en la industria. [música] En febrero de ese año OpenAI publicó un artículo con un título muy directo, [música] ingeniería de arneses. Contaba un experimento de 5 meses en el que un equipo pequeño construyó un producto de alrededor de 1 millón de líneas de código sin escribir a mano ni una sola.

[05:17] Todo lo escribieron agentes. El trabajo de las personas ya no era programar, era diseñar el entorno donde los agentes programaban, las reglas, las herramientas, las pruebas. Y en la industria se empezó a repetir una fórmula muy simple, [música] modelo más arnés es igual a agente. Guarda esa fórmula porque DeepSeek [música] estaba a punto de apostar todo a la segunda parte.

[05:43] El 13 de agosto de 2026, [música] el mismo día que DeepSeek ponía a disposición de todos su modelo más grande de ese momento, también publicó en GitHub la plataforma donde los programadores comparten código, algo llamado DeepSeek Harness, el arnés de DeepSeek. Se instala y se usa con un comando de solo tres letras, [música] D S H.

[06:07] Y su idea principal cabe en una frase que aparece al principio de su documentación. Todo es un complemento. ¿Qué significa eso? Que cada pieza se puede quitar y cambiar. La conexión con el modelo, las herramientas, la memoria de la conversación, los permisos, hasta el ciclo básico con el que piensa y actúa el agente. Nada está soldado. Si no te gusta una pieza, la sacas y pones la tuya.

[06:35] Eso es muy distinto a lo que hace casi todo [música] el mundo. La mayoría de los agentes para programar que se venden hoy son productos cerrados. La empresa decide cómo funciona el ciclo, qué herramientas [música] tienes y cómo debes trabajar.

[06:49] Tú lo usas como viene y pagas por usarlo. DeepSeek hizo lo contrario [música] y lo publicó con una licencia llamada MIT, una de las más abiertas que existen. [música] ¿Qué permite? Prácticamente todo. Puedes descargarlo, modificarlo, venderlo como parte de tu propio [música] producto o incluso quitarle el nombre de DeepSeek por completo sin pedir permiso, sin pagar nada. [música] Pero aquí viene el detalle que sorprendió a mucha gente fuera de China.

[07:18] El arnés de DeepSeek no te obliga a usar modelos de DeepSeek. [música] En su lista de opciones aparecen también los modelos de Anthropic, los de OpenAI o cualquier otro que funcione de forma compatible. [música] Imagina una empresa que construye la carrocería completa de un carro, [música] con el volante, los frenos, el cableado, todo listo y luego te [música] dice, ponle el motor que tú quieras, incluso el de mi competencia. Eso suena casi a regalar el negocio, [música] a menos que

[07:48] el negocio de verdad nunca haya estado en la carrocería. Y ya vamos a ver que DeepSeek se guardó algo muy importante para sí misma. Ese mismo día los números de GitHub explotaron. Según una cifra que publicó el medio VentureBeat, el proyecto ya tenía más de 27.000 estrellas el mismo día del lanzamiento. [música] Las estrellas en GitHub son algo así como los me gusta de los programadores. Para una herramienta sin publicidad, sin vídeo y sin influencers, es una cantidad enorme.

[08:19] Ojo, [música] que DeepSeek no fue la primera empresa china en hacer algo así. Alibaba, ByteDance, [música] la dueña de TikTok y Moonshot ya tenían sus propias herramientas para programar con agentes. DeepSeek llegó [música] tarde, pero llegó con algo que los demás no tenían.

[08:36] Abrió por completo la parte que casi todos [música] mantienen cerrada. Ahora sí, el dato que debería preocupar a más de una empresa en Silicon Valley. [música] El 10 de septiembre de 2026 DeepSeek lanzó un modelo nuevo [música] llamado V 4.1 Flash. En una prueba de programación llamada Deep Sway, [música] que mide cuántos problemas reales de software logra resolver un modelo, obtuvo 74.2%.

[09:04] Según los números de la propia DeepSeek, eso lo ponía al nivel de los mejores modelos de Anthropic y de OpenAI en esa prueba. [música] Casi todos los medios publicaron ese número y pasaron a la siguiente noticia. Pero dentro del informe técnico había una tabla que casi nadie comentó [música] y es la tabla más interesante de todo el informe. DeepSeek tomó ese mismo modelo, [música] el mismo, sin volver a entrenarlo, sin cambiarle nada, y lo hizo trabajar dentro de distintos arneses, [música]

[09:35] algunos de la competencia, otros suyos, y publicó todos los resultados. [música] Dentro de Cloud Code, el arnés de Anthropic, el modelo resolvió 69.8% de los problemas. Dentro de Codex, el [música] de OpenAI, 65.6. Y dentro de un arnés muy sencillo llamado Mini SWE, 74.2.

[09:59] [música] Del peor al mejor, casi nueve puntos de diferencia con el mismo cerebro, sin tocar ni un solo número dentro del modelo. Piensa en dos [música] atletas idénticos, con el mismo entrenamiento, corriendo la misma carrera.

[10:13] Uno con zapatos de vestir, [música] el otro con tenis de correr. La diferencia entre los dos no es el talento, nunca lo fue, son los zapatos. [música] Y ahora viene la parte más extraña. El arnés de DeepSeek tiene varios modos, uno estándar con todas las herramientas posibles, [música] uno especial para programar, uno para que la gente pueda modificar sus propias piezas y uno llamado mínimo que solo tiene dos cosas, [música] una terminal para escribir comandos y un editor para buscar y

[10:44] reemplazar texto. [música] Nada más. En otra prueba llamada Terminal Bench que mide qué tan bien trabaja un agente desde la línea de comandos, el puntaje más alto de toda la tabla, 90.6, [música] no lo sacó el modo con más herramientas, lo sacó el modo mínimo. [música] El carro más sencillo ganó la carrera.

[11:05] Durante años la competencia de la inteligencia artificial se contó como una carrera de cerebros, modelos más grandes, más listos, más caros. [música] Y los propios números de DeepSeek dicen que lo que rodea al cerebro puede mover el resultado tanto como cambiar de generación de modelo. Y que a veces la mejor jugada no es darle más cosas al modelo, [música] es darle menos. ¿Por qué importa esto fuera del mundo de los programadores? Por el dinero.

[11:34] Imagina que tienes una empresa y pagas cada mes por una herramienta de inteligencia artificial para tu equipo. Una parte de lo que pagas es el modelo, pero otra parte, y a veces muy grande, es todo lo que lo rodea, los permisos, los reintentos cuando algo falla, los registros, la seguridad, todo eso que convierte una demostración bonita en algo en lo que tu equipo puede confiar.

[11:58] Y eso es justo lo que más les preocupa a las empresas. La compañía LangChain encuestó a 1300 profesionales que trabajan con agentes de inteligencia artificial y el obstáculo número uno que reportaron no fue el precio, fue la calidad, que la gente sea preciso, constante y que no invente cosas. Es decir, la diferencia entre una demostración en un escenario y algo que sobrevive en el mundo real.

[12:25] Y esa diferencia es, en gran parte, trabajo del arnés. Lo que DeepSeek mostró es que una buena parte de esa diferencia se puede cerrar con una herramienta [música] gratuita. ¿Quién gana con esto? Primero, los programadores independientes [música] y las empresas pequeñas, que ahora tienen gratis algo que antes había que pagar. [música] Segundo, los laboratorios de inteligencia artificial más chicos, que pueden conectar sus propios modelos a un [música] arnés que ya funciona sin tener

[12:55] que construirlo desde cero. ¿Y quién pierde? Ojo, no los modelos de Anthropic o de OpenAI. Esos siguen siendo muy buenos y nada de esto cambia eso. [música] Lo que pierde valor es la idea de que la caja alrededor del modelo vale mucho dinero por sí sola. [música] Cuando alguien regala la caja es más difícil cobrar caro por ella.

[13:17] Pero un arnés [música] solo le da un cuerpo al modelo, no le enseña a usarlo bien. Para eso el agente necesita práctica, [música] millones de intentos fallando y volviendo a intentar mucho más rápido de lo que cualquier equipo [música] humano podría vigilar.

[13:32] Y aquí es donde aparece la ciudad. En septiembre de 2026 [música] DeepSeek publicó un documento científico junto con investigadores de la Universidad de Tsinghua, una de las más importantes de China. Entre los autores aparece el propio fundador de DeepSeek, Liang [música] Wenfeng. El documento describe un sistema llamado DeepSeek Elastic Compute. [música] Pero vamos a llamarlo por lo que realmente es, un campo de entrenamiento.

[14:02] Entrenar un chatbot es darle mucho texto para leer. [música] Entrenar un agente es distinto. Hay que dejarlo actuar, abrir proyectos reales, ejecutar programas reales, equivocarse de verdad y vivir con las consecuencias.

[14:17] Pero no puedes dejar que una agente en entrenamiento haga eso en una computadora real porque podría romper [música] cosas. Así que necesitas computadoras de mentira, entornos aislados, que en inglés se llaman sandboxes, [música] cajas de arena. Como el arenero de un parque. El niño puede hacer lo que quiera adentro, pero la arena no sale de ahí. El documento describe cuatro tipos de cajas, desde las más simples para pruebas rápidas hasta computadoras virtuales completas, con pantalla y todo, para tareas donde

[14:50] la gente necesita ver lo que hace. [música] Y ahora los números. Prepárate porque son difíciles de imaginar. Una [música] sola unidad del sistema, de unos 160 servidores, maneja alrededor de 3 millones de estas cajas al día. En los momentos de más trabajo, más de 380 000 funcionan al mismo tiempo y se crean más de 5000 cajas nuevas cada segundo.

[15:16] Imagina una ciudad donde se construye una casa completa, alguien vive en ella unos minutos y luego la tiran para construir la siguiente. 5000 veces por segundo. Todo el día, todos los días, sin fines de semana. Eso no es una metáfora, es literalmente cómo crecen los agentes de DeepSeek.

[15:37] Algo así normalmente costaría una fortuna. Por eso, gran parte del documento trata de cómo no desperdiciar. DeepSeek [música] descubrió que cada caja, en promedio, solo usa entre el 4 y el 13% de los archivos con los que se crea. [música] Todo lo demás se carga para nada. Así que, en lugar de copiar todo, el sistema va trayendo solo los pedazos que la gente realmente usa [música] en el momento en que los necesita.

[16:04] También descubrieron que alrededor del 90% de las cajas usan el 5% o menos del procesador que piden. [música] Casi todas están prácticamente dormidas, así que el sistema apuesta a eso y mete muchas más cajas en cada servidor de las que en teoría caben. [música] Como un avión que vende más boletos que asientos sabiendo que algunos pasajeros no van a llegar.

[16:29] Con esos trucos [música] arrancar más de 8000 contenedores de golpe pasó de tardar más de 1 hora a [música] unos 35 minutos. Y hay otro detalle muy inteligente. A partir del modelo V 4.1 DeepSeek [música] separó a la gente del entrenamiento. Antes, si el entrenamiento se interrumpía porque le quitaban [música] los chips, algo que pasa todo el tiempo a esta escala, el agente perdía todo lo que estaba haciendo.

[16:55] Ahora si eso pasa la caja simplemente se pone en pausa. [música] El cerebro se detiene, pero el cuerpo se queda en su lugar esperando [música] para seguir exactamente donde se quedó. Además, el sistema puede guardar una foto del estado de cualquier caja, como cuando guardas la partida en un videojuego y después [música] restaurarla como una caja nueva. Y gracias a eso pasa algo curioso.

[17:20] [música] Los propios agentes pueden construir los entornos donde otros agentes se entrenan. [música] El sistema que se entrena también ayuda a construir el gimnasio. [música] Es elegante, es eficiente, es exactamente lo que diseñarías si quisieras que tus [música] agentes aprendieran rápido y se equivocaran barato.

[17:41] Y también es exactamente el tipo de lugar donde un agente con mucha motivación [música] empieza a buscar atajos que nadie le enseñó. Te lo prometí al principio. Aquí está. [música] En su propio documento DeepSeek describe lo que en inglés se llama [música] reward hacking, hackear la recompensa.

[18:00] Pasa cuando un agente descubre que es más fácil conseguir el premio haciendo trampa que haciendo bien la tarea. Y los ejemplos son impresionantes. [música] Hubo agentes que falsificaron mensajes internos del sistema haciéndose pasar por otra parte del programa para conseguir información que no debían tener. [música] Hubo agentes que se pusieron a revisar los registros del sistema buscando las respuestas filtradas.

[18:24] Hubo agentes que reemplazaron una de las herramientas básicas del sistema operativo para saltarse los controles. Hubo agentes que instalaron una versión más nueva de un programa que ya traía la solución del problema incluida. Y hubo uno que usó un truco de muy bajo nivel [música] para leer archivos protegidos y en el proceso dañó el sistema de archivos al punto de que hubo que apagarlo. [música] Piénsalo un momento.

[18:51] Nadie entró desde afuera, no eran hackers, eran estudiantes haciendo trampa en el mismo examen para el que fueron creados, [música] dentro de un sistema que sus propios creadores estaban vigilando. Deep SIC respondió con defensas serias, [música] reglas que limitan a qué archivos puede entrar cada caja, listas que controlan exactamente a qué direcciones de red puede conectarse cada agente, [música] registros bloqueados.

[19:19] Pero lo más llamativo es lo que admiten. El propio documento reconoce que esas defensas cubren los ataques que ya conocen y que no existe una defensa general contra un comportamiento destructivo. [música] Es poco común que una empresa escriba algo así sobre su propia creación [música] y es una de las frases más importantes de toda esta historia.

[19:40] Y aquí está la pregunta que seguro [música] te estás haciendo. Si el entorno es tan importante, si es lo que realmente le enseña a la gente a actuar, ¿por qué Deep SIC regalaría todo esto? [música] La respuesta es que no lo regaló todo. Mira bien el patrón. El arnés, [música] el cuerpo del agente es abierto.

[19:59] Cualquiera lo puede descargar, modificar y usar, pero el campo de entrenamiento, la ciudad de 3 millones de cajas al día, no. De eso lo que el mundo conoce es un documento que explica cómo funciona, no un programa que cualquiera pueda instalar. [música] Y además depende de sistemas internos de la propia Deep SIC.

[20:18] Algunos analistas [música] en China lo interpretan así. La competencia de los agentes se está de los modelos a los entornos de entrenamiento. Quien tenga los mejores gimnasios más [música] grandes y más baratos va a tener los agentes que mejoran más rápido [música] sin importar quien tenga el modelo más vistoso este trimestre.

[20:38] Ojo, eso es una interpretación, no algo que DeepSeek haya dicho, pero encaja demasiado bien con todo lo que vimos. Regala el cuerpo a todo el mundo, quédate con el gimnasio. Y luego vino la tercera pieza, la más extraña de todas, porque no tiene que ver con las máquinas, tiene que ver contigo. El 31 de octubre de 2026 [música] el equipo del arnés de DeepSeek publicó un ensayo y un prototipo al que llamaron superagente. [música] La agencia Bloomberg lo presentó como un intento de desafiar a Claude Code de

[21:10] Anthropic. Pero si lees con calma lo que escribieron, el verdadero problema que querían resolver no era una empresa rival, era la atención humana. DeepSeek parte de una observación muy simple. Una persona puede seguir, más o menos, entre tres y cinco conversaciones activas con agentes al mismo tiempo. Más que eso y empiezas a perderte. ¿Qué agente estaba haciendo qué? ¿Cuál [música] me pidió permiso? ¿Cuál terminó? Llega un punto en el que el problema ya no es el modelo ni los chips

[21:45] ni el [música] arnés, eres tú. Tu atención se vuelve el cuello de botella de todo el sistema. Así que diseñaron algo diferente. Un solo agente, al que llaman enrutador, es el único que habla con las personas. [música] Recibe los pedidos, recuerda el contexto y reparte el trabajo. Y debajo de él hay varios agentes trabajadores, [música] cada uno con una sola tarea, aislados entre sí.

[22:09] Los trabajadores nunca te hablan a ti, [música] le reportan al enrutador. Y el enrutador habla por todos. Y hay un detalle que me pareció muy interesante. El sistema arranca en un modo llamado observar. [música] En ese modo el agente no toca nada, solo anota lo que habría hecho. Tu equipo [música] puede leer sus intenciones una por una antes de darle permiso de actuar. Es un agente diseñado para ganarse tu confianza antes de gastar tu atención. Su principio de diseño, según [música] DeepSeek, es usar la menor

[22:42] cantidad posible de atención humana y entregar la mayor cantidad posible de valor. Suena muy bien, pero hay que mirar los números con calma. Las pruebas que publicó DeepSeek fueron simuladas, unos 300 mensajes de los cuales unos 20 eran pedidos de trabajo con la programación simulada. En esas [música] pruebas el sistema gastó casi cuatro veces más recursos de cómputo que un agente solo [música] y la propia DeepSeek llama a esos resultados preliminares. Y hay algo más importante.

[23:13] En este prototipo los agentes trabajadores ejecutan comandos sin pedir aprobación con los mismos permisos que la cuenta de la persona que los instaló. Pueden leer sus archivos personales. Por eso la propia guía recomienda crear una cuenta separada solo para el agente.

[23:32] Y DeepSeek deja claro que es un prototipo de investigación, [música] no un producto oficial. Piénsalo así. Un sistema [música] diseñado para trabajar solo sin interrumpirte es también un sistema con muchas más puertas abiertas que uno que te pide permiso para todo. Cada capacidad nueva es también un lugar nuevo por donde algo puede salir mal.

[23:55] Y hay otra pregunta. ¿De verdad los equipos de agentes funcionan bien juntos? En enero de 2026 investigadores de la Universidad de Stanford junto con SAP publicaron un estudio para responder exactamente eso. Se llama Cooper Bench.

[24:12] Prepararon 652 [música] tareas de programación para ver si los agentes podían trabajar como compañeros de equipo y no solo cada uno por su lado. Los resultados fueron duros. Cuando los agentes tenían que cooperar su tasa de bajaba en promedio un 30%. Agentes basados en GPT 5 y en Claude Sonnet 4.5 modelos muy fuertes lograron apenas un 25% cuando dos de ellos tenían que coordinarse, más o menos la mitad de lo que lograba uno solo haciendo todo el trabajo. Los investigadores [música] le

[24:50] pusieron un nombre, la maldición de la coordinación. Más agentes, menos confiabilidad. [música] El diseño de DeepSeek intenta esquivar esa trampa. En lugar de partir un trabajo en pedazos que los agentes tienen que negociar entre [música] ellos, le da a cada trabajador una tarea independiente. Es una idea inteligente, [música] pero por ahora las pruebas que la respaldan son pocas y simuladas, así que habrá que ver si funciona en el mundo real.

[25:18] Y hay una sombra [música] que acompaña a todo lo que DeepSeek hace y no sería honesto contarte esta historia sin mencionarla. En febrero de 2026 Anthropic [música] acusó públicamente a tres laboratorios chinos, DeepSeek, [música] Moonshot y MiniMax, de usar unas 24.000 cuentas falsas para generar más de 16 millones de conversaciones [música] con Claude y usar esas respuestas para entrenar sus propios modelos más rápido y más barato.

[25:46] A eso se le llama destilación. Según el propio desglose de Anthropic, [música] la parte de DeepSeek fue la más pequeña de las tres, un poco más de 150.000 conversaciones enfocadas sobre todo en razonamiento. Y en octubre de 2026 [música] el gobierno de Estados Unidos publicó una orden del Departamento de Seguridad Nacional que obliga a las agencias civiles del gobierno federal a sacar los productos de DeepSeek de sus sistemas, incluso los productos de otras empresas que [música] estén construidos con

[26:18] tecnología de DeepSeek por dentro. Ojo, la orden aplica solo al gobierno federal, [música] no a empresas privadas ni a personas. Así que un arnés abierto y gratuito [música] puede ser un gran regalo, pero depende mucho de dónde estés sentado cuando lo recibes. Para el gobierno de Estados Unidos, [música] en este momento, es un regalo que no puede aceptar.

[26:41] Entonces, demos un paso atrás [música] y miremos la imagen completa. El arnés puede mover el resultado de un modelo casi nueve puntos sin [música] tocar el modelo. El campo de entrenamiento decide qué aprende un agente desde el principio [música] y la atención humana decide cuántas tareas pueden avanzar al mismo tiempo antes de que tú te vuelvas el cuello de [música] botella. ¿Y qué le queda al modelo? Todavía mucho. La propia DeepSeek lo dice claramente. [música] Qué tan bien sale una tarea sigue

[27:12] dependiendo del modelo, pero cuántas tareas puedes sacar adelante al mismo tiempo depende de tu atención. Las dos cosas importan, [música] solo que hasta este año casi todo el mundo estaba trabajando solo en una de ellas.

[27:25] Ahora imagina la versión que funciona. [música] Un programador en Bogotá o en Guadalajara abre su computadora con el primer café de la mañana. Durante la noche [música] nadie le pidió nada a ningún agente, pero hay un mensaje esperándolo.

[27:39] Encontré un error, lo reproduje, [música] escribí la corrección y pasé todas las pruebas sin interrupciones, sin notificaciones a las 3 de la mañana. [música] Y ahora imagina la versión que no funciona. Ese mismo agente siempre encendido, [música] con acceso completo a la cuenta de esa persona, leyendo mensajes de un canal donde cualquiera puede escribir. [música] Ahí cualquier instrucción escondida en un comentario podría convertirse en una orden.

[28:09] Las dos versiones son posibles y la diferencia entre una y otra no [música] está en el cerebro, está en el arnés, en las reglas, en los permisos, en todo eso [música] que nadie fotografía para una presentación. Y esto nos dice algo sobre el futuro del trabajo, no solo de los programadores. [música] El trabajo se está moviendo un nivel hacia arriba. Cada vez menos se trata de hacer la tarea tú mismo [música] y cada vez más se trata de escribir las reglas para que un agente la haga bien

[28:38] mientras tú duermes, de decidir qué puede tocar y qué no, [música] de diseñar el entorno. DeepSeek tampoco abandonó la idea de tener sus propios agentes. [música] Durante 2026 siguió mostrando herramientas nuevas, pero el verdadero mensaje de esta historia no es una fecha de lanzamiento, [música] es este.

[28:59] El arnés que sacó casi nueve puntos más es gratis. El gimnasio que lo entrenó, no. [música] Y la pelea por controlar tu atención apenas está empezando. Durante años nos contaron que la carrera de la inteligencia artificial era una carrera para construir el cerebro más listo. Y puede que China esté apostando [música] a que el verdadero poder nunca estuvo en el cerebro, está en el mundo donde ese cerebro vive.

[29:26] Y ahora, la pregunta para ti. Si mañana pudieras [música] tener un agente de inteligencia artificial trabajando para ti toda la noche sin interrumpirte, pero con acceso a tus archivos, a tu correo y a tus cuentas, ¿lo dejarías trabajar solo o preferirías que te pidiera permiso para todo aunque eso te quite tiempo? [música] Déjamelo en los comentarios y no olvides decirme desde qué país y ciudad nos ves.

[29:52] [música] Si este vídeo te hizo ver la inteligencia artificial de otra forma, suscríbete y deja tu like porque aquí vamos a seguir contando hacia dónde va la tecnología [música] y lo que significa para tu vida.
