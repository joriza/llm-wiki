# Microsoft acaba de hacer exactamente lo que Linus Torvalds advirtió!

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=mbCgproHApc)
- **Canal**: El Bit Informado
- **Publicado**: 2026-12-10
- **Recopilado**: 2026-12-31
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 25:12

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Si encontraste un bug usando herramientas de IA, lo más probable es que otra persona también lo haya encontrado. Eso lo escribió un domingo de mayo de 2026 el hombre que creó el sistema operativo que hoy mueve casi todo internet. Tus búsquedas en Google, los servidores de Netflix, los cajeros de tu banco, el router de tu casa y probablemente el móvil que tienes en la mano. Todo eso funciona sobre algo que Linus Torvalds empezó a escribir en 1991 en el cuarto de un estudiante en

[00:25] Helsinki. Y en 2026 ese hombre vio como su proyecto, el de toda sua vida, se estaba ahogando. No era un ataque ni un hackeo, era una inundación. Miles de mensajes escritos por máquinas que parecían perfectamente válidos, pero que muchas veces eran puro ruido. Torvalds se plantó, puso reglas, pidió responsabilidad, exigió que detrás de cada máquina hubiera un ser humano dando la cara. Mientras tanto, a unos 8000 km, en Redmond, la empresa de software más poderosa del planeta llevaba 2 años

[00:53] haciendo justo lo contrario: metiendo inteligencia artificial en cada rincón de un sistema operativo que usan más de 1000 millones de personas, sin preguntar, sin pedir permiso y sin dejar que nadie dijera que no. El resultado fue una rebelión de usuarios, un apodo humillante que se volvió viral, un proyecto interno de emergencia para deshacer el desastre y una cifra de adopción tan baja que ni la propia Microsoft quería decirla en voz alta. Lo que vas a ver hoy son dos historias que

[01:17] en realidad son la misma. Un hombre que vio venir el problema y lo frenó a tiempo y una empresa que se lo construyó dentro y se lo vendió a todo el mundo. Y el final es mucho más incómodo de lo que imaginas, porque al final de esta historia, los dos acabaron en el mismo sitio, solo que uno llegó por el camino corto y el otro por el más caro posible.

[01:35] Para entender por qué lo que dijo Torvalds en 2026 tiene tanto peso, primero tienes que entender quién es este tipo. Linus Torvalds no es un ejecutivo ni un influencer tecnológico y no le importa caer bien. Es un programador finlandés que en 1991 publicó un pequeño mensaje en un foro diciendo que estaba haciendo un sistema operativo gratuito, solo como hobby, nada grande ni profesional.

[01:57] Ese hobby se convirtió en Linux. Hoy el núcleo de Linux, lo que los programadores llaman el kernel, tiene más de 40 millones de líneas de código y miles de colaboradores repartidos por todo el mundo. Y por encima de todos ellos, desde hace más de 30 años, hay una sola persona con la última palabra, él. Torvalds es famoso por algo más que su código, es famoso por su boca.

[02:18] Durante décadas ha respondido a otros programadores con mensajes tan brutales que se volvieron leyenda en internet. Llegó a hacerle una peineta envidia delante de una sala llena de estudiantes. En 2018 tuvo que apartarse unas semanas del proyecto y pedir perdón públicamente por su forma de tratar a la gente. Pero incluso sus críticos reconocen una cosa, cuando Torvalds dice que algo no funciona, casi siempre tiene razón. Y aquí entra Microsoft. La relación entre Linux y Microsoft nunca

[02:44] fue precisamente de amistad. En 2001, Steve Ballmer, el entonces director ejecutivo de Microsoft, llegó a llamar a Linux un cáncer, literalmente. Para Microsoft, el software libre era una amenaza existencial a su modelo de negocio, que consistía en vender licencias de Windows a todo el planeta.

[03:00] Años después, con Satya Nadella al mando, la empresa cambió de discurso y empezó a decir que amaba Linux. Pero la desconfianza en el mundo del código abierto nunca terminó de desaparecer. Y en cuanto a la inteligencia artificial, Torvalds no era precisamente un fan. En 2024 dijo que la IA era un 90% marketing y un 10% realidad. Un escéptico total.

