# El editor de 1991 que sigue humillando a VS Code | Cómo Vim hace mi vida más fácil

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=Poisgx74hoc)
- **Canal**: Linux Maxxing
- **Publicado**: 2026-12-01
- **Recopilado**: 2026-12-13
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 09:15

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Vale, tengo que cambiar una línea de un punto en una, la contraseña de la base de datos, nada más. Abro Visual Studio Code, 4 segundos de pantallita de carga y para enseñarme un archivo de 12 líneas se me come casi 1 GB de memoria. 12 líneas, ¿eh?

[00:18] Ahora lo mismo con Vim. Vim punto env, enter. Y ya está, ahí lo tienes, 30 milisegundos y 17 MB. Cambio la línea, guardo, salgo. VS Code todavía me está preguntando si confío en los autores de la carpeta. Que se vayan a la los autores.

[00:35] Vim salió en 1991. Tiene más años que muchos de los que estáis viendo esto y en pleno 2026 le sigue pasando por encima al editor más usado del mundo. Para entender este desastre hay que saber qué es VS Code por dentro y por dentro VS Code es un Chrome, literalmente.

[00:55] En 2013 GitHub estaba haciendo su propio editor, Atom. Y para no currarse una interfaz para Windows, otra para Mac y otra para Linux hicieron la gran jugada. Cogen Chromium, el motor de Google Chrome, le pegan Node JS y lo venden como aplicación de escritorio. A eso lo llamaron Electron.

[01:15] Para el que hace la aplicación es una maravilla. Escribe una web con HTML, CSS y JavaScript y le sale un programa para los tres sistemas. Para ti, que la usas, no tanto, porque cada aplicación de Electron se trae su propio Chrome entero. Y ojo, que Chromium es de las piezas de código más complejas del planeta, más de 30 millones de líneas. Y no usa el navegador que ya tienes, no, se trae el suyo de casa.

[01:42] Microsoft sacó VS Code en 2015 montado justo encima de eso. Y no está solo, ¿eh? Slack, Discord, Obsidian, Signal, Notion. Si tienes las cinco abiertas tienes cinco Chromes funcionando a la vez, cada uno con su motor de JavaScript y su ración de tu RAM. Y luego te que el portátil suene como un avión.

[02:02] Mirad lo que pasa cuando abro VS Code y miro sus procesos. El principal, el de la ventana, el de la GPU, el de las extensiones, el que vigila los archivos, un servidor de lenguaje. 13 procesos para abrir un archivo de texto.

[02:18] Y lo más triste es que VS Code es de las aplicaciones de Electron mejor hechas que existen. Microsoft le ha metido años de optimización, pero es lo que hay. A un navegador no le puedes quitar lo de ser un navegador. Y por esto pasa una cosa absurda. Los [carraspeo] ordenadores son cada año más rápidos y los programas van cada año más lentos, porque en vez de poner a hacer programas de escritorio a gente que sabe hacer programas de escritorio, ponen a programadores web. Gente que no sabe lo

[02:47] que es un sistema operativo ni lo que es la memoria. Y claro, así salen. Vim no lo hicieron programadores de React, lo hicieron magos de los ordenadores en máquinas con menos memoria que la foto de perfil de tu WhatsApp.

[03:00] Ahora pensad en lo que hacéis de verdad muchas veces al día. Cambiar una variable de entorno, mirar un log, tocar una configuración, el crontab. Cambios de 10 segundos. Y para eso VS Code os arranca un navegador entero, carga vuestras 40 extensiones de se pone a indexar la carpeta, el servidor de lenguaje empieza a analizar el proyecto, incluso lo querías poner una contraseña, escoger el coche para ir a la nevera.

[03:27] Con Vim el editor ya está en la terminal en la que estás. No cambias de ventana, no esperas, no tocas el ratón. Abres, [música] cambias, sales, sigues. Parece una tontería, pero lo haces 20 veces al día. Y esos segundos sumados son la diferencia entre trabajar a gusto y querer tirar el portátil por la ventana.

[03:47] Y luego está lo mejor. Vim, o como mínimo su abuelo, Vi, ya está instalado en casi cualquier Linux que toques. Vi forma parte del estándar POSIX. Debian y Ubuntu traen Vim de serie. Fedora y Red Hat también. Alpine, la distro de humanidad en Docker, trae el vi de BusyBox. Arch no lo trae en la instalación base, pero se instala en dos segundos.

[04:10] Esto se nota cuando entráis a un servidor por SSH. Ahí no hay VS Code. Bueno, miento, sí que puede haberlo. La extensión Remote SSH te instala un servidor de VS Code en la máquina remota. Cientos de megas y un Node.js corriendo en tu servidor de producción para editar un archivo. Una maravilla que no se le ocurre ni al becario de los cafés.

