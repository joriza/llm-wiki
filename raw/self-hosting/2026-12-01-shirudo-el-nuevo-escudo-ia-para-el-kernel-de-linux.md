# SHIRUDO - El nuevo escudo IA para el kernel de LINUX

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=NLXZ3VEN4F0)
- **Canal**: Pelado Nerd
- **Publicado**: 2026-12-01
- **Recopilado**: 2026-12-05
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 12:54

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:01] [música] Hace un par de días eh OpenAI y Cisco anunciaron una nueva herramienta llamada Shirudo. Es un sistema open source que busca proteger a los sistemas Linux mientras los usuarios, los dueños de sistemas pueden eh conseguir el parche ante una vulnerabilidad. O sea, supongamos que sale un nuevo CVE que afecta a tu servidor, tal vez el parche todavía no está disponible o tal vez tienes muchos servidores y te lleva mucho tiempo aplicarlo. La idea de Shirudo es que por medio de agentes de

[00:31] inteligencia artificial pueden aplicar un parche temporal usando una tecnología que se llama eBPF, que ya voy a hablar de eso en un segundo, para poder frenar esos ataques sin la necesidad de tener que parchar instantáneamente.

[00:44] Obviamente, estos parches son temporales. Idealmente, deberías igualmente aplicar el parche, pero lo bueno de todo esto es que no hace falta que reinicies el servidor; o sea, que sería un parche incluso en el kernel sin tener que reiniciar, lo que lo hace superpotente. Y, como dije, está orientado para agentes de inteligencia artificial, por lo que debería ser superfácil y superrápido de usar. Esto en realidad no es algo nuevo, ya hay herramientas que hacen eh básicamente lo

[01:06] mismo y es una tecnología que se llama BPF, que significa Berkeley Packet Filter, que básicamente te permite interceptar paquetes en un sistema operativo como el kernel de Linux. Inicialmente estaba pensado para paquetes de networking, pero ya que estabas en el kernel y estabas implementando una solución ahí, ¿por qué no puedes implementar también paquetes de otro tipo? O sea, señales de otro tipo, como por ejemplo binarios que se cargan, networking, eh procesos, memoria y miles de otras cosas. Así llegó

[01:36] entonces eBPF, que es Extended Berkeley Packet Filter, que extendió básicamente esta idea más allá de todo lo que es networking. eBPF entonces te permite ejecutar pequeños programas a nivel kernel que sirven para interceptar señales y frenar o cambiar esas señales para evitar que pasen cosas. Por ejemplo, podríamos observar que hace un proceso o incluso que se ejecuten algunas acciones.

[02:02] Entonces, si nosotros podemos intervenir estas acciones, ¿por qué no usar esta tecnología como un segundo firewall? Esto nuevamente no es algo nuevo, ya hay herramientas como Cilium y Tetragon que hacen exactamente esto. Incluso Shirudo tiene sus raíces en esta última tecnología que se llama Tetragon. O sea, con tecnologías como esta tenemos nuestro network firewall que es a nivel IP. Después tenemos, por ejemplo, un web application firewall que básicamente permite interpretar qué tipo de tráfico

[02:30] está llegando a nuestra aplicación y después tenemos el internal firewall, digamos el firewall que está corriendo dentro del kernel, que nos permite ir incluso más de bajo nivel y bloquear algunas operaciones si es que lo necesitamos hacer. Bueno, vamos a hacer entonces una pequeña demo cómo funciona Shirudo. Yo acá estoy corriendo una Mac y tengo dos máquinas virtuales en Linux. Una vamos a usarlo como operador y una la vamos a usar como la máquina que va a correr nuestra aplicación y vamos a tratar de aplicar

[02:56] algunos parches ahí. Obviamente todo esto va a estar en la descripción por si lo quieren probar ustedes mismos. Es súper fácil de usar. Yo estoy usando una aplicación que se llama Lima para crear máquinas virtuales, pero lo puedes hacer en tu Mac con la que vos quieras, básicamente siempre y cuando tengas dos máquinas virtuales corriendo usando Linux. Tengo un pequeño script que permite hacer una demo, ¿sí? Todo esto está así que disculpen si tiene mucho lenguaje muy de ChatGPT,

[03:19] pero es lo que me permite hacerlo rápido. Como dije, tenemos dos máquinas. Una está corriendo un Linux con 7.0, con la versión 7.0 y la otra está corriendo un Linux con la versión 7.4. Dos cosas importantes a tener en cuenta es que estamos ejecutando este cat que lo que hace es mostrar el boot ID. Básicamente es como un identificador único para el boot de ese momento, o sea, que cuando reinicias la máquina ese boot ID va a ser diferente. La idea es mostrar que yo no voy a reiniciar la máquina cuando

