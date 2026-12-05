# JEV: Usando System One en Kubernetes

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=_vjc1EsygVs)
- **Canal**: Pelado Nerd
- **Publicado**: 2026-11-10
- **Recopilado**: 2026-12-05
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 14:54

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:10] Cuando vi esa escena en Avengers 1, lo primero que pensé fue, "Eso es imposible." Pero ustedes estarán pensando, "Bueno, Pablo, pero ¿qué es imposible que tenga un traje que pelee con Lers contra un alien?" algo así, ¿no? Para mí lo imposible es lo rápido que le respondió Jarvis e hizo una acción instantáneamente. ¿Por qué?

[00:31] Porque Jarvis tiene que tener muchísimo contexto para poder tomar esa decisión tan rápido, porque no solamente Tony estaba peleando y estaba eh en un momento de estrés y de urgencia, sino que le dijo de una forma rara, poné toda la energía en los propulsores. Le dijo, "Poné todo lo que tenemos en los en los propulsores." Entonces Jarvis en ese momento, en ese momento rápido, tuvo que primero darse cuenta que estaba Tony peleando. Sí, que el contexto, no saber lo que está pasando. Segundo, entender

[01:03] lo que Tony le quiso decir. Si lo que quiso decir con poner todo lo que tengamos en los propósitos. ¿Qué quiere decir todo? Y tercero, de no preguntarle nada, de simplemente actuar, simplemente ir, recibir esa orden y darse cuenta instantáneamente o muy rápido que tiene que hacer algo. Y eso con los modelos de inteligencia artificial tradicionales sabemos todos que no es posible. Cuando nosotros hablamos con chatt, hablamos con un modelo normal, le preguntamos algo y tarda un rato en responder, ¿está

[01:32] bien? Porque lo tiene que pensar, ¿sí? Tiene que buscar su información y tiene que crear esa oración, sí, de de respuesta. Y eso puede llegar a tardar varios segundos. Que en momentos como este es demasiado tiempo. Si Jarvis en ese momento le hubiera dicho, "Mm, I'm almost done thinking." Casi termino de pensar. A ver, Tony, ¿qué quiso decir?

[01:52] Tony quiso decir que que le ponga toda la energía. No me parece que no. However, viste cómo hace cuando hablás con la inteligencia artificial que va pensando. Bueno, todo eso puede llevar varios segundos y eso nos serviría. Y ahí es donde entra Jeff. Jeff.

[02:05] Jeff es una herramienta tipo System One Model. Básicamente lo diferencia con un modelo tradicional en el sentido que es extremadamente rápido y está pensado para tomar decisiones superrápido. Yo estoy caminando por la calle, viene un perro acercándose hacia mí. Yo no me voy a poner a pensar las diferentes escenarios y saber para dónde tengo que correr, no. Yo sé que me tengo que mover nada más porque ese perro me quiere morder como me mordió a mí una vez que estaba corriendo. Porque nuestro cerebro

[02:30] ya basado en todas las experiencias sabe que tiene que actuar rápido. Acá es lo mismo. Hay algunas veces que nosotros ya le podemos como empaquetar todo el contexto para que actúe rápido y solamente tome una sola decisión de las diferentes que yo les puedo llegar a pasar. Y para eso hice una demo. Este segmento está patrocinado por Omen AI.

[02:48] Toda esta inteligencia artificial tiene que correr en algún lado, ¿no? Siempre que pensamos en estos data centers pensamos en racks, discos, GPUs, networking, muchas luces, pero siempre nos olvidamos de la refrigeración. La química de este fluido que corre realmente importa. Pero la pregunta interesante que nos hacemos es, ¿qué medimos en ese fluido y cómo hacemos para medirlo? Ahí es donde entra Omen Centry. Es un sensor de cuatro unidades que se conecta a tu sistema de refrigeración y monitorea continuamente

[03:15] el refrigerante líquido en data centers, tomando y analizando muestras automáticamente para arrastrar tendencias y anomalías. Todas estas mediciones importan el pH, la alcanelidad total, la concentración de glicol, la conductividad, detectar metales de traza y así como también la temperatura y la presión. Un refrigerante fuera de rango puede atacar las placas frías, los colectores y los accesorios desde el interior, mientras que los cambios la concentración de glicol pueden afectar la transferencia

