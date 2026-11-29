# KALI LINUX Nethunter en ANDROID SIN ROOT

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=f-pwT150opo)
- **Canal**: GEEK PROJECT
- **Publicado**: 2025-08-24
- **Recopilado**: 2026-11-29
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 09:14

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Este video va a ser super breve. Vamos a aprender cómo vamos a instalar lo que es Ned Hunter, mejor conocido como Cali Linux, en un dispositivo telefónico. Para todos aquellos que no dispongan de equipo de cómputo, esto es una buena alternativa, ya que tienen la posibilidad de usar herramientas como Nmap o cualquier otra herramienta de pruebas de penetración. Puedes llegar hasta un nivel intermedio, pero ya después vas a tener que acoplarlo con otros dispositivos físicos, ya sea un

[00:26] Raspberry P o algún otro dispositivo que sea portable. Para este video no importa que tu dispositivo no tenga root, pero tendrás unas limitaciones que en un momento más te los voy a explicar. Aviso de responsabilidad. Este contenido es educativo en ciberseguridad, con pruebas controladas y autorizadas. No se promueve el uso indebido y fomentamos un uso responsable y profesional.

[00:47] Por acá ya tengo mi dispositivo, lo voy a conectar a mi equipo de cómputo para mostrarles cómo sería el proceso. Voy a usar una utilidad que se llama script para que puedan ver ustedes la pantalla en tiempo real. Primero nos vamos a ir a Google y vamos a bajar una tienda que se llama fdroid, pero esta es la tienda oficial de Cali, entonces vamos a ponerle fdroid Cali Linux. Después nos vamos a meter donde dice netter Stort.

[01:10] Vamos a picar en estos tres puntitos y vamos a seleccionar modo escritorio. Aquí en esta parte dice descargar, ¿no? Entonces le vamos a dar en descargar. Nos dice que si queremos volver a descargar el archivo, a ustedes no les va a decir así porque yo ya lo descargué, por eso me está diciendo eso.

[01:25] Le voy a decir que sí. Y listo. Por acá ya tenemos el archivo descargado. Le vamos a dar abrir y después instalar. Aquí es probable que a ustedes les pida que permitan los orígenes desconocidos. Le van a dar que sí y luego se regresan y ya les va a permitir la instalación.

[01:38] Esperamos a que se instale la tiendita. Si nos marca por aquí un aviso de seguridad, hay que darle instalar. De todas formas, esto es porque todos estos programas y aplicaciones están hechos para seguridad de la información. Es muy probable que lo detecte como virus, pero no hay ningún problema porque es una tiendita que tiene certificaciones.

[01:55] Luego le vamos a dar a abrir y hay que esperar a que los repositorios acaben de actualizarse. Una vez ya actualizado los repositorios nos va a mostrar todas las aplicaciones que podemos instalar. Aquí necesitamos dos aplicaciones en si nos pide permisos hay que darle que sí a todo. Net Hunter BNC. Esto es para dotar a nuestro Cali Linux de una interfaz gráfica, si no lo vamos a utilizar a puro comando. Y le damos instalar. Aquí si les pide algún tipo de permiso hay que darlo. Sí, nos vamos a

[02:21] configuraciones y vamos a permitir los orígenes desconocidos para que nos permita instalar. Aquí dice fdroid, vamos a palomear y luego le damos instalar y ya vamos a tener instalado. Acá también le damos que sí, instalar de todas formas. Y listo, ya finalizó la instalación. Ya tenemos instalado Net Hunter Kex que nos va a permitir dotar de la interfaz gráfica como les comenté hace un momento. Ahora lo que necesitamos es Termux. Escribimos Termux. Aquí está el paquete que requerimos. Termoux emulador. La mayoría

[02:49] de los Termox más recientes tienen un problema con KEX, que es la parte que nos permite visualizar gráficamente nuestro sistema. Entonces, no vamos a instalar esta versión, vamos a instalar una en específico, una que esté un poquito más atrás. Me voy a ir abajo.

[03:02] Después voy a ir a la parte donde dice código fuente para ver la página oficial. Aquí le voy a dar los tres puntitos y mostrar sitio en escritorio. Aquí lo palomeo. Aquí en esta parte release nos vamos a versiones. Una vez estando en versiones, nos vamos de nuevo los tres puntitos y seleccionamos escritorio. Aquí tenemos las versiones y todos los commits que se han hecho.

[03:22] Nosotros vamos a bajar la última de Android 7+. A menos que tengas un dispositivo muy viejito, baja otra versión. Le damos clic por aquí y yo le doy en volver a descargar porque ya lo había descargado hace un momento. Me voy a descarga. Sí, hay que esperar a que se descargue nuestro APK. Una vez descargado, lo vamos a instalar. Con un clic le damos instalar. Si te dice que orígenes desconocidos, hay que darle que sí. De nuevo. Otra alerta, hay que darle que instalar. De todas formas, le damos

[03:47] que listo y nos salimos al inicio. Aquí ya tenemos todo lo que necesitamos. Aquí instalamos Termox y Neth Hunter Keks. Nos vamos a meter a Termox, le vamos a dar que permitir y esperamos a que cargue todo lo necesario. Si te pide algún permiso, reitero, hay que darle que sí a todo. Ahora vamos a empezar con unos comandos muy sencillos. El primero nos va a permitir compartir nuestro almacenamiento entre el dispositivo móvil y nuestro sistema operativo que vamos a instalar. Setup bar storage y le

[04:15] damos enter. Dice que los permisos se denegaron. Entonces, aquí nos manda directamente el dispositivo y le vamos a dar en la palomita para que tenga permisos de almacenamiento. Ahora nos regresamos, escribimos ls y aquí ya está una pequeña carpetita que se llama storage.

