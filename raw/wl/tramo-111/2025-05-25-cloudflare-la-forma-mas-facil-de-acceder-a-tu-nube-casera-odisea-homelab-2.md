# CLOUDFLARE: La forma MÁS FÁCIL de acceder a tu NUBE CASERA | Odisea Homelab #2

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=l3ot7jD7XOY)
- **Canal**: Hector Pulido
- **Publicado**: 2025-05-25
- **Recopilado**: 2026-11-29
- **Idioma**: es (subtítulos manuales es (manual), transcripción literal)
- **Duración**: 16:16

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Imagina esta situación, tienes tu homelab o servidor personal, lo configuras para tener tus películas, tus documentos, tus fotos, incluso los servidores de tus juegos, pero sales de casa y de repente ya no tienes absolutamente nada de eso, trágico ¿verdad?

[00:15] Vamos a otro caso, imagina que acabas de crear una página web increíble y quieres mostrársela a tus amigos, no tienes dinero para AWS, Azure o algo así, así que decides alojar tu propia web, pero te das cuenta que necesitas abrir los puertos, lo cual es inseguro y puede convertirse fácilmente en todo un infierno.

[00:33] O piensas con toda la ambición del mundo hacer con tus amigos un servidor de Minecraft, pero al momento de empezarlo te das cuenta que te toca abrir puertos o algo así para que los otros puedan acceder a tu servidor. ¿Qué solución tenemos? Bueno, sí, ya sé que está en el título, solo déjame hacer algo dramático ¿vale?

[00:50] La opción correcta es utilizar un túnel, básicamente un servidor externo se conectará a nuestra computadora o servidor casero y transmitirá todo ese tráfico que nosotros le indicamos al exterior, centrándose obviamente en temas de seguridad, escalabilidad y todo eso.

[01:06] Para este vídeo me centraré en Cloudflare porque es gratis, sencillo y funciona súper bien, sin embargo te daré más opciones a medida de que avance el vídeo. Te mostraré cómo funcionan los túneles en cinco niveles. Lo primero que te quiero mostrar es que puedes crear un túnel de manera extremadamente rápida, eso sí, es un túnel desechable, perfecto para mostrarle un proyecto a tus amigos o probar tu app en distintos dispositivos.

[01:32] Solamente tenemos que instalar el cliente de Cloudflare en nuestro servidor o nuestra computadora o donde nosotros queramos. Eso lo haces dependiendo del sistema operativo que tengamos. Antes de eso, mira lo que tengo aquí, es una página web, es simplemente una aplicación en Django, a ver si yo la abro por aquí, es una simple aplicación en Django.

[01:53] Entonces mi trabajo va a ser exponer a todo el mundo esta página en Django. Entonces vamos a ver que es extremadamente sencillo de hacer. Simplemente vamos a irnos a Google, vamos a buscar Cloudflare Tunnel Fast y vamos a darle clic en la primera opción, donde dice Quick Tunnels.

[02:10] Y una vez aquí dentro de Cloudflare, simplemente seguimos estas instrucciones. Primero tenemos que instalar Cloudflare, que es el cliente de Cloudflare. Simplemente nos vamos a donde dice Linux y en mi caso, como mi servidor es de tipo ARM64, entonces voy a descargar este binario que es un .d, simplemente lo doy a descargar.

[02:32] Me dice que contiene archivos que pueden dañar nuestra computadora, pero pues Cloudflare es confiable, así que vamos a decir Keep. Entonces en una nueva ventana de la terminal, vamos a buscar nuestro instalador Cloudflare Linux RM64 y vamos a darle sudo dpkg-i y vamos a tomar esto y arrastrarlo.

[02:58] Sé que estamos usando la línea de comandos, pero créeme que es extremadamente sencillo de entender. Entonces ponemos nuestra contraseña y ya se empezará a instalar Cloudflare. Revisemos un momento y ya deberíamos tener todo instalado.

[03:12] Entonces simplemente vamos a escribir Cloudflare y nos dice, en caso de que nos diga algo como, ah, es de comando no encontrado, entonces algo hicimos mal, hay que revisar. Pero aquí nos salió enable to find config file, eso es exactamente lo que queremos.