[03:41] de calor y la protección contra la congelación. Uy, cómo estamos aprendiendo hoy. Impresionante. Para quienes trabajamos en infraestructura, lo interesante es entender qué se mide en cada capa y cómo interpretarlo. Si corrés o diseñas infraestructura con refrigeración líquida, chequea Omen con el link que está en la descripción. Y gracias Omenade por patrocinar este video. Acá tengo una pequeña demo donde voy a mostrar, sí, un cláster de cnetes que está corriendo en este momento, tres

[04:04] eh podsine X. Y acá tengo una sección donde voy a mostrar el pensamiento de Jeff. Y acá, bueno, me permite escribirlo o hablar con el micrófono. Lo voy a hacer con el micrófono. Obviamente tod esto está codeadísimo, así que igual voy a dejar los links en la descripción por si lo quieren probar. We have normal traffic.

[04:22] Fíjate que ahí detectó. Sí. Eh, mi voz le pasó ese esa salida a Jeff, le pasó las opciones y devolvió con 100% de confianza que en 556 milundos que el tráfico es normal. Entonces, mantuvo los tres pots. Vamos a probar una cosa diferente. We have low traffic.

[04:46] Pum. Fíjate lo rápido que fue que actuó. 365 milsegundos. se dio cuenta de que estaba hablando de que estaba diciéndole poco tráfico y que tenía que escalar a un solo pot. We have high traffic. Y ahí pasó al 100% de confidence, ¿sí?, de que tiene que levantar 10 pots. Esto 100% real. Si yo hago acá gets, veo que tenemos los 10 pots y bueno, we have low traffic. Ahí va a pasar a un solo pot.

[05:14] Sí, confiance 99%. Fíjate que no sé si alcanzaron a leer, pero decía eh, "We have no traffic". Por más que obviamente pronuncié perfectamente, entonces como que entró un 99% de confianza que era eso. Entonces para eso Jeff nos permite basado en una lista de opciones, devolvernos una decisión extremadamente rápido y extremadamente barato. Bueno, Pablo, a ver, pero esto todo muy bonito.

[05:38] A ver, pero ¿qué puedes hacer esto con algo real? No, o sea, para qué lo podemos usar. ¿Qué hacemos nosotros cuando estamos devbagueando un problema? Seguramente lo que vamos a tratar de hacer es leer los logs, ya sea de la aplicación o los logs de cubernetes. Y nosotros lo primero que vamos a hacer es ver a ver qué está pasando y vamos a tratar de filtrar con nuestros ojos, ¿sí?, esos errores. Y la cosa es que es complicado. ¿Por qué? Porque muchas veces esos errores no son estándar. tal

[06:02] vez no están filtrando bien, por ejemplo, por el estatus, o sea, no no ponen si, por ejemplo, es tipo info, debug o error, lo que sea, o tal vez el formato es diferente, o tal vez obviamente no va a tener colorcitos lindos y va a ser fácil de diferenciar.

[06:16] Es muy difícil para un humano leer toda esa información y darse cuenta rápido del problema porque no sabes incluso a veces qué grepear, qué buscar. Tenés que tratar de buscar a ver si encontrá el error. Si no conoces la aplicación es muy difícil. Acá tengo otro caso donde también tengo tres spots corriendo y me hice un pequeño dashboard, obviamente lo hice con inteligencia artificial donde acá a la derecha tenemos los locks que están realmente pasando. Sí, fíjate que acá están todos. Es normal, es un es un

[06:41] Harbit que está pasando cada unos pocos segundos y vemos que está todo bonito funcionando. Incluso podemos ver acá lo loss de del clúster. Acá tenemos eh un par de errores de de cubernetes que eso ya está solucionado, como puedes ver, ya está todo andando. Entonces, ¿qué vamos a hacer? Vamos a a primero tratar de causar unos errores 500, ¿sí? Entonces, toco el botón acá de 500 y acá vemos que ya están algunos errores mostrándose.

[07:07] Bueno, no alcancé a ver. Ahí está. error del pod. Bueno, esto está muy rápido, pero fíjate que está fallando la aplicación. Sí. Y eh obviamente en este caso los errores 500 no necesariamente quiere decir que el pod caiga. Sí, en este caso los tres pots están funcionando, pero están mostrando errores. Entonces, ¿cómo hacemos para darnos cuenta que está pasando algo malo? Bueno, tocamos acá el botón de analyze nowo lo que va a hacer en realidad es disparar un comando de Jeff y le va a pasar los locks a Jeff y Jeff