[03:19] Así que cuando ese mismo hombre empezó a hablar en serio de lo que la IA le estaba haciendo a su proyecto, el mundo tecnológico se puso a escuchar. Lo que nadie esperaba era la dirección que iban a tomar sus palabras. El 17 de mayo de 2026 Torvalds publicó lo que publica casi todos los domingos, el anuncio de una nueva versión de prueba del kernel.

[03:37] Esta vez era Linux 7.1-RC41. Normalmente son mensajes técnicos y aburridos para cualquiera que no sea programador, una lista de cambios, unos cuantos comentarios y poco más. Pero al final de ese mensaje había una frase que se iba a repetir en medios de todo el mundo. Torvalds escribió que la avalancha continúa de informes generados con IA había vuelto la lista de seguridad de Linux casi totalmente inmanejable. Esa lista es privada y es uno de los lugares más sensibles de todo

[04:03] el proyecto. Es donde se reportan las vulnerabilidades graves antes de hacerse públicas, para que los desarrolladores puedan arreglarlas antes de que alguien las explote. Es la sala de urgencias del kernel y esa sala de urgencias estaba colapsada. El motivo? Cientos de personas habían empezado a apuntar herramientas de inteligencia artificial contra el código de Linux. Las máquinas escaneaban millones de líneas, encontraban posibles fallos y esas personas los mandaban directamente a la

[04:28] lista de seguridad sin revisarlos, sin entenderlos y sin comprobar si alguien ya los había reportado. El resultado era un caos absoluto. Duplicados por todas partes, porque si 10 personas usan la misma IA sobre el mismo código, encuentran el mismo fallo 10 veces y lo reportan 10 veces. Informes sobre controladores antiquísimos que prácticamente nadie usa ya. Fallos que se habían corregido semanas o meses antes. Los mantenedores del kernel, muchos de ellos voluntarios, se pasaban

[04:54] el día reenviando duplicados y respondiendo, esto ya está arreglado, en lugar de hacer lo que deberían hacer, escribir código. Torvalds lo llamó trabajo inútil y sin sentido y fue todavía más lejos. Dijo que muchas de las correcciones que llegaban generadas por IA eran trabajo de mentira.

[05:10] Una expresión demoledora porque describe exactamente el problema. Algo que parece progreso pero no lo es, que ocupa tiempo, que llena el código de cosas innecesarias y que no mejora nada de verdad. En otra entrevista explicó lo peor de todo. Algunos de esos informes parecen totalmente válidos, están bien escritos, tienen el formato correcto y suenan técnicos y convincentes, pero cuando un humano se sienta a revisarlos con calma, descubre, después de horas de trabajo, que todo era una alucinación de

[05:37] la máquina, un fallo que nunca existió. Y cada una de esas horas perdidas es una hora que alguien no dedicó a arreglar un problema real. También contó que a veces llegaban parches de la IA que en los casos sencillos estaban perfectamente bien, pero que muchas veces solo tapaban el síntoma. Arreglaban el problema inmediato mientras el fallo de fondo seguía ahí, esperando en el pasillo para golpearte en otro sitio. Así que Torvalds hizo lo que hace siempre, puso reglas. El proyecto publicó

[06:02] documentación nueva que definía qué cuenta de verdad como un fallo de seguridad y cómo hay que tratar los informes encontrados con IA. La idea era simple, si una máquina encontró el fallo, eso no es un secreto, porque cualquier otra persona con la misma máquina lo va a encontrar también, así que no tiene sentido esconderlo en una lista privada. Y su mensaje final fue directo a los que se limitaban a copiar y pegar lo que les decía la IA. Si de verdad quieres aportar algo, lee la

[06:26] documentación, manda también un parche y añade valor real por encima de lo que hizo la máquina. No seas el que tira un informe por encima de la valla sin entender lo que está mandando. En pocas palabras, la IA podía entrar en Linux, pero solo con un humano responsable detrás, alguien con quien hablar, alguien que diera la cara. Y ahora viene lo interesante, porque esa lista de advertencias, ese retrato exacto de lo que sale mal cuando la IA llega sin control y sin responsabilidad, ya