[03:30] Simplemente vamos a darle Cloudflare y podemos seguir lo que nos dice por acá, launch a server y lo que hacemos es darle tunnel, menos menos, url y aquello que queremos mostrar. En este caso quiero mostrar mi 000.8069, eso quiero exponerlo al mundo.

[03:53] Entonces vamos a ir 0008069 y solo ponerle el http al principio. Y él empezará a crear nuestro túnel, ese túnel es desechable y después de un ratito nos entregará esto. A ver, voy a hacerlo un poquito más grande. Va a ser una, pues, una url que termina en tricloudflare.com.

[04:16] Entonces esto ya se lo podemos pasar a nuestros amigos o lo que sea. Ups, lo maté, lo maté sin querer. Vale, volvamos de nuevo. Y aquí, esto pues tiene ciertas limitaciones, ya veremos cuáles son. Pero esto se lo podemos compartir a nuestros amigos y, pues, ya estarán accediendo a nuestro local.

[04:35] Este es el local que está dentro de nuestra red, 00089. Y si nosotros le pasamos esta url, vamos a ver que ya tiene incluso https y todo bien configurado para temas de seguridad. Y ya nuestros amigos pueden ver nuestra página web, tal como nosotros la vemos.

[04:52] La url va a depender siempre de tu servicio y normalmente es localhost o 0.0.0 más un puerto. Y, pues, esto tiene ciertas limitaciones como que dura únicamente un tiempo determinado o que nada más permite tráfico http. Es decir, que simplemente puedes mostrar páginas web.

[05:14] Nada de servicios o videojuegos o nada por el estilo. Y otra cosa es que no podemos transmitir por acá cosas ilegales o ilícitas, tipo Jellyfin, con películas piratas y cosas así. No podemos hacerlo. Por acá lo tengo. Vamos a cerrar este túnel.

[05:32] Si yo cierro la ventana del túnel que ya estaba creado, pues, vemos que ya, de repente, ya no puedo acceder. Dice que el túnel está muerto y eso es exactamente lo que queríamos. Pero, ahora viene lo bueno. ¿Y qué pasa si queremos un túnel con un dominio personalizado que dure todo el tiempo del mundo?

[05:51] ¿Qué podemos hacer? Bueno, simplemente debemos crear una cuenta en Cloudflare. Vamos a hacerlo súper rápido. Cloudflare. Vamos a irnos a cloudflare.com. Cloudflare tiene una capa gratuita extremadamente generosa. Y justo por eso vamos a irnos con él.

[06:09] Entonces, cloudflare.com. Vamos a decirle iniciar sesión. Y aquí vamos a darle donde dice sync app. Nos pondrá un captcha. Nos preguntará ciertas cosas. Pero, al final, vamos a terminar con una cuenta de Cloudflare perfecta para usar.

[06:28] Entonces, aquí nos pide email, password y vamos a poner todos estos datos y vuelvo con ustedes. Estoy ahora mismo en mi computadora personal y voy a entrar a Cloudflare. Voy a entrar yo con mi sesión normal. Una vez dentro de Cloudflare, te van a salir tus cuentas.

[06:46] A ti solamente te va a salir una. A mí me salen dos porque en mi trabajo utilizo Cloudflare. Entonces, espero que esto esté censurado. Pero, vamos a entrar en nuestro correo simplemente. Y Cloudflare tiene un montón de cosas, pero un montón de cosas.

[07:03] De hecho, podríamos pasar horas aquí debido a que Cloudflare es el único provider que manejo prácticamente al 100%. Así que dime en los comentarios si quieres ver más cosas de Cloudflare y cosas que tu tier gratuito nos permite.

[07:18] Y antes de seguir, quiero saber si es un buen momento para decir que Cloudflare no me patrocina. Y pues eso, patrocineme perros. Ahora sí, dentro de nuestra cuenta de Cloudflare necesitamos añadir un dominio. Sí, podemos utilizar algún dominio gratuito tipo DocDNS, por ejemplo, pero no lo recomiendo.

[07:37] Sí, simplemente puedes comprar un dominio por menos de 5 dólares al año y abalujar ahí tus proyectos y tu portafolio. Si me preguntas a mí, suele ser una ganga comprar un dominio porque lo compras por un momento y ya lo tienes durante muchísimo tiempo.

[07:52] Y pues te sirve por un montón de cosas. Si eres desarrollador y no tienes una web, no sé qué estás haciendo con tu vida. Vamos a decirle aquí en Domain Registration, Register Domain y yo voy a buscar mi nombre, Héctor Pulido.