[07:36] con su modelo de velocidad rapidísima de 547 milisegundos se dio cuenta de que hay problemas, ¿no? Con 52% de confianza se dio cuenta que fallando, con 99% de confianza que es un problema con la base de datos y acá tenemos diferentes errores, ¿si? y diferentes cosas que están eh fallando. Acá a la derecha del lado de cubernetes era son los cluster events que están acá, también les pasó eso y por eso también estoy viendo acá que encontró errores de el image pool, que fue son errores que fue apenas

[08:06] cuando levanté la demo, estos viejos, digamos, podemos ver que Jeffo dar cuenta del problema rápidamente y mostrarme que algo está pasando. Vamos a a recuperar y vamos a hacer otra cosa. Por ejemplo, vamos a crashar la aplicación. Esto lo que va a hacer es eh como su nombre indica, eh matar alguno de los pots. Fíjate que uno de los pots está fallando. Y acá vamos a ver los errores del lado de cubernetes, digamos.

[08:27] Sí, si tocamos nuevamente analizar ahora, vamos a ver acá a la derecha, ¿sí? que hay eh que está degradado nuestra aplicación, que tenemos eh dos de los pods eh funcionando, uno está fallando eh y el root cost image pol es buscar demo app local y eso no existe.

[08:44] Entonces como que se dio cuenta que el problema era un imaglo acá esto me va a levantar todo normal, me va a matar todos los pots y los a volver a levantar. Deberían estar todo en verde en un segundo. Ahí va levantando. Si le pongo nuevamente analizar, va a leer estos posts. Y bueno, parece que está todo bien acá en nuestra aplicación. Sí. Y bueno, vamos a tirar una más de Home, ¿sí? De Aur of Memory. Acá vemos que eh nuestra aplicación está fallando y nos vamos lo vamos a nuevamente hacer. Acá vemos que

[09:13] el pod está out of memory y acá viste que le hizo el home kilted. Encontró con 99% de confianza. Aquí el problema es ese. ¿Cómo funciona esto? Yo tengo dos archivos que son eh interesantes. Y acá es donde nosotros le pasamos esta configuración a Jeff. Jeff básicamente puede interpretar esto, este pack. Yaml yamel donde yo le paso las diferentes opciones, ¿sí? Las diferentes choices que puede hacer para responderme. Si.

[09:38] Entonces yo le puedo decir, estoy hablando de cubernet spots, eventos, cluster diagnostic y le paso todo ese como contexto a mi a mi modelo de Jeff. Le paso texto, ¿sí? y le voy a decir, mira, vos tenés que decidir lo siguiente, la salud de mis pots.

[09:53] Entonces, te voy a dar un tipo de de decisión que es tipo choice, o sea, tipo elección. Y los valores válidos van a ser healthy, degraded, unhealthy y unnown. La root cause, o sea, la causa raíz de este problema también va a ser una una lista de elección, ¿sí?

[10:08] Scheduling, imag, todo eso, si el máximo, el mínimo va a ser cero, el máximo va a ser cinco, ¿si? Los niveles van a ser normal, informacional, minor, degrade, ¿si? Y acá yo le doy contexto. ¿Qué quiere decir cada una de estas cosas? Normal significa no errors.

[10:22] Information quiere decir no table events, bla bla. Sí. Need attention va a ser un buleano. O sea, si va a ser need attention va a ser otra cosita que está acá. Ne attention, sí necesita que alguien lo revise. Las instrucciones que yo le voy a pasar a a mi modelo va a ser analizar los diagnósticos de cubernetes.

[10:37] Sí, que te voy a pasar pasándole estados de bots, eh, de pods, eventos, logs y vas a clasificar si el la salida de eso es healthy, degraded o uny, si esa salida es que está todo bien, si está degradado o si no está funcionando bien.