[03:50] aplique este cambio. Y después tenemos los que se llaman los o son los parches que vamos a aplicar. Fíjate que acá tenemos ningún parche eh Y la forma en la que funciona Shirudo es como que instala unos certificados en las máquinas eh eh objetivo que permiten básicamente permitir a Shirudo aplicar estas reglas. Ten en cuenta que son reglas súper eh críticas. Estás haciendo cambios en el kernel, sí, de una máquina que está corriendo, que posiblemente corra cosas de producción. Entonces,

[04:24] esto es súper potente, pero a la vez es riesgoso, es inseguro que cualquiera pueda hacer estas cosas. Entonces, es muy importante permitir que nuestras máquinas que reciben ese parche tengan como una cuestión de certificado para que solamente nuestro máquina operadora pueda aplicar estos cambios. Bueno, ¿cómo se ven entonces estos parches y de dónde los sacamos? O sea, ¿cómo cómo sería el funcionamiento? Bueno, supongamos que sale una nueva vulnerabilidad. Yo ya hablé de la vulnerabilidad de copy fail, creo que

[04:53] hice un tweet, lo voy a poner por acá en la descripción y lo voy a poner por acá, que básicamente lo que hacía era que eh procesos podían escribir en una parte de la memoria que después permitían que cambiaran un bit especial en el binario para ejecutar los bits como eh esos binarios como root y básicamente era una vulnerabilidad en un módulo del kernel.

[05:13] La solución era obviamente parchar el kernel, poner una versión más nueva o desactivar ese módulo. Con esto lo que podemos hacer es buscar como un template, sí, de gente que hace este este parche y lo puedes aplicar en el momento. Te voy a mostrar cómo cómo se ve este parche. Acá tengo un eh ejemplo ya armado. Fíjate que después después voy a mostrar una charla abajo que tiene como diferentes secciones de todo esto del Shirudo, no es solamente la mitigación, sino que también permite

[05:40] probarlo, tiene fíjate que si vamos acá tenemos un directorio que tiene eh la el la forma de reproducirlo, un directorio con observabilidad y un directorio con mitigación, que básicamente es el parche en sí. Acá no les voy a mostrar la mitigación nada más por ahora y fíjate que es un código en C, que básicamente es un parche para el kernel. Esto yo no sé nada de C, pero acá lo que hace es evitar que en ese ejemplo específico de cómo se eh vulneraba esta vulnerabilidad que permitía el copy fail, con esto lo

[06:13] aplicás y básicamente está parchando el kernel para que no lo haga. Buenísimo, entonces tengo este archivo, ya tengo el agente de listo para ejecutar y tengo en la máquina que tiene que permite que le pueda escribir este este parche. Primero lo que vamos a hacer es eh compilar este parche, eh obviamente le paso eh el objetivo donde vamos a ir, a a qué parte del kernel lo va a hacer y también le paso eh las y los certificados que voy a usar para poder conectarme a la máquina objetivo. Eso va a creer como como un

[06:43] archivito punto que ahí lo creó. Acá tengo eh otro otro script que lo que hace es asegurarme de que no tenga el parche y estoy ejecutando el script que ya viene en ese directorio que le mostré recién para probar a ver si lo puedo reproducir, si puedo vulnerar, digamos, mi servidor.

[07:00] Fíjate que acá eh pasó, o sea, lo pude vulnerar. Entonces tengo el archivito reproductor y ahora lo que tengo que hacer es la mitigación. Entonces esto lo hago con el script número cuatro, voy a cargar ese parche que que que generé recién y ahora voy a aplicar este parche.

[07:18] Voy a aplicar el parche y fíjate que ya apareció en mi servidor. Fíjate que acá está status eh lleva 8 segundos aplicado el parche. Esto es un un una lista de eventos, fíjate que bueno, todas las pruebas que estuve haciendo, pero eh acá está que se cargó ahora cuando estoy filmando este video, ¿bien? Y eh tenemos entonces el mismo Fíjate que esto es CCCB8D1C.

[07:42] Si vamos arriba todo al principio cuando ejecuté, fíjate que acá está eh CCCB8D1C. Entonces esto indica que mi servidor no fue eh reiniciado. O sea, le aplicamos esto a un servidor que está vivo, que está funcionando y ahora vamos a ejecutar la prueba para ver si realmente eh el parche funciona, ¿sí? Y acá voy a volver a correr el mismo archivo para reproducir y fíjate que me dice o sea que eh efectivamente mi parche fue aplicado.