[08:04] Busquemos y hay varias opciones. Vemos que algunas son muy baratas como este que es de cuesta 7 dólares y medio al año. Esto no es mensual, esto es al año. Entonces vamos a buscar uno que me guste, uno que me guste. Me gusta el de Héctor Pulido Tech, pero 45 dólares al año son 45 dólares al año.

[08:25] Bueno, quedémonos con HéctorPulido.net, que pues no está mal. Aquí nos va a pedir algunos datos. Yo voy a algunas de estas cosas bloquearlas, pero creo que con todo esto estaría bien. Vamos a tenerlo un año. Están mis datos de tarjeta de crédito y simplemente vamos a comprar este tema.

[08:46] Listo, ya tenemos comprado HéctorPulido.net. Aquí hay muchísima información que pues voy a tener que censurar después, pero ya tenemos el dominio. También podríamos comprar el dominio en otra parte y de hecho eso saldría más barato.

[08:59] No sé por qué se me acaba de ocurrir y transferirlo a Cloudflare, pero eso es un poquito más largo. Y te voy a dejar una guía de cómo hacerlo en los comentarios. Pero bueno, simplemente ya elegí este, ponemos nuestros datos y ya estamos.

[09:11] Ya tenemos nuestro dominio. Yo aquí tengo el dominio de Pequesoft, que es la empresa de videojuegos que tengo. A ver... Y tengo el de HéctorPulido.net, que es el que acabamos de comprar. Ahora vamos a asociar este dominio, HéctorPulido.net, a nuestro servidor, que recordemos que tenemos y se está muriendo el asco, esperando que terminemos esto.

[09:31] Vamos muy rápido. Vamos a donde dice Zero Trust. Le damos clic aquí. Y ahora, ya como ya yo he entrado aquí, no me va a salir nada. Pero normalmente te dirá algo como precios, o compra, o lo que sea. Elige la opción gratuita.

[09:45] Por favor, no necesitas una opción más cara, no necesitas nada. Simplemente elige la opción gratuita. Vamos a irnos donde dice Networks. Vamos a irnos donde dice Tunnels. Y aquí vamos a crear otro túnel. Este es mi túnel principal, el que tiene, pues, mi servidor normal.

[10:01] Vamos a crear otro para prueba de YouTube. Vamos a utilizar Cloudflare. Recuerda que lo acabamos de instalar en nuestra máquina. Y le vamos a poner un nombre descriptivo. Y vamos a guardarlo. Y aquí nos va a dar unas instrucciones para, pues, simplemente instalar.

[10:17] Yo le puedo decir, por ejemplo, Debian, porque es lo más cercano a Ubuntu que tengo. ARM 64 bits. Y aquí se actualiza la manera. Esto es si no tuviéramos instalado Cloudflare. Recordemos que lo acabamos de instalar. Así que simplemente vamos a decirle sudo service install bla bla bla.

[10:35] Entonces vamos a darle, copiar. Y en nuestro servidor vamos a copiar y a pegar aquí. Aquí hay un token que este no se lo pueden dar a nadie. De hecho, yo apenas terminé el video voy a eliminar todo esto. Así que ni intentes usarlo.

[10:50] Y dice sudo cloudflare service install bla bla bla. Vamos a copiar, pegar. Y ya, o sea, no hubo ningún corte aquí. Ya me dice que el servicio ya está totalmente instalado. Entonces, si nos vamos acá, ya nos dice que estamos conectados.

[11:04] Es un proceso instantáneo. Entonces, de aquí podemos elegir una aplicación. Por ejemplo, yo voy a poner por acá portfolio.hectorpulido.net. Y el servicio, veamos en dónde está corriendo esto. Sería exactamente esto. Entonces sería 0008069.

[11:27] Y ese sería el servicio que vamos a exponer. Es dónde estamos y hacia dónde lo vamos a enviar. Entonces ya con esto guardamos el túnel. Y aquí estoy en mi computadora personal. Entonces, si yo voy a donde dice public hostname y copio esta URL.

[11:46] De hecho, aquí me deja ir directamente. Aquí tengo, aquí tengo mi maravilloso portafolio y mi web. Vale. Ahora, te quiero decir que no es necesario que hagas un nuevo túnel por cada servicio que quieras exponer. Puedes exponer desde tu túnel todos los servicios que tú quieras.

