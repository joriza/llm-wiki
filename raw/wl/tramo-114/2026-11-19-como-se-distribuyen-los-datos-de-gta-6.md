# Como se distribuyen los datos de GTA 6?

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=sOrGL9OzEao)
- **Canal**: Pelado Nerd
- **Publicado**: 2026-11-19
- **Recopilado**: 2026-12-05
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 10:12

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:02] ¿Cómo distribuir un juego de más de 200 GB a más de 12 millones de jugadores? Este es el desafío que tienen que afrontar la gente de Rockstar para distribuir el juego del momento, el GTA VI. Si tenés que distribuir esos 200 GB 12 millones de veces por un link de 1 GB tardarías más de 600 años en hacerlo.

[00:22] Obviamente esto no sirve ya que hay mucha gente que lo quiere jugar hoy mismo. Entonces vamos a aprender los métodos que usan estos gigantes de la tecnología para afrontar este desafío sin igual. Bueno, ¿cómo hacés para distribuir tantos datos en tan poco tiempo? Bueno, primero que nada no es tan poco tiempo. Lo primero que van a hacer es habilitar el juego a las 12 de la noche hora local. O sea que si vos estás en Argentina lo vas a poder descargar en un a las 12 de la noche de

[00:50] tu casa. Si estás en España lo descargas antes, si estás en Nueva Zelanda lo descargas antes. Esto ya lo estás viendo seguramente en YouTube donde gente está jugando el juego antes que otras personas cuando vos todavía no lo puedes jugar. Pero también eso hay un asterisco porque estos juegos grandes permiten que la gente se lo descargue con anticipación, muchos días antes. En el caso de GTA el juego se lanza el 19 de noviembre, pero a partir del 10 de noviembre podías empezar a descargar el

[01:14] juego. Para ser específicos el 10 de noviembre a las 12 de la noche hora local. Esto quiere decir nuevamente que la persona que está en España se va a poder descargar el juego antes que la persona que está en Argentina, por ejemplo. Entonces ya empezás a distribuir bastante la carga, o sea, evitás que todo el mundo se descargue el mismo archivo al mismo tiempo. Bueno, ¿qué pasa cuando una consola o una persona pone a descargar el juego? Lo primero que va a hacer la consola es

[01:38] tratar de resolver el nombre, la URL donde se va a descargar el juego. En el caso de PlayStation es algo como gso.ww.pro.bla bla y lo que va a hacer tu ISP, esto lo estoy resumiendo, pero básicamente tu proveedor de internet te va a resolver un número que esa es la IP donde está el servidor real para descargar el archivo.

[01:57] Lo bueno que esos nombres pueden tener varios números también, que puede ser que yo me empiece a descargar el juego de la IP 2.23.164.242, pero tal vez mi vecino resolvió la IP 2.23.164.241, por ejemplo, y de esa forma vamos a dos servidores diferentes. No solamente eso, sino que los servidores grandes, como en los casos de PlayStation o de las consolas, tienen diferentes IPs basados en la ubicación de la persona que hace el request. O sea, si yo estoy en Argentina me va a devolver la IP

[02:29] 2.23.164, pero si estoy en España tal vez me me resuelve la IP 3.162. Entonces, nuevamente, de esta forma distribuimos mejor la carga. La persona que está en Argentina va a resolver va a ir a un servidor y la persona que está en España va a ir a otro servidor. No todos van a ese pobre servidor con 1 GB y tienen paran tardan 500 años en descargarse el archivo. Pero bueno, ¿qué son estos IP? Estos son servidores que tiene Rockstar en su data center.

[02:55] ¿Cuántos data center tiene que tener Rockstar para poder proveer estos archivos a todo el mundo? Bueno, no, en realidad lo que usan estas grandes empresas es una tecnología que se llama CDN o Content Delivery Network. Si nosotros tenemos un solo servidor donde todo el mundo se descarga los archivos, esto haría que ese servidor nuevamente se colapse, ¿sí? No no podemos hacer que todo el mundo vaya y busque archivos de un solo servidor. Entonces, lo que va a hacer una CDN es proveer diferentes

[03:21] servidores para diferentes ubicaciones. De esta forma la gente que está en América del Norte va a ir a este servidor, la gente que está en América del Sur va a ir a estos servidores de acá, la gente que está en Europa va a ir a estos, de África y bueno, se entiende.

[03:33] Nuevamente, de esta forma distribuimos mejor la carga y nos aseguramos de que no todo vaya a un solo servidor. Pero tal vez te preguntarás, bueno, Pablo, pero ¿cómo hacen estos servidores para tener esa información? ¿Cómo hacen para distribuirse esos archivos en todos los servidores y asegurarnos de que todos estos servidores tengan los archivos que necesitamos? En realidad esta tecnología de de CDN es simple y super efectiva.

[03:55] Para fines prácticos y para simplificar, voy a tener un solo servidor donde tienen los archivos originales, o sea, ahí donde los desarrolladores van y ponen los archivos de su juego. El usuario de que está en Argentina va a ir a pedir esos archivos a su servidor de Argentina.

[04:12] Este servidor de Argentina supongamos que todavía no tiene la copia de esos servidores originales. Entonces lo que va a hacer ese servidor es, primero que nada, fijarse que los tenga localmente. Si no los tiene, va automáticamente ir y descargar esos archivos del servidor original y los va a guardar en el servidor local. Entonces la próxima vez que un usuario de Argentina vaya y pida archivos a este servidor, el archivo ya va a estar ahí y lo va a descargar de forma local. Entonces de