[06:50] existía en otro sitio y no en un proyecto de voluntarios. Existía instalado en cientos de millones de ordenadores. Viaja un momento a 2024. Microsoft acaba de invertir miles de millones de dólares en inteligencia artificial y tiene una obsesión, que la IA esté en todas partes. Su asistente se llama Copilot y la estrategia es clarísima. Si los usuarios no van a buscar a Copilot, Copilot irá a buscar a los usuarios. Primero apareció como un botón en la barra de tareas de Windows

[07:17] 11. Después, en enero de 2024, Microsoft anunció algo que no había hecho en casi 30 años, una tecla nueva en el teclado, la tecla Copilot. En muchos portátiles nuevos ocupó el lugar de la tecla control derecha, una tecla que millones de personas llevaban décadas usando sin pensar. De repente tus dedos iban a donde siempre y en lugar de hacerlo de siempre te abrían un asistente de IA que no habías pedido. Y eso fue solo el principio. Copilot apareció en el bloc de notas. Sí, el programa más simple de

[07:45] Windows, el que existe precisamente para escribir texto sin distracciones. Apareció en Paint, en la herramienta de recortes, en la aplicación de fotos y en el menú contextual del explorador de archivos, ese que aparece cuando haces clic derecho. La aplicación de Copilot venía además configurada para arrancar sola cada vez que encendías el ordenador. Nadie había pedido IA en el bloc de notas, nadie se había quejado de que a Paint le faltara un chatbot. Estas funciones no aparecían porque los

[08:10] usuarios las quisieran, aparecían porque la estrategia de Microsoft necesitaba que estuvieran ahí, necesitaba números, necesitaba demostrar a los inversores que su apuesta multimillonaria por la IA tenía sentido. Y mientras tanto, Windows 11 iba acumulando quejas.

[08:24] Actualizaciones que rompían cosas, un explorador de archivos lento, un menú inicio que tardaba en responder y anuncios metidos dentro del propio sistema operativo. Los usuarios sentían que pagaban por un producto que cada vez trabajaba menos para ellos y más para la empresa.

[08:39] Entonces, el 29 de diciembre de 2025, Satya Nadella publicó una entrada en su blog personal mirando hacia 2026. En ella decía que había que superar el debate entre eslop y sofisticación. Para que lo entiendas, eslop es la palabra que se usa en inglés para describir el contenido basura generado por IA. Esas imágenes raras, esos textos vacíos, esas funciones que nadie pidió. Y el director ejecutivo de Microsoft estaba pidiendo, básicamente, que la gente dejara de quejarse de eso. Internet respondió como

[09:07] responde siempre. En cuestión de días, Microslop se convirtió en uno de los memes más populares del arranque de 2026. Un usuario escribió que pensaba llamar a Microsoft Microslop durante el resto del año y el mensaje se compartió por todas partes. Alguien creó incluso una extensión para Chrome que cambiaba automáticamente la palabra Microsoft por Microslop en cualquier página web, incluidas las páginas oficiales de precios de la propia empresa. Fíjate en lo que significa ese apodo. Es

[09:34] exactamente lo mismo que Torvalds estaba describiendo en el kernel. Sistemas inflados con añadidos de IA que consumen recursos sin aportar un valor proporcional a lo que ocupan. Trabajo de mentira. La diferencia es enorme.

[09:46] Torvalds estaba luchando para que eso no entrara en Linux. Microsoft ya lo había metido y se lo había instalado a más de 1000 millones de personas. Pero Copilot en el bloc de notas era una molestia. Lo que Microsoft había presentado unos meses antes era otra cosa muy distinta.

[10:00] Mayo de 2024, Microsoft presenta una nueva categoría de ordenadores, los Copilot Plus PC. Máquinas con chips especiales para ejecutar inteligencia artificial directamente en el equipo. y con ellos llega la función estrella, Recall. La idea sobre el papel sonaba útil. Recall hacía capturas de pantalla de tu ordenador cada pocos segundos.

[10:19] Todo lo que aparecía en tu pantalla quedaba guardado, los documentos que abrías, las webs que visitabas, los mensajes que escribías, las fotos que mirabas. Después un modelo de IA analizaba esas capturas y construía una base de datos en la que podías buscar cualquier cosa que hubieras visto.