[04:33] Con vi entras, editas, sales, en cualquier máquina, con lo que ya hay. Y el día que te toque arreglar un sistema roto en modo de recuperación, en un contenedor pelado, el editor que vas a tener a mano es vi, así que más te vale saber salir de él.

[04:48] Un poquito de historia que explica muchas manías de Vim. En 1976 Bill Joy, el que luego fundaría Sun Microsystems, escribe vi en Berkeley y lo escribe en un terminal ADM 3A. Para moverte usas la H, la J, la K y la L y no es por capricho. Son las teclas que tienes debajo de la mano derecha en la fila del medio. No vas a buscar las flechas ni el ratón. Te mueves sin despegar los dedos de su sitio. Y todo Vim está pensado igual, atajos cortos para que las manos no salgan nunca de

[05:21] ahí. Eso sí, ojo, todo esto está pensado para el teclado inglés. En el español la barra, los corchetes o las llaves te obligan a hacer combinaciones raras con Shift o con Alt Gr. Así que los que usáis Vim con el teclado en español y decís que vais más rápido, también os lo tenéis que hacer mirar.

[05:39] 15 años después, en 1991, un programador holandés, Bram Moolenaar, saca Vim para el Amiga y lo mantiene más de 30 años hasta que muere en 2023, gratis. Lo único que pedía es que, si te gustaba, donaras a una fundación para niños en Uganda. Mientras tanto, Microsoft te pone un editor gratis a cambio de tu telemetría y de tu RAM.

[06:02] Y sí, lo de que nadie sabe salir de Vim tiene base real. La pregunta, de Stack Overflow, la han visto más de 3 millones de personas. Para que conste en acta, dos puntos, Q, enter. Y si la has liado y no quieres guardar, dos puntos, Q, exclamación. De nada.

[06:22] Tranquilo, que no hace falta saberse los 1000 atajos para que Vim te salve la vida. Para el 90% de las cosas con esto vas sobrado. Vim tiene modos. Lo abres y estás en modo normal, que sirve para moverte. Pulsas I y entras en modo inserción. Ahí escribes como en cualquier editor. Escape y vuelves. Dos puntos, W, guardas. Dos puntos, Q, sales. Dos puntos, W, Q, las dos cosas a la vez.

[06:50] Y cuatro extras. La barra para buscar. D, D, para borrar una línea entera. U, para deshacer cuando la lies. Y G mayúscula para irte al final del archivo. Ya está. Con esto editas cualquier configuración de cualquier servidor del planeta. 5 minutos de aprendizaje. Menos de lo que tarda VS Code en instalarte una actualización.

[07:11] Y ahora viene la parte que no te va a contar ningún vídeo de Vim te cambiará la vida. Durante años el gran argumento de Vim era programar más rápido. Y era verdad, ¿eh? No tocar el ratón, saltar a cualquier línea con dos teclas, borrar lo que hay dentro de un paréntesis con tres. Hay gente que programa en Vim a una velocidad que da miedo.

[07:31] Pero seamos honestos. En 2026 ya casi nadie escribe código a mano. Lo escribe la inteligencia artificial y tú lo revisas, lo pruebas y le echas la bronca. Yo mismo me he olvidado de la mitad de los atajos que me sabía. Hoy uso Vim para lo que os he contado.

[07:46] Variables de entorno, configuraciones, mis notas y poco más. Y aun así lo abro decenas de veces al día, porque para eso no hay nada más rápido. Y fijaos hacia dónde va todo. Las herramientas de inteligencia artificial que de verdad están cambiando cómo se programa, Cloud Code, Codex, Gemini CLI, funcionan en la terminal. en la terminal. Mientras tanto, el editor con inteligencia artificial de moda, Cursor, es una copia de VS Code, o sea, más Electron, Bloatware encima de Bloatware.

[08:19] El IDE gigante que lo hace todo está perdiendo el sentido. Si la inteligencia artificial escribe el código, el editor ya no es donde pasas 8 horas, es donde entras 1 minuto a retocar algo y para entrar 1 minuto gana lo que abre al instante.

[08:35] Así que hazte un favor, respeta tu RAM. Tu procesador no ha sobrevivido a tantas actualizaciones de Windows para acabar sirviendo de calefactor a un navegador disfrazado de editor. Cierra el Bloatware, aprende lo mínimo de Vim, son 5 minutos, lo vas a tener en cualquier servidor del mundo y tu ventilador te lo va a agradecer.

[08:54] Y si me vas a poner en los comentarios que tu VS Code con 70 extensiones vuela, abre el monitor del sistema, haz captura y pégala ahí abajo, que nos riamos todos. Si te ha gustado el vídeo, dale a like y suscríbete. Nos vemos en el siguiente.
