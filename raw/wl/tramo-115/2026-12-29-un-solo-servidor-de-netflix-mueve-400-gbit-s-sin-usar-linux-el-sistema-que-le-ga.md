# Un Solo Servidor de Netflix Mueve 400 Gbit/s Sin Usar Linux: El Sistema que le Ganó

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=tGMBop08PkU)
- **Canal**: El Inventor Sabelotodo
- **Publicado**: 2026-12-28
- **Recopilado**: 2026-12-31
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 13:44

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Mientras ves una serie en 4K desde tu sofá, una sola caja metálica de Netflix puede despachar 400 GB de vídeo por segundo, más de 25,000 reproducciones simultáneas, y no corre sobre Linux. Tampoco lo hace tu PlayStation 5. Hoy, en El Inventor Sabelotodo, descubrirás qué sistema operativo silencioso derrotó a Linux en una de las tareas más brutales de internet. Suscríbete al canal y abramos ese servidor por dentro.

[00:25] El protagonista de esta hazaña es un sistema operativo que casi nunca aparece en las portadas tecnológicas, [música] al que muchos ingenieros llaman medio en broma el Unix que perdió la guerra. Su nombre es FreeBSD. Lo más curioso es que su árbol genealógico es más antiguo que el del propio Linux. Después de que Unix naciera en los Laboratorios Bell, la Universidad de California en Berkeley empezó a crear y repartir su propia versión mejorada a finales de los años 70.

[00:51] De hecho, aquel equipo universitario ayudó a construir el lenguaje básico de red que dio forma al primer internet. Linux no apareció hasta 1991, mientras que la primera edición oficial de FreeBSD, la versión 1.0, salió en noviembre de 1993. [música] Llegó en segundo lugar a la gran ola del software libre y desde entonces perdió casi todos los concursos de popularidad.

[01:14] Sin embargo, la fama en internet y el poder real detrás de escena son dos mundos aparte. Si rascas apenas debajo de los aparatos que usas cada día, aparecen sorpresas enormes. El sistema operativo que da vida a la consola PlayStation de Sony desciende directamente de FreeBSD. Los gigantescos enrutadores profesionales de Juniper Networks, [música] encargados de mover arterias críticas del tráfico mundial, corren un sistema llamado Junos construido sobre esta misma base.

[01:39] Partes esenciales del código de red dentro de la Nintendo Switch nacieron aquí, e incluso WhatsApp levantó sus célebres primeros servidores sobre FreeBSD. En aquella etapa casi mítica en la que unas pocas decenas de ingenieros atendían a cientos de millones de personas conectadas al mismo tiempo. Y luego está Netflix, quizá el cliente más exigente de vídeo sobre la Tierra.

[02:00] Piensa qué sucedería si cada viernes por la noche millones de televisores pidieran sus películas a un único edificio gigante en California. Los cables submarinos colapsarían en minutos y tu pantalla viviría congelada. Para evitarlo, Netflix construyó una flota mundial llamada Open Connect, servidores propios instalados directamente dentro de los edificios de las compañías locales que te venden internet. [música] Durante la madrugada, cuando el tráfico duerme, esas cajas descargan las series

[02:27] y películas más vistas de tu región. Así, cuando pulsas reproducir, el vídeo recorre apenas unos pocos kilómetros dentro de tu ciudad en vez de cruzar un océano. Y el cerebro que gobierna esas máquinas es FreeBSD. Cada vez que arrancas un episodio, hay enormes probabilidades de que te esté respondiendo este supuesto perdedor.

[02:44] Llegados aquí, una duda debería empezar a picarte la curiosidad. Linux reúne a la inmensa mayoría de programadores del mundo y recibe el respaldo multimillonario de las mayores tecnológicas del planeta. ¿Qué ventaja tan poderosa encontró Netflix al apostar por un sistema mucho menos famoso? La explicación tiene dos mitades, un detalle legal que vale oro y un muro físico donde casi cualquier servidor convencional se ahoga. Empecemos por las reglas legales. Todo proyecto de software libre incluye una licencia que