[04:41] esa forma solamente hacemos la descarga del servidor original una sola vez por cada uno de estos servidores. Obviamente esto lo podemos escalonar y podemos hacer muchas capas de lo mismo, pero básicamente funciona de esa manera. Pero Pablo, ¿cómo hacés, por ejemplo, si querés tener una actualización? Bueno, primero que nada tenés que entender que estas actualizaciones no es que sea un solo archivo de 200 GB. No todo el juego está en un solo archivo, sino que son muchos archivos chiquitos. Entonces

[05:06] posiblemente cuando hagan una actualización no van a cambiar esos 200 GB de datos, solamente cambiarán algunos de ellos nada más. Bueno, pero Pablo, ¿cómo saben los servidores qué versión tienen? Hay varios métodos, pero uno de los más comunes es ponerle un nombre, sí, el nombre del archivo que contenga ya sea un número versión o un hash.

[05:26] Entonces tu consola va a conectarse a un servidor original donde le va a decir qué lista de archivos necesita con el hash, con el nombre de ese archivo y lo va a intentar descargar. Ese archivo va a tener un nombre diferente al archivo original, entonces se va a disparar este proceso de descargarse la nueva versión del archivo. Estos servidores que están en diferentes lugares del mundo se llaman pop o Point of Presence, que básicamente son servidores que están distribuidos en todo el mundo para

[05:54] tener literalmente más cerca esos archivos a los usuarios. También muchos proveedores tienen lo que se llama un IXP, que básicamente es un lugar físico, un data center, donde se comparte la red entre los proveedores de internet y algunos servicios de CDN. De esta manera, cuando un proveedor de internet requiere un archivo de estos servicios de CDN, en lugar de ir a buscarlos por internet, lo van a ir a buscar en la LAN, digamos. Van a estar en una red especial donde es más barato el tráfico,

[06:24] va a ahorrar internet. Nuevamente seguimos distribuyendo la carga y evitamos que estos cables literales que están entre los continentes tengan tantos datos por el medio. También hay casos en donde los proveedores de archivos, por ejemplo Netflix, esto es algo famoso en el mundo de de de la tecnología. Si vos tienes un ISP suficientemente grande, Netflix te puede dar un servidor para que lo pongas en tu rack, ¿sí? Es un servidor rojo, voy a mostrar una foto a ver si la encuentro,

[06:48] que ya tiene los archivos precargados de las series. Entonces, nuevamente, cuando una persona intenta descargar una serie o una película desde tu proveedor de internet, en lugar de ir a buscarlo a los servidores de Netflix, posiblemente tu proveedor de internet ya tenga una copia de ese archivo ahí o tal vez ese servidor de Netflix está conectado a una red especial donde se hace el mismo proceso del CDN de ir y descargarse la versión automáticamente. Bueno, ¿cuántos servidores estamos hablando? ¿Cuántos

[07:12] servidores tiene, por ejemplo, la red de PlayStation o la de Xbox? Básicamente los servidores de PlayStation tienen aproximadamente entre 12,000 y 15,000 IPs de IPv6 y unas 7,000 IPs de IPv4 para el caso de PlayStation, ¿sí?

[07:29] Obviamente esto es en este momento para para la la carga de GTA, pero seguramente esto va variando eh a medida que pasa el tiempo. Puede ser que haya un momento donde tengas menos o momentos donde tengas más. O sea que en el caso de PlayStation aproximadamente tienen unos 22,000 IPs que apuntan a unos aproximadamente 22,000 servidores. Sí, ya sé, es verdad, es posible que puedas tener un IP que resuelva un servidor en un lugar y una IP que resuelva otro servidor en otro lugar, pero no vamos a

[07:56] a complicarnos hoy. Vamos a decir que tienen aproximadamente unos 22,000 servidores con eh los archivos y en el caso de Xbox tienen aproximadamente unos 5,000 o 6,000 para IPv4 y unos 4,000 para IPv6, o sea un total de 10,000 para Xbox. Esto indica un poco el tráfico. No necesariamente, puede ser que los servidores de Xbox sean más grandes, pero se podría decir que es posible que PlayStation tenga el doble de servidores que de Xbox o un poco más. ¿Qué más? A ver, las consecuencias de esto. Bueno,

[08:23] eh como dije, cada país de estaba habilitado a descargar los archivos a partir del 10 de noviembre a las 12 de la noche hora local. Eso quiere decir que la gente de España y los proveedores de España vieron un pico de tráfico a las 12 de la noche cuando todas esas consolas que ya habían precomprado el juego automáticamente se pusieron a descargar eh los archivos. Y acá tengo otro también donde eh fíjate como el tráfico exactamente a las 12 de la noche se fue para arriba a descargar. En esta

[08:52] no es tan bestial. Esto sí es un IXP, como les explicaba recién, el IXP es esa red local, digamos, de eh tráfico. Fíjate que estos son 0,9 o sea, casi 1 tera por segundo de tráfico, ¿sí? En esta IX IXP eh o sea que se ahorra entre en en comillas aproximadamente 1 TB eh o 1 TB de de tráfico por segundo gracias a estas redes que puedan compartir archivos entre los proveedores de internet y las las CDN. Bueno, eso es todo. Quería comentarles entonces un poco sobre el [música] impacto de estos

[09:27] grandes eh momentos tecnológicos y las cosas que los desafíos que podemos ver en el mundo de internet. Así que bueno, eso fue todo por hoy. Espero que hayan aprendido algo nuevo. Suscríbanse para más videos. Denle me gusta si les gustó.

[09:40] Denle no me gusta. Si posteas este video el día que sale el GTA 6, o sea, no solo el día que sale el GTA 6, sino el día donde ya la gente lo tiene descargado, eso quiere decir que la gente está jugando al GTA 6 mientras vos posteaste el video, eso quiere decir que nadie ve tu video.

[09:57] No hay sponsor en este video, imagínate. O sea, ni siquiera el sponsor me habló. El sponsor estaba jugando al GTA. Feliz día del GTA 6.
