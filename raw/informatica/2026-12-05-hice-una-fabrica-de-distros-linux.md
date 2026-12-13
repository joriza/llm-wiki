# Hice una fabrica de Distros Linux

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=Kn1XSxOMVd0)
- **Canal**: La Chica de Sistemas
- **Publicado**: 2026-12-05
- **Recopilado**: 2026-12-13
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 09:49

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Mucha gente me pregunta, Alexia, qué tan difícil es armar una distro Linux, cuánto tiempo se tarda, semanas, meses, años. Y la respuesta es, ¿me creerías si le dijera que se puede hacer una distro Linux en cinco, 10 minutitos? Bueno, hoy vamos a hacer justamente eso. Hola, ¿cómo están? ¿Todo bien? Aquí Alexia, la chica de sistemas, y hoy vamos a hacer nuestra propia distro basada en Debian en, como dije antes, cinco minutitos con una herramienta que hice que se llama Lexi Builder, que es un primo lejano de

[00:26] Golden Dog Builder, es una versión ultra liviana y de uso público. Golden Dog Builder no. Es una herramienta privada hecha solo para desarrollar Golden Dog, pero te digo que tiene muchas similitudes porque funciona de una manera muy similar; es decir, pulea los paquetes vía de Bootstrap con lo que queremos tener adentro de la distro y lo va armando capita por capita, te entrega la ISO y hasta te puede hacer un test con una máquina virtual. La verdad que el programa es una versión liviana de

[00:51] Golden Dog Builder funcionando de una manera muy similar. Así que antes de pasar a armar nuestra distro de Linux en cinco minutos, así ustedes pueden aprender cómo hacer la suya propia, paso a explicar alguna cosita más. Si una persona tiene ganas de hacer una distro y distribuirla, la puede hacer con esta herramienta tranquilamente. Quizás no te salga una distro como Golden Dog, no porque Golden Dog es superior, sino porque tiene muchísimos años de trabajo adentro y se construye de otra forma.

[01:15] Quizás tampoco te salga una distro para salir a comerle la cuota de mercado a Ubuntu, pero uno nunca sabe, quizás sí. Pero los [se aclara la garganta] casos de usos en los que yo pensé para Lexi Builder quizás sean: el de un profesor universitario que quiere desarrollar una distro con sus alumnos con esta herramienta para aprender cómo funciona Linux; el de un entusiasta que le gusta mucho el ecosistema Debian, pero quiere armarse un Debian muy, muy a medida, muy minucioso ya desde el arranque y tener

[01:36] su propia ISO con su propio nombre, su propio logo, lo que fuera; o el de una empresa que utiliza servidores Debian y necesitan armarse una versión interna muy específica con sus propios repos o con lo que fuera y con los paquetes ya predefinidos, un escritorio muy puntual, etcétera, etcétera. Viene con dos instaladores, uno de texto que hice yo muy rudimentario para que se pueda instalar la distro, es muy básico, ya lo van a ver, pero funciona así lo que tiene que Y si no, también viene con calamares si

[02:02] se le agrega un entorno gráfico a la distro que vamos a construir. Así que bueno, dicho todo esto, basta de cháchara, manitos a la obra. Bueno, así que lo que vamos a hacer primero que nada es correr el programita que no tengo instalado, te lo podemos correr como Lexi Builder, así sin argumentos.

[02:16] Y se nos va a abrir todo esto. Si quieren arrancar de cero, simplemente pueden apretar la N o enter aquí, S para empezar de cero y ahora sí vamos a empezar a diseñar nuestra propia distro. Vamos a la opción de diseñar y acá vamos a tener lo siguiente, el nombre que le queremos asignar a nuestra distro, vamos a ponerle Mini Lexi. Versión 1.0 y hostname va a ser Mini Lexi.

[02:42] Ahora apretamos enter, pasamos a la segunda parte. El nombre visible va a ser Mini Lexi. El color de la distro a mí me gustaría rojo. El sitio web vamos a dejarlo vacío y la bienvenida, bienvenidos a Mini Lexi con un signo de exclamación, ¿no? ¿No? Ahí.