[03:12] define qué puedes hacer con su código. La licencia de FreeBSD es sumamente permisiva. [música] Te autoriza a tomar el código, adaptarlo a tu medida e instalarlo dentro de tus equipos comerciales sin ninguna obligación legal de publicar tus modificaciones. La licencia de Linux sigue el camino opuesto. Si alteras su núcleo y distribuyes ese sistema dentro de un dispositivo que sale de tu empresa, quedas obligado a compartir tus cambios con el mundo. Para una compañía como Netflix, que arma cajas propias y las

[03:39] estaciona en miles de edificios pertenecientes a terceros, o para un fabricante de consolas como Sony, que protege su plataforma cerrada, esa libertad despeja montañas de trabas jurídicas. Aun así, seamos realistas, un papel legal jamás ha acelerado un solo archivo de vídeo. El verdadero monstruo técnico que Netflix tuvo que vencer se llama cifrado. Hoy prácticamente todo el vídeo viaja cifrado de extremo a extremo para resguardar tu privacidad. el camino habitual de una computadora para enviar

[04:06] una película cifrada resulta sorprendentemente torpe. Sigue el recorrido tradicional paso a paso. Primero, el archivo sale de los discos sólidos hacia la zona protegida del sistema operativo llamada núcleo. Luego, ese mismo bloque se copia hacia arriba hasta un programa común encargado de cifrarlo. Una vez cifrado, [música] vuelve a copiarse hacia abajo de regreso al núcleo y recién entonces sale hacia la tarjeta de red rumbo a la fibra óptica. Imagina a un empleado de bodega

[04:31] que para despachar cada paquete lo saca del estante, lo sube cargando por las escaleras hasta una oficina en el tercer piso solo para envolverlo en cinta de seguridad y vuelve a bajarlo al camión de reparto. Si mueves 10 cajas por hora, nadie lo nota, pero 400 GB por segundo significan despachar 50 GB de video cada segundo desde un solo chasis. A esa escala salvaje, subir y bajar escaleras copiando datos satura por completo la memoria del servidor mucho antes de llenar el cable de red. El verdadero

[04:59] cuello de botella no es internet ni los discos, es la memoria agotándose por mover los mismos datos una y otra vez. Para derribar esa pared, un equipo de ingenieros de Netflix liderado por Drew Galatin desmontó la tubería entera y la reconstruyó desde adentro sobre FreeBSD en tres saltos brillantes.

[05:15] Primero aprovecharon una orden del sistema llamada sendfile para empujar datos directo desde los discos hacia la red sin subir al programa intermedio. Segundo, movieron el cifrado hacia el interior del propio núcleo eliminando las idas y vueltas innecesarias.

[05:29] Y tercero, delegaron el trabajo pesado de cifrar directamente a circuitos especializados dentro de la propia tarjeta de red. En nuestra bodega instalaron una cinta transportadora que lleva la caja desde el estante hasta la compuerta del camión, donde una máquina automática la sella justo mientras sale rodando. Los registros públicos de Netflix hablan por sí solos. En el año 2020 exprimieron 200 GB por segundo desde una sola máquina. En 2021 duplicaron la marca alcanzando 400 GB

[05:56] por segundo. Usando la referencia oficial de Netflix de unos 15 megabits por flujo en 4K, eso equivale a más de 25,000 televisores reproduciendo video al mismo tiempo desde una sola caja. Y apenas un año después rozaron los 800 GB por segundo desde un único servidor.

[06:13] Menos copias, menos paseos por la memoria y una pila de red que Netflix tuvo libertad total para afinar hasta el último tornillo. Eso sí, por rigor técnico conviene hacer una aclaración justa. Hoy Linux también domina estos trucos de envío directo y cifrado acelerado, y entre ingenieros veteranos sigue vivo el debate sobre cuál rinde una fracción más. Pero cuando Netflix necesitó exprimir el hardware al extremo, forjó su solución sobre FreeBSD. Aquí surge una pregunta todavía