[10:53] Y trata de identificar la causa raíz más probable basado en las que yo te pasé. Entonces, toda esta información, todo este pedido, todo esta estas instrucciones se la paso yo cada vez que le paso los logs. Entonces, cuando yo estoy usando este servidor, van a pasar dos cosas. El primer paso que va a pasar, va a ejecutar este binario que se llama JBOs, que es el que yo lo tengo compilado mi máquina con el el comando analyzar ese directorio de demo con las packs. Ahí les voy a mostrar el otro. El

[11:19] provider va a ser Type Save, que es el provider de Jeff y un Jason. Y le voy a pasar los logs y también le voy a ejecutar uno de cubernetes. ¿Por qué tengo dos? Porque uno se chequea el estado de los pods en general, o sea, que esto funciona con cualquier clúster.

[11:32] Y el segundo que lo tengo acá con mi demo app también, fíjate que hice más o menos lo mismo, pero acá estoy haciéndolo como más específico para mi aplicación. Entonces, en este caso no solamente le estoy pasando si está healthy degraded, sino que le voy a poder pasar, por ejemplo, problemas con la base de datos, slow latency, sí, errores 500. Fíjate, también le estoy explicando un poquito más qué quiere decir cada una de esas cosas. El error 500 es sustain HTTP 500 responses, o

[11:58] sea, va a leer loss y si ve que hay muchos 500 va a clasificarlo como errores 500. Mi servicio este el que yo les estaba mostrando, va a ejecutar esos dos comandos, le va a pasar la salida de loss, se lo va a mandar a al servicio de Typesave, que es el proveedor de de Jeff, del modelo de Jeff, y Jeff me va a devolver solamente esa respuesta. Pab lo veo. Bueno, pero para no, ¿qué me importa de variar tan rápido? que en realidad podamos hacer algo más más tangible, más que pueda hacer algo.

[12:22] Obvio, eso ya depende de tu aplicación, de tu servicio, ¿no? En este caso, mi servicio que llama a Jef, yo puedo hacer que también haga algo, como por ejemplo mandar una alerta. Entonces, acá estoy recuperando mis pots, ¿sí? Y toqué acá el autopilot, sí, lo armé. Fíjate que ahora ya vamos a tener nuestros pots corriendo. Lo voy a volver a crashear.

[12:41] Sí, le voy a tirar errores 500, por ejemplo. Van a empezar a a aparecer los errores 500. Acá le voy a decir a Jeff que los analice, ¿sí? que analice los logs nuevamente va a encontrar el error y también en este caso mandó una un mensaje a Slack. Si vamos acá a mi Slack vemos que ahí se creó demo pack application failor, root code DV connection severity 3D has no safe page in a human. Bueno, obviamente este es un ejemplo no más donde esta aplicación solamente manda una alerta en Slack,

[13:07] pero obviamente la podemos conectar a lo que no queramos, podemos mandar un CUR, lo que sea. Esta aplicación lo único que está haciendo básicamente es detectando la salida, lo que le devuelve Jeff y decidiendo si tiene que hacer un page o no. O sea, si requiere atención va a mandar esa alerta. Entonces, ahora que tenemos este tipo de aplicaciones, podemos hacer algo como por ejemplo nuevamente we have low traffic.

[13:28] Lo traffic pasó y podemos hacer algo como put everything we got into the cluster. Y Jeff o Jarvis nos respondió [música] en 300 milisegundos que tenemos que escalar nuestro cler de cubernetes a 10. Es lo mismo que pelear contra los Aliens en [música] Avenger.

[13:51] ¿Vieron como hice cómo hice ese arco? Al principio empecé con la película de de Avengers y dije que esto no se puede hacer y lo llevé, lo fui llevando explicando cómo funcionaba todo y ahora lo pude hacer acá. Hice lo mismo, put everything we got. Lo hice, [música] lo logré. Chicos, por favor aprecien ese arco, esta historia que creé para [música] ustedes. Así que bueno, eso fue todo por hoy. Espero que hayan aprendido nuevo. Suscríbanse para más videos.

[14:16] Denle me gusta si les gustó. Dele no me gusta. Si después de usar Jeff y poder pensar rápidamente qué hacer, le mandas este video de Jeff y le decís, "¿Qué hago? ¿Lo pongo? ¿Me gusta o no me gusta?" Y Jeff te dice, "Ponerle no me gusta."

[14:37] Me jugó en contra. Me jugó en contra. Hice todo ese arco. Hice toda esa historia y me me defrabaste, Jeff.