[10:35] ¿Recuerdas aquella receta que viste hace tres semanas pero no sabes dónde? Recall te la encontraba. Microsoft lo vendió como una memoria fotográfica para tu PC. Los expertos en seguridad lo vieron de otra manera, como una máquina de vigilancia instalada de serie en tu propio ordenador. Y no tardaron en demostrarlo. El investigador Kevin Beaumont descubrió que la base de datos de Recall se guardaba sin cifrar, en un formato que cualquier programa con acceso a tu cuenta podía leer. Otro

[10:59] investigador, Alexander Hagenah, publicó una herramienta llamada Total Recall que extraía toda esa información en segundos. Piénsalo un momento. Contraseñas que aparecieron en pantalla, conversaciones privadas, datos bancarios, historiales médicos. Todo en un solo archivo perfectamente ordenado y listo para que cualquier malware se lo llevara. Y lo más grave, Recall iba a venir activado por defecto. El usuario no lo había pedido, simplemente compraba un ordenador nuevo y la función ya

[11:26] estaba ahí grabando. La reacción fue tan fuerte que Microsoft tuvo que dar marcha atrás. En junio de 2024, días antes del lanzamiento de los primeros Copilot PC, la empresa retrasó Recall. Después anunció que sería opcional, que la base de datos estaría cifrada y que haría falta Windows Hello para acceder a ella.

[11:44] Re hizo la arquitectura de seguridad desde cero, lo volvió a probar, lo volvió a restringir y no empezó a llegar a los usuarios de forma más amplia hasta 2025, casi un año después de su presentación. Ahora compara esto con lo que pasaba en Linux. Cuando llegaba a Torvalds algo que no le convencía, tenía el poder de rechazarlo. Existía un proceso, existían reglas, existía alguien con autoridad para decir, esto no entra. Pero la persona que compraba un Copilot PC no tenía nada parecido. No

[12:11] había un comité que la representara ni un para votar en contra antes del lanzamiento. Su única herramienta era quejarse y quejarse lo bastante alto y durante el tiempo suficiente como para que una corporación gigante decidiera escuchar. Eso no es gobernanza, eso es una empresa que decide prestar atención cuando el daño ya es visible. Una inteligencia artificial propietaria, una caja negra cuyo funcionamiento nadie fuera de Microsoft puede revisar, metida en tu ordenador sin un consentimiento

[12:36] real y quitándote control sobre tu propio equipo. Es exactamente el tipo de IA contra la que alertaban los desarrolladores del kernel. Pero aquí viene el giro que muchos no se esperaban, porque Torvalds no se quedó en el escepticismo. Lo que hizo después dejó descolocados incluso a sus propios seguidores. Recuerda lo que pensaba en 2024. La IA era un 90% marketing. Pues en enero de 2026 Torvalds compartió un pequeño proyecto, un visualizador de audio en Python para un pedal de efectos

[13:04] de guitarra y admitió que buena parte del código lo había escrito con ayuda de IA. Nada que ver con el kernel, solo un hobby, pero era una señal. Algo estaba cambiando. En abril de 2026 el kernel publicó su primera guía oficial sobre el uso de asistentes de programación con IA. Y en mayo llegó la crisis de la lista de seguridad que ya conoces. Mucha gente pensó que ahí se acababa todo, que Torvalds iba a cerrar la puerta a la IA para siempre. Se equivocaban. El 15 de julio de 2026, en medio de un debate en

[13:32] las listas de correo del kernel, alguien comentó que ciertas recomendaciones que circulaban parecían estar en contra de los modelos de lenguaje en general. Torvalds respondió con uno de sus mensajes más contundentes en años. Dijo que entendía que a algunas personas les desagrada mucho la IA, pero que en esto estaba dispuesto a plantarse como máximo responsable del proyecto. Y luego soltó la frase que dio la vuelta al mundo.

[13:53] Linux no es uno de esos proyectos anti IA y si alguien tiene un problema con eso, puede hacer lo que se hace en el código abierto y hacer un fork o simplemente irse. Un fork, para que lo entiendas, es copiar el proyecto y crear tu propia versión. Básicamente les estaba diciendo, si no te gusta, monta el tuyo. Y añadió algo más, que la IA es una herramienta igual que las demás herramientas que usan y que claramente es útil. Que el kernel siempre ha sido y seguirá siendo un proyecto sobre