[02:59] Base Debian, podemos elegir la base Trixie, la base Forky que en realidad es Debian Testing o la base Sid. Vamos a hacerla con Sid solo para jugar un rato. Vamos a seleccionar repositorio main, el contrib, el non-free. Todo eso lo vamos a dejar. Y ahora se va a encontrar con perfiles, mínima, completa o personalizada. Vamos a usar una completa muy básica que en realidad entre completa y mínima no hay mucha diferencia. Podemos elegir un entorno de escritorio, ninguno. En paquetes extra vamos a

[03:26] dejarlo así como está. Idioma y región, acá podemos elegir idioma castellano, Buenos Aires, teclado latinoamericano. Esto igual mucho no importa si vamos a hacer una ISO que vamos a distribuir, ¿no? Pero podemos dejarlo así por ahora.

[03:38] Usuarios, acá no les recomiendo agregar ningún usuario porque fíjense que si dice para compartir, si eligen acá no, pueden crear un usuario, esto en el caso que hagan la distro para ustedes y ahí lo configuran ya para ustedes. Si la ponen en para compartir no va a guardar ningún dato personal porque se supone que es una ISO que van a distribuir y que la gente luego le va a configurar sus usuarios, sus passwords, etcétera. Inicio automático sí y con la imagen podemos utilizar un instalador de consola,

[04:04] ninguno o, en el caso que tuviéramos un entorno de escritorio, le podemos asignar calamares. Por ahora vamos a dejarlo así. Este es un instalador de consola muy básico que hice yo, como les conté antes, que hace lo justo y necesario, nada más. Y este es el sistema de compresión. Yo recomiendo este, que es el que viene por defecto, pero también pueden utilizar XZ o GZIP.

[04:22] Así que vamos a dejarlo así. Y si omiten documentación, la ISO va a pesar mucho menos porque no va a traer ni las man pages, etcétera. Bueno, pero esto ya depende de ustedes y lo que ustedes quieran hacer. Bueno, y acá tenemos todo el resumen. Lo que vamos a ver aquí, que es muy interesante esta opción, es que podemos pausarla para retocar a mano.

[04:39] Esto básicamente lo que va a hacer es abrir un chroot en el desarrollo que están haciendo, para ponerle un logo, para ponerle iconos, para hacerle toda esa estética si quieren o agregarle algún script o lo que fuera que ustedes quieran hacer. Si no, no importa. Como esta es la primera vez que lo hacemos y es solamente para mostrar, no vamos a tocar eso, pero si a ustedes les va a quedar el proyecto, a menos que lo borren, pueden siempre volver a esta parte y continuar construyendo su

[05:02] desarrollo. De hecho, así es como la irían manteniendo. Así que bueno, todo listo. Dice construir la ISO, te va a pedir sudo, obviamente, porque tiene que buildearla. Apretamos enter y te va a decir enter para relanzar con sudo.

[05:12] Ponemos que sí. Y ahora van a ver que va a ir haciendo todo el proceso de pulear vía de Bootstrap, que eso es la parte que yo les comentaba que funciona muy similar a Golden Dog Builder. Y acá te va a ir mostrando un porcentaje de lo que está descargando y esto es del total. El total va a incluir también la compresión y el cocinado, si se quiere, de la ISO. Así que vamos a darle un momentito y cuando termine vamos a probarla. Bueno, y ahí terminó. Si ustedes se fijan arriba a la derecha

[05:40] dice 1 minuto 45 segundos. Eso es lo que tardamos en construir nuestra propia distro basada en Debian. Obviamente la hicimos medio rápido como para mostrar, pero bueno, fíjense que no era tan complejo como parecía, bueno, con este programa, ¿no es cierto? Una recomendación para que todo funcione como me funciona a mí. Yo esto lo hice desde Golden Dog 2, también puede funcionar muy bien desde Debian Trixie.