[04:30] Entonces, todo funcionó correctamente. Ahora vamos a traer el instalador de Cali con una utilidad llamada WGET que nos permite traer cosas de internet. Escribimos pg install wg pkg install w get y le damos enter y esperamos a que termine la instalación. Acá nos dice que si queremos continuar, vamos a escribir una Y y le damos enter. Ya instalamos esa utilidad, ahora vamos a traer el instalador. Acá vamos a pegar el comando que les voy a dejar en la descripción que nos va a permitir extraer el

[04:58] instalador de Neth Hunter. Y le damos enter. Una vez lo pegamos, escribimos ls. Y por aquí tenemos en el instalador nethunter.sh. Le vamos a dar todos los permisos posibles con ch mod + x y el nombre del instalador y le damos enter. Escribimos ls. Ya nos cambió de color, ya le dimos todos los permisos. Ahora lo vamos a ejecutar con punto barra. Escribimos install. Eh, yo le doy tab para que me lo autocomplete. Ahora le doy enter. Y si tienes un dispositivo que no te importa a ti el almacenamiento,

[05:29] probablemente te lleve aproximadamente 5 GB de almacenamiento si le das en full. Tú selecciona acorde a tu espacio y le damos enter. Y ahora vamos a esperar a que termine todo el proceso. Acá si nos pide alguna opción, tú puedes darle la y para que actualice, pero como realmente a mí no me importa la versión, le voy a dar, ¿no? Acá nos vuelve a pedir lo mismo, le voy a dar otra vez N. Aquí pues ya nada más nos resta esperar a que hagan la instalación y a que termine todo. Listo, aquí ya se terminó la

[05:54] instalación. Ahora nos pregunta que si queremos borrar el archivo roots, que es el archivo que descargamos para poder hacer la instalación. Le vamos a dar que no por si nos da algún error. Lo más seguro es que no nos dé ningún error. Ya después lo podemos eliminar por cuestiones de espacio si ustedes quieren. Le doy que no y le doy enter.

[06:10] Hasta este punto ya tenemos nuestro cali Linux instalado de forma s simple y sencilla. Si escribimos NH, aquí vemos que ya estamos dentro de nuestro sistema operativo. Por ejemplo, vamos a escribir ami y somos el usuario Cali. Ya tenemos acceso a un montón de herramientas.

[06:27] Ahora ya estás preparado si no tienes un dispositivo de cómputo para poder emprender un camino hacia el hacking ético. Podemos hacer un pin para probar a Google, que es 8.8.8. Damos enter y nos está respondiendo el pin de forma perfecta. Voy a cerrar el proceso. Ahora voy a poner Nmat para verificar que tenga por aquí la aplicación instalada y nos dice que la tenemos instalada de forma correcta.

[06:51] Entonces tenemos todo funcional. Nos vamos a salir para poder mostrarles cómo acceder ahora de forma gráfica a nuestro sistema operativo. Nos movemos un poco para arriba y dice kex psswd para setearle un password. Le vamos a dar un password Kexp WD. Le damos enter y nos va a pedir un password. Aquí te va a pedir dos veces el password. Tú debes de poner la contraseña que tú quieras. Yo en mi caso le puse 1 2 3 4 5 6. Después te va a pedir la verificación de tu contraseña. Escribes la misma. Aquí te

[07:19] pregunta que si nada más quieres visualizarlo gráficamente, tú le vas a dar que no porque tú quieres interactuar gráficamente con tu sistema operativo. Ya configuramos la contraseña, ahora vamos a iniciar el servidor BNC para conectarnos gráficamente a nuestro sistema. Escribimos net hunter kex y este símbolo de aquí. Ahora le damos enter y está inicializando nuestro servidor. Aquí si vemos nos arroja varios datos. nos dice que nuestro servidor está corriendo en el puerto 5901 y el ID del display es el uno.

[07:49] Vamos a salirnos hacia atrás, vamos a meternos a Net Hunter Kcks, vamos a darle permitir y nos vamos a conectar. Aquí en local host de uno porque en la configuración que vimos hace un momento decía ID1 en el puerto decía 5901.

[08:06] Entonces lo cambiamos la contraseña del BNC escribimos la que colocamos. Yo puse 1 2 3 4 5 6 y el usuario es si tú quieres ponerlo, si no no hay ningún problema. Aquí tienes que dejar el proceso corriendo, entonces no tienes que cerrar el Termux porque si no no se te va a conectar. Le voy a dar en conectar y ya tendríamos nuestro entorno de Cali Linux, todo nuestro sistema operativo funcionando por aquí. Por acá podemos movernos a todas las herramientas comunes que tiene como

[08:30] Metaexploy. Cualquier herramienta eh que esté en el sistema de Linux debe de estar por aquí y si no pues se puede instalar mediante apt. Y me regreso a lo que es Termox. Por acá ya cerré sesión y me desconecté. No les recomiendo que utilicen interfaz gráfica porque luego se acostumbran y es complicado desacostumbrarse. Siempre es bueno interactuar mediante comandos. Antes de cerrar el video, si se preguntan por qué tengo tantas herramientas diferentes y por qué tengo un Cali Linux Net Hunter

[08:55] terminal y una aplicación de net Hunter dedicada, es porque para este tipo de instalación se requiere que tengas privilegio root, lo cual es complicado de abordar en un solo video, pero espero más adelante poder realizar un video para que tengan todas las herramientas a un nivel más avanzado y además que no tengan ninguna limitación. Por este video sería todo y nos vemos en el próximo