[14:19] tecnología, no un proyecto de guerreros sociales y que las decisiones se toman por mérito técnico, no por miedo a las herramientas nuevas. Mucha gente vio una contradicción. ¿Cómo podía el mismo hombre quejarse en mayo de la avalancha de IA y defenderla en julio? Pero si miras con atención, no hay contradicción, hay un patrón. Torvalds nunca estuvo en contra de la IA, estaba en contra de la IA sin responsabilidad.

[14:40] Sus condiciones eran claras desde el principio. Primero, que haya un ser humano que entienda lo que está enviando y responda por ello. Segundo, que la herramienta sirva al trabajo del desarrollador y no lo sustituya. Y tercero, que todo lo que genere la IA pase por el mismo proceso de revisión que el trabajo humano, sin privilegios especiales y sin saltarse las reglas.

[14:59] Primero la herramienta, luego el criterio humano y después [música] la revisión pública. Ahora pon esas tres condiciones al lado de lo que hizo Microsoft con Copilot en Windows 11. La IA llegó antes de que el usuario aceptara nada. Se saltó cualquier control del usuario porque venía integrada en el propio sistema operativo.

[15:16] Servía a la estrategia comercial de Microsoft, no al flujo de trabajo de quien usaba el ordenador. Y la revisión, que en este caso eran las opiniones de los usuarios, llegó después del lanzamiento, no antes. Microsoft invirtió cada una de las condiciones de Torvalds, una por una. Torvalds encontró un modelo sano para la IA a mitad de 2026. Microsoft ya llevaba 2 años demostrando cómo es el modelo enfermo. Y justo en esos mismos días de julio, la propia Microsoft estaba a punto de vivir

[15:42] en primera persona la misma avalancha que había colapsado a Linux. Junio de 2026. Microsoft publica su actualización mensual de seguridad, lo que en el mundo tecnológico se conoce como Patch Tuesday, el martes de parches. Ese mes corrige 206 vulnerabilidades y bate su récord histórico. Ya era una cifra enorme, pero lo que llegó un mes después no tenía precedentes. El 14 de julio de 2026 Microsoft lanzó la mayor actualización de seguridad de toda su historia. Según el conteo que se hizo

[16:11] público, al menos 570 vulnerabilidades corregidas de golpe, casi el triple del récord que acababa de establecer en junio. Algunos contando también fallos de componentes de terceros, hablaron de más de 600. Entre ellas había 59 críticas y tres fallos de día cero, dos de los cuales ya estaban siendo explotados por atacantes antes de que existiera el parche.

[16:32] Inexperto del sector la llamó la madre de todas las actualizaciones. Días antes, el responsable de Windows, Pavan Davuluri, ya había avisado en un blog de que los usuarios iban a notar muchas más actualizaciones de seguridad y el motivo era la inteligencia artificial.

[16:46] Microsoft estaba usando nuevas herramientas de IA para buscar fallos en su propio código y varios medios relacionaron el salto con Mythos, el modelo especializado en ciberseguridad de Anthropic. Las máquinas estaban encontrando agujeros que llevaban años escondidos. En los primeros siete meses de 2026, Microsoft había corregido más de 1300 vulnerabilidades, casi el doble que en el mismo período del año anterior. Y aquí hay que tener cuidado con cómo se interpreta esto, porque hay

[17:12] dos lecturas. La lectura optimista es que la IA funciona, encontró fallos reales, fallos graves, y Microsoft los corrigió antes de que más atacantes los aprovecharan. Eso es bueno, sin discusión. Pero la otra lectura es mucho más incómoda. Encontrar casi 600 vulnerabilidades en un solo mes no es una señal de que tu software esté sano, es la prueba de que llevabas años acumulando una deuda de seguridad gigantesca que tus métodos anteriores no veían. Estos agujeros no aparecieron en

[17:38] julio, llevaban ahí todo el tiempo, dentro de los ordenadores de cientos de millones de personas. Y fíjate en el paralelismo, es exactamente la misma dinámica que había colapsado la lista de seguridad de Linux dos meses antes.

[17:50] Apuntas herramientas de IA contra una base de código enorme y lo que sale es una avalancha. Fallos reales mezclados con duplicados, con ruido y con informes sobre código viejo que no supone ningún riesgo. La diferencia está en quién tiene que procesar esa avalancha.