[06:39] más intrigante. Si el código es tan limpio y veloz, ¿por qué no lo vemos instalado en todas las computadoras ni dominando cada centro de datos? La respuesta revela dos filosofías completamente opuestas sobre cómo armar un sistema operativo. En sentido estricto, Linux no es un sistema completo, sino únicamente el motor central, el núcleo. Alrededor de ese motor, cientos de distribuciones arman sus propios sistemas combinando herramientas, instaladores y reglas [música] distintas. Esa diversidad

[07:05] ofrece opciones para todo, pero a veces convierte el mantenimiento a largo plazo en un rompecabezas de piezas creadas por equipos separados. FreeBSD sigue la ruta contraria. Se diseña y se entrega como un sistema operativo entero y unificado. El núcleo, las utilidades básicas, las librerías y los manuales oficiales viven juntos bajo un mismo techo, cuidados por un único proyecto. Si un desarrollador cambia el comportamiento del núcleo, lo habitual es que actualice su manual en ese mismo

[07:33] instante. Esa obsesión por la coherencia regala herramientas integradas que encajan como engranajes de relojería. Una de las más respetadas es el sistema de archivos ZFS, incorporado de fábrica y célebre por proteger enormes archivos mediante huellas matemáticas que vigilan cada bloque contra corrupciones silenciosas, además de permitir guardar copias instantáneas del sistema en segundos.

[07:54] Otra joya adelantada a su época fueron las llamadas jaulas, estrenadas por FreeBSD en el año 2000. Las jaulas levantaban muros invisibles dentro de un mismo servidor para aislar distintos servicios en compartimentos separados.

[08:06] [música] Mucho antes de que la industria se enamorara de los contenedores modernos, recordemos que Docker no apareció hasta 13 años después, en 2013. FreeBSD ya ofrecía esa herramienta lista para trabajo pesado. Claro que ese orden riguroso cobra un precio evidente en el mundo doméstico, los controladores de hardware. Si hoy intentas instalar FreeBSD en una portátil recién salida de la tienda, es muy probable que sufras con la tarjeta inalámbrica o la gestión de batería, porque la mayoría de los

[08:33] fabricantes escriben controladores primero para Windows y luego para Linux. Pero vuelve a mirar quién apuesta por FreeBSD y entenderás la ironía. En Netflix nadie le conecta una portátil moderna a un bastidor de Open Connect y Sony fabrica millones de consolas idénticas pieza por pieza que jamás se toparán con una tarjeta inalámbrica desconocida. Esas empresas eligen primero el hardware exacto y después moldean el software encima. Bajo ese esquema, los puntos débiles desaparecen

[08:59] por completo y lo que muchos llaman haber perdido la carrera popular es, en realidad, la otra cara de tener control absoluto. Antes de viajar atrás hasta 1992 para descubrir el pleito judicial que torció para siempre el destino de Linux y FreeBSD y ver qué novedades trajo la reciente edición FreeBSD 15, quiero abrir un debate contigo. Ponte por un instante en los zapatos de un director de tecnología que elige hoy la base de un proyecto crítico pensado para durar 10 años. Por un lado tienes a

[09:26] Linux, respaldado por una multitud gigantesca y compatible con casi cualquier pieza del mercado. Por el otro tienes a FreeBSD, más discreto pero construido con una coherencia impecable de principio a fin y una licencia sin ataduras. Te pregunto directamente, ¿por cuál bando apostarías tú? Por el poder imparable de la multitud en Linux o por la precisión quirúrgica de FreeBSD? Baja a los comentarios, deja tu voto claro y cuéntame tus razones. Continuemos, porque la causa por la que FreeBSD

[09:53] perdió a las masas tuvo muy poco que ver con su código y mucho con un golpe de mala suerte frente a un tribunal. A principios de los años 90, la rama de Unix creada en Berkeley disfrutaba de un prestigio enorme y parecía la candidata natural para conquistar las computadoras personales y el naciente internet. Pero 1992, la compañía dueña de los derechos comerciales de Unix, ligada al gigante telefónico AT&T, demandó al proyecto que distribuía el código derivado de Berkeley por disputas de propiedad