[12:02] Simplemente le vamos a dar YouTube Cloudflare, que es el que acabamos de crear. Edit y public hostname. Y aquí de nuevo podemos agregar todo lo que nosotros queramos. Incluso si queremos agregar un servicio que vaya directo al dominio.

[12:19] También lo podemos hacer simplemente dejando en blanco el subdominio. No se pueden repetir los subdominios porque si no, pues pasan cosas raras. Entonces, aquí podemos poner ya sea HTTP o HTTPS. Es decir, webs. Podemos poner nuestros SSH.

[12:37] Podemos incluso poner sockets de tipo TCP. O incluso esto es algo que acaban de poner y me voló la cabeza. Es que puedes compartir tus redes Zamba. Zamba es un protocolo para compartir archivos. Básicamente se ve como si fuera una carpeta dentro de tu computadora.

[12:55] Y es brutal. Pero bueno, el punto es que puedes crear aquí todos los túneles que tú quieras. Si guardamos y vamos a nuestra web, vemos que pues está perfecto. Y mira, si con esto no me he ganado tu like, yo la verdad es que ya no sé qué más hacer.

[13:12] Sin embargo, te seguiré mostrando otros servicios muy, muy interesantes. En el tercer nivel está Warp. Puedes deshacerte de tu aplicación de VPN y navegar de forma segura al estar fuera de tu casa. Todas las cosas que dicen de las VPN.

[13:27] Pero además, acceder a tu red local desde tu computadora o tu teléfono. Y puedes acceder a tus servicios desde cualquier parte. Te conviene configurar Warp si tienes servicios como Plex o Jellyfin. Ya que si Cloudflare se da cuenta que alojas este tipo de servicios, te pueden tirar la cuenta.

[13:46] Así que en estos casos una VPN es fundamental. Por cierto, ¿recuerdas que automaticé mi servicio de Jellyfin con Torrent? Para poder descargar películas usando Torrent de manera totalmente legal, guiño guiño. Y otro software para dejar de pagar Netflix y HBO.

[14:04] ¿Te gustaría que hiciera un video sobre eso? Ponlo en los comentarios. Quiero saber si es un tema que le interesa como para hacerle un video. Cuarto nivel, ya fuera de Cloudflare. Tenemos Playgit. Playgit.gg Que es un servicio que funciona exactamente igual que Cloudflare.

[14:20] Sin embargo, Cloudflare no permite exponer túneles UDP. De tipo UDP. Así que este servicio es lo que nos ayuda para servidores de Minecraft, servidores de tus propios juegos. Todo esto va por servidores de tipo UDP aquí en Playgit.

[14:41] Se instala exactamente de la misma manera. Simplemente se le da descargar. Buscamos cuál es nuestro binario, nuestro sistema operativo. Y de la misma manera que Cloudflare, pues te va a salir y vas a poder instalarlo. Déjame en los comentarios si quieres un video completo hablando sobre cómo configurar los servidores de Minecraft dentro de tu homelab o de tu servidor casero.

[15:05] Hay gente que incluso gana dinero con esto. Es increíble. Y por último y el quinto nivel. Y no quería irme sin mencionar Pangolin. Es un servicio de túneles totalmente autoalojado. Es decir, que puede ser una gran solución.

[15:20] El problema es que necesitas una máquina en otra parte. Tipo AWS, GCP, Azure, etc. Este software fue una recomendación del usuario EX6TENSEI. Muchas gracias por la idea. Quería dedicarle un poquito de espacio en este video.

[15:40] Sin embargo, al necesitar utilizar una máquina externa, mata un poco el propósito del Homelab. Sin embargo, si tienes muchos servicios y necesitas cierto nivel de estabilidad, es extremadamente recomendable utilizar Pangolin.

[15:53] Ahora sabes que es un error buscar la forma de abrir los puertos de tu router. Debido a que es inseguro e innecesario. Pero sabes que tengo un video en donde explico otros 10 errores que estoy 100% seguro que estás cometiendo ahora mismo como desarrollador.

[16:08] Sí, es así. Estoy 100% seguro de que cometes uno de estos errores. Así que dale click al video y nos vemos allá. Bye, bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye.

[16:35] Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye. Bye.