[18:04] Microsoft tiene miles de ingenieros a sueldo, presupuesto prácticamente ilimitado y toda una infraestructura para clasificar, priorizar y corregir. El kernel de Linux depende en buena parte de mantenedores voluntarios, gente que dedica su tiempo libre a revisar código. A Microsoft la avalancha le costó dinero, a Linux casi le cuesta el proyecto. Por eso la advertencia de Torvalds no iba solo para Linux, iba para cualquier proyecto o empresa que despliegue herramientas de IA más rápido

[18:29] de lo que construye los procesos para gestionar lo que esas herramientas producen. La IA encuentra cosas que los humanos no vieron, sí, pero el volumen que genera necesita una estructura que la mayoría no tiene preparada antes de pulsar el botón. Microsoft tenía esa estructura para la seguridad. Lo que no tenía y lo que le iba a obligar a tragarse su orgullo era la misma disciplina dentro de su propio producto estrella. A principios de 2026, dentro de Microsoft empezó algo que la empresa

[18:55] no anunció a bombo y platillo, un proyecto interno con nombre en clave, Windows K2. El objetivo era atacar de frente las quejas más repetidas de los usuarios de Windows 11. Y para hacerlo, según las informaciones que se filtraron, Microsoft aplazó o directamente canceló otras funciones que tenía previstas. Tenía que apagar el incendio primero. En marzo de 2026, Pavanda Buluri publicó una entrada en el blog oficial de Windows Insider reconociendo que el equipo había pasado meses escuchando las críticas. Y la

[19:22] lista de cambios que venía detrás era prácticamente una confesión. Windows tenía que volver a ser rápido y fiable. El menú inicio empezaba a migrar a una tecnología más ligera para reducir la latencia. Volvía la opción de mover la barra de tareas, algo que los usuarios llevaban años pidiendo desde que Windows 11 la eliminó. Microsoft prometía trabajar con los fabricantes para mejorar la calidad de los controladores.

[19:44] Y prometía algo más que pocos esperaban, menos anuncios y menos Copilot. La herramienta de recortes perdió Copilot por completo. El bloc de notas dejó de mostrar el botón de Copilot y en su lugar apareció un icono de lápiz con el nombre genérico de herramientas de escritura.

[19:59] Los administradores de empresas obtuvieron por fin la posibilidad de desinstalar la aplicación de Copilot en ciertos equipos. Y entre noviembre y diciembre de 2026, Microsoft empezó a retirar ocho acciones de Copilot del menú de clic derecho del explorador de archivos, entre ellas resumir, comparar archivos y extraer texto. No todo el mundo se lo creyó. En foros y redes muchos usuarios señalaron que en algunos casos la IA seguía ahí, solo que con otro nombre, Que aquello parecía menos

[20:25] una retirada y más un cambio de etiqueta para calmar las críticas. Y es una sospecha razonable. En el bloc de notas, por ejemplo, las funciones de IA seguían disponibles, solo que ya no se llamaban Copilot. Pero incluso con esas dudas, el mensaje de fondo era imposible de ignorar.

[20:40] Windows K2 era exactamente lo que Torvalds habría llamado una limpieza de trabajo de mentira. Un ciclo de mantenimiento provocado por el exceso. Quitar cosas que nunca deberían haberse añadido. Lo mismo que Torvalds hacía a mano en el kernel cuando avisaba de que iba a ser mucho más duro con los cambios innecesarios. Y luego están los números, que son los que de verdad duelen en Redmond. En enero de 2026, Microsoft reveló por primera vez cuántas licencias de pago de Microsoft 365 Copilot tenía.

[21:07] 15 millones. Sonaba impresionante hasta que los analistas hicieron la cuenta. Microsoft 365 tiene unos 450 millones de usuarios comerciales y muchos de ellos ya tienen acceso gratuito a Copilot Chat. Solo el 3,3% de esos usuarios pagaba por la versión completa. Dicho de otra forma, más de 96 de cada 100 no habían querido pagar por el producto que Microsoft había puesto literalmente en todas partes, hasta en el teclado. Y eso mientras la empresa gastaba decenas de miles de millones de dólares por