[06:01] ¿Por qué? Porque van a tener que instalar el toolchain de Rust en la versión que estoy utilizando yo para este programa que fue el que hice. Van a necesitar algunos paquetes adicionales. Obviamente esto utiliza de Bootstrap, así que van a necesitar sí o sí un sistema base Debian para hacerlo, como Golden Dog 2 o como Debian Trixie. Así que esa es mi recomendación. Vamos a salir, vamos a montar la ISO en Lex Bien, vamos a abrirlo. Este es otro programita que también está disponible

[06:24] en Golden Dog que te permite levantar una máquina virtual muy sencilla, así que vamos a abrirla que es esta que acabamos de construir. Si ustedes se fijan el tamaño, 290 MB, chiquitita chiquitita. Así que vamos a abrirla, vamos a correrla.

[06:40] Mini Lexi 1.0. Ahí arrancó. Vamos a maximizar esto. Y bueno, tenemos vamos a hacer un cat etc os-release y acá tenemos la información de nuestra distro que se llama Mini Lexi y nosotros si quisiéramos instalarla podemos seguir esta información que dice ahí que se puede instalar con sudo mini lexi install, así que podemos hacer eso y este es el instalador que les dije que hice que es muy muy muy sencillito.

[07:10] Que es muy básico como verán, ¿no es cierto? Te va a preguntar en qué disco queremos volcar todo. Vamos a darle el disco 2 que es el disco virtual que elegimos. El nombre del sistema, vamos a dejarle Mini Lexi, vamos a darle un usuario.

[07:22] Vamos a poner una contraseña de root o no. Si no se pone contraseña de root se va a poder acceder por sudo, que es lo que yo recomiendo habitualmente. Y acá está todo listo. Vamos a escribir borrar en mayúscula para limpiar ese disco, formatearlo, etcétera y ahora van a ver lo que hace el instalador. Básicamente copia el sistema, lo formatea, prepara Grub, el arranque, etcétera etcétera. Es un instalador muy básico. Esto está levemente inspirado en Golden Dog Installer, el instalador que estoy

[07:50] desarrollando para Golden Dog 3. Hace lo que tiene que hacer, es así, muy sencillito. Ahí quedó la distro instalada, nos pide reiniciar, reiniciamos. Y acá tenemos nuestro Mini Lexi que es la distro basada en Debian que acabamos de construir en no más de 5 minutos, chicos.

[08:06] Ahí arrancó. Obviamente vamos a vamos a loguearnos y nos dice bienvenidos a minilexic que fue lo que habíamos puesto durante la construcción de la ISO. Y si nosotros quisiéramos ponerle un entorno de escritorio se lo podemos poner con tasksel, lo podemos configurar como nosotros quisiéramos, ¿no es cierto?

[08:26] [música] Acá le podríamos agregar, no sé, vamos a ponerle XFCE para salir un poquito de la monotonía de plasma y así es básicamente como ustedes pueden hacerla, ¿no es cierto? Obviamente que también podríamos haberle puesto un entorno de escritorio durante la instalación, pero yo quería mostrarles cómo se puede hacer una ISO chiquitita, chiquitita. Ahora cuando termine XFCE vamos a bootearla con entorno de escritorio y disfrutar de nuestra distro basada en Debian que hicimos en unos pocos minutitos. Y aquí

[08:54] tenemos nuestro minilexic que hicimos con el entorno de escritorio que acabamos de instalar. Y bueno, chicos, así es básicamente como se construye una derivada de Debian, sencillo y sin renegar. Y bueno, hasta aquí hemos llegado con el video de hoy. Si les interesa la herramienta la pueden ir a buscar a mi sitio web lexiworks.dev/lexibuilder o la pueden encontrar también en mi GitHub. Espero que les guste y cuéntenme si llegan a hacer algún trabajito con LexiBuilder, muéstrenme, cuéntenme en

[09:21] redes, etcétera, así también los puedo ir compartiendo. Les mando un fuerte abrazo, por favor, no olviden suscribirse al canal si aún no lo han hecho y nos vemos en poquitos días más con nuevo contenido. Adiós. [música] [música] [música]