[08:11] Como podemos ver, comparar acá el boot ID eh es el mismo, o sea que el kernel no se reinició, o sea que pude básicamente aplicar mi parche en el servidor sin tener que reiniciar el servidor. Acá hay un pequeño eh explicación de cómo funciona todo esto.

[08:25] Básicamente nosotros tenemos nuestro agente que está trayéndose información, ¿sí? Constantemente de mailing lists, de chequeos de de diferentes repositorios, obviamente de los y eso todo eso se está haciendo digamos metido en agentes de inteligencia artificial que cuando ven que sale algo como eso que hay que aplicar, lo que va a hacer entonces es tratar de crear eh un parche como el que mostré recién, tratar de reproducirlo haciéndose directorio, ¿sí? Probarlo, asegurarte que funcione y si funciona eh

[09:00] el test lo va a aplicar digamos a nuestros servidores y de esa manera tenemos asegurado que nuestro servidor no está vulnerado. En este caso eh tenemos también un registro público para que la gente se pueda descargar estos parches sin tener que crearlos por sí mismo. Obviamente eso ya existe, ya lo trae, pero bueno, en el caso básico, pero bueno, en el caso extremo en donde haya un parche que solamente vos descubras, lo puedes hacer eh también, puedes crear tu propio parche y

[09:28] ejecutarlo y probarlo y listo. Entonces, ¿cómo funciona o sea cuál es la idea de usar una aplicación como esta? Puedes pensar de como una aplicación que tiene un repositorio de parches para vulnerabilidades que van saliendo. Entonces permite empaquetarlas, firmarlas y aplicarlas a nuestros servidores para que eh evitar la vulnerabilidad y también permite distribuir estos parches en diferentes eh repositorios, ya sean privados o públicos. Acá también voy a dejar eh este link de una de un blog post de

[09:59] cuando presentaron esto hace hace un par de días. Eh acá hay un ejemplo también de la vulnerabilidad de Eh tengan en cuenta que cuando prueban todas estas cosas y lo están haciendo con un agente, algunos agentes no les gustan eh que que hagas estas cosas, piensan que estás tratando de hackear algo, así que tuve que usar un modelo open source para poder usar. Entonces acá está aplicada la arquitectura que les decía recién, sí, tenemos eh la máquina operador que es el que va a

[10:23] tener la key para firmar todos los paquetes que vamos a hacer. Eh después tenemos estos parches, la la fuente donde vamos a traer esos parches, ¿sí? Lo vamos a a a construir, vamos a crear como el el el parche final. Esto después se puede llegar a subir a a un registro eh que puede tener todas estas estos paquetes ya firmados y después podemos tener eh en del lado, digamos, del servidor, tenemos un un CLI que se trae el paquete ya firmado del registro, ¿sí?

[10:54] Si es que ya existe, lo podemos crear también nosotros, como dije recién, y eh lo podemos aplicar en el kernel, obviamente chequeando que la la firma sea correcta, que permita hacer todos estos cambios y de esta forma aplicar nuestro parche sin a a un servidor de una forma segura.

[11:11] Tengan en cuenta que esto es una beta, recién recién sale todo esto, pero creo que está bueno pensar en que tenemos que nosotros llegar a la velocidad a la que los hackers pueden atacarnos, ¿no? No hay forma de seguir parcheando todos nuestros nuestros kernels a mano, es imposible. Eh salen vulnerabilidades cada todos los días, básicamente, y tener algo que lo pueda hacer de una forma automatizada como o o agentica, creo que es vital. [música] Y esto vendría a ser como un una defensa, un

[11:42] escudo a estos ataques. Así que bueno, espero que eh les haya gustado esta este pequeño video sobre Shirodo, chequéenlo. Voy a dejar el link en la descripción, por supuesto, para que lo puedan probar ustedes mismos. Y eso fue todo por hoy, espero que que hayan aprendido algo nuevo. Suscríbanse para más videos, denle me gusta si les gustó.

[11:59] De la no me gusta. Si después buscar eh esta esta aplicación Shirodo. Yo me olvido de poner el link en la descripción y y lo buscás en internet y te bajás Shirodo. La otra. Que cuando te baja esos parches en realidad son parches vulnerables, pero lo único que hacen esos parches son parches vulnerables, pero son buenos.

[12:25] Lo único que hacen es te mandan un mensajito y te dicen, ey, che, Pablito, mira, no era este, era Shishido. ¿Viste? No siempre no siempre el no me gusta es algo catastrófico. En este caso era bueno. Era otro que que te te re te redirecciona Shishido.

[12:43] Así que todo salió bien. Así que le puedes dar no me gusta ver. Sale todo bien, no te hagas problema.