[21:36] trimestre en infraestructura de inteligencia artificial. Meses después, la cifra subió a más de 20 millones de licencias, pero las encuestas a empresas sugerían que solo una parte de esas licencias se usaba de verdad cada semana. Microsoft había fabricado la distribución más grande imaginable para un producto de IA. Cientos de millones de pantallas, una tecla propia, presencia en cada aplicación. Y aun así, la gente no lo quería. Porque la distribución no es lo mismo que el valor. Puedes poner algo delante de los

[22:03] ojos de mil millones de personas, pero no puedes obligarlas a que les importe. Y así llegamos a hoy, diciembre de 2026. El primero de noviembre, Torvalds publicó la primera versión de prueba de Linux 7.4. La ventana de cambios había recibido casi 20.000 contribuciones, la más grande en los 35 años de historia del kernel, frente a las unas 15.000 habituales. Y buena parte de ese aumento venía de trabajo impulsado por IA, pero esta vez Torvalds no se quejó. Al contrario, dijo que estaba mucho más

[22:31] contento de ver toda esa avalancha llegando durante la fase de desarrollo, donde se puede revisar con calma, que apareciendo como parches de última hora durante la fase de estabilización. Lo llamó un modelo mucho más sano. Una semana después, con la segunda versión de prueba, señaló algo todavía más esperanzador. En uno de los subsistemas del kernel, las correcciones ya estaban llegando más rápido que los nuevos informes generados por IA. La avalancha que en mayo había vuelto inmanejable la

[22:55] lista de seguridad estaba empezando a controlarse. El 6 de diciembre salió la sexta versión de prueba, todavía con muchísimas correcciones nacidas de la IA, y la versión estable de Linux 7.4 se espera antes de que acabe el año.

[23:07] Mientras tanto, Microsoft sigue en plena operación K2 Pucho, quitando Copilot de los sitios donde nadie lo quería, reconstruyendo el menú inicio, recortando anuncios y tratando de recuperar la confianza de unos usuarios que le pusieron un apodo que va a tardar mucho en olvidarse. Si juntas las dos historias, lo que aparece es casi una ley del software. Cuando la IA se despliega más rápido de lo que se consigue el consentimiento de los usuarios, sin estructuras que obliguen a

[23:31] que la plataforma sirva a las personas y no a la empresa, y sin una forma real de decir no cuando la herramienta produce ruido en lugar de valor, el resultado siempre es el mismo. Primero llega el exceso, después la rebelión y al final la limpieza. Torvalds vio ese ciclo en mayo y lo cortó en semanas, porque tenía un proceso, unas reglas y la autoridad para decir que no. Microsoft lo recorrió entero de principio a fin durante 2 años y delante de mil millones de personas.

[23:57] Los dos han acabado en el mismo sitio. Los dos dicen hoy, cada uno a su manera, que la IA es útil cuando sirve al trabajo y responde ante las personas que lo hacen. Mismo destino, viajes completamente distintos. Pero aquí está la pregunta que de verdad deberías hacerte. Torvalds pudo frenar lo que no le gustaba porque Linux tiene un responsable que puede rechazar cosas.

[24:16] ¿Quién hace eso por ti en tu ordenador? ¿Quién decide qué se instala, qué se graba y qué se activa sin que tú lo sepas? La próxima función de IA que aparezca en tu pantalla, ¿la habrás pedido tú o la habrá pedido el informe trimestral alguien. Porque lo que nos enseña 2026 es que la inteligencia artificial no es el problema, el problema es quién tiene el poder de decir que no. Y en esta historia, durante demasiado tiempo, ese no fuiste tú. Si este vídeo te ha hecho ver que las advertencias de Torvalds y el

[24:43] tropiezo de Microsoft son la misma historia contada desde dos lados distintos, compártelo con alguien que todavía tenga Copilot abriéndose solo cada vez que enciende el ordenador. Suscríbete y activa la campanita, porque esta guerra entre la IA que sirve a los usuarios y la que sirve a las empresas no ha hecho más que empezar. Y aquí vamos a seguirla de cerca. Y cuéntame en los comentarios, ¿has notado tu Windows más lento, más lleno o más pesado estos dos últimos años? ¿O ya te pasaste a

[25:08] Linux? Te leo abajo. Nos vemos en el próximo vídeo.