[10:22] intelectual. Aquel juicio envolvió al código de BSD en una neblina legal durante casi dos años, hasta que finalmente se firmó un acuerdo en 1994. Justo en esos dos años decisivos en que las computadoras baratas y el internet comenzaban a explotar, muchísimas empresas y universidades temieron tocar un sistema rodeado de abogados. Mientras tanto, un joven proyecto llamado Linux crecía libre sin demandas encima. Cuando la tormenta jurídica se disipó, la oleada de programadores ya había elegido

[10:50] bando y jamás miró atrás. Aún así, para compañías como Sony o Juniper, aquel desvío histórico pesa muy poco frente a una base predecible. Y hoy, un equipo con apenas una fracción de los desarrolladores de Linux sigue manteniendo un sistema capaz de sostener una de las mayores entregas de vídeo del planeta. ¿Y dónde se encuentra FreeBSD hoy? Lejos de haberse congelado en el pasado, sigue avanzando fiel a su estilo práctico. En diciembre de 2025 se estrenó FreeBSD 15, trayendo un titular

[11:18] que retrata a la perfección su carácter. Ahora incluso el sistema operativo base puede instalarse y administrarse con la misma herramienta de paquetes que gestiona cualquier otro programa. Arrancó como una vista previa tecnológica y pasó a ser el método predeterminado en las entregas posteriores. [música] Es justo esa clase de cambio discreto y poco llamativo que hace que mantener cientos de servidores sea mucho más sencillo. En cuanto a sus usuarios más famosos, en charlas públicas recientes [música] y en un

[11:44] estudio de caso publicado en 2024, Netflix confirmó que sus servidores de Open Connect continúan fieles a FreeBSD, con aquella última marca pública rozando los 800 GB por segundo. Cada caja estacionada dentro de un proveedor cumple una sola misión, servir archivos a toda máquina. Eso sí, Netflix corre su propia versión afinada, pero en vez de encerrarse en una copia aislada que sería carísima de mantener en cada nueva edición, sus ingenieros envían sus mejoras de vuelta al proyecto principal

[12:12] para que beneficien a todos. Y como el núcleo y las utilidades nacen juntos, un solo equipo puede leer, ajustar y probar toda la cadena como una sola pieza. WhatsApp, por su parte, recordó que ninguna arquitectura es eterna para todos. Tras hacer historia sobre FreeBSD, presentaciones técnicas de 2019 confirmaron su mudanza posterior hacia Linux. Con todo sobre la mesa, llega la pregunta práctica final.

[12:35] ¿Deberías probar FreeBSD tú mismo? Si administras servidores, quieres armar una caja seria de almacenamiento con ZFS, un cortafuegos [música] o un equipo de red que necesite trabajar tranquilo durante años sin sobresaltos, [música] sí. Enciéndelo un fin de semana en una máquina virtual, recorre su instalador sencillo donde casi nada queda oculto, rompe algo a propósito y abre su excelente manual oficial para arreglarlo. Sorprende lo transparente que resulta. En cambio, si buscas un

[13:01] sistema para tu portátil diaria o una computadora de videojuegos, ve directo a Linux sin dudarlo. Es la opción más cómoda y segura para el uso cotidiano. Hay una belleza silenciosa en comprobar que el Unix que perdió los titulares hace tres décadas no terminó olvidado en un museo. Sigue siendo el motor discreto que sostiene tu consola y entrega sin esfuerzo tu película de cada viernes por la noche. Ahora baja a los comentarios y cuéntame, ¿tenías idea de que tu maratón nocturno o tu PlayStation dependían en

[13:28] silencio de FreeBSD? ¿Y qué otra pieza escondida de internet quieres que abramos en el próximo vídeo? Si hoy descubriste un lado fascinante de la ingeniería detrás de las pantallas, apóyame con un me gusta y súmate a El Inventor Sabelotodo para nuestra próxima investigación. Nos vemos muy pronto.
