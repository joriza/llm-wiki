# ¿Por qué nadie te contó esto? Funciones CUBO en Excel

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=eT7JrNfE5vw)
- **Canal**: Influexcel
- **Publicado**: 2025-12-29
- **Recopilado**: 2026-11-29
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 30:21

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Todo el mundo usa tablas dinámicas, pero a veces se quedan un poco cortas en flexibilidad si queremos hacer cosas muy concretas. Y ahí es donde entran las funciones cubo. Las funciones cubo te permiten [música] acceder directamente al modelo de datos para poder hacer cálculos y presentaciones que quedan fuera del alcance de las tablas dinámicas. Así que en este vídeo te voy a explicar cómo utilizar tres funciones principales: miembro cubo, conjunto cubo y valor cubo, para que puedas acceder

[00:27] directamente a los modelos de datos que tengas en Excel y montar la presentación con una flexibilidad que con las tablas dinámicas es auténticamente imposible. Si quieres empezar a sacar el máximo poder de tu modelo de datos, quédate hasta el final para ver todas las funciones cubo cómo te pueden ayudar.

[00:49] Pues vamos a ir ya con el caso práctico. Antes de empezar, como es, son funciones cubo que atacan al modelo de datos, tenemos que tener un modelo de datos. Aquí no vamos a explicar paso a paso cómo se ha hecho, pero bueno, lo podéis ver en el archivo si os lo descargáis, pero básicamente tenemos una tabla con usuarios, calendario, lugares donde se puede trabajar, ubicaciones de la empresa, tipos de evento y hemos creado dos medidas, horas y días.

[01:15] Estas tablas que están en el Excel las hemos subido a Power Pivot y si vamos al modelo veremos que tenemos estas tablas y también las relaciones entre esta información, entre las dimensiones y la tabla de hecho, que es lo que vendrían a ser la parte analítica de los datos. Es decir, tenemos todas las horas recogidas, tenemos los usuarios, tenemos las los tipos de semana, bueno, todo este modelo que si lo vemos en diagrama veremos que hemos montado aquí nuestro modelo en estrella para que podamos

[01:46] acceder, ya sea con tabla dinámica o con tabla o con tabla de o con las funciones cubo, que es lo que vamos a hacer hoy. Pero este sería un punto de partida, es decir, un modelo de datos cargado en Power Pivot. Cerramos. Vale, normalmente estamos acostumbrados a trabajar con el modelo de datos si accedemos directamente a través de una tabla dinámica. Pero lo que vamos a hacer hoy es ver las funciones cubo. Pues una vez hemos visto ya el modelo de datos, lo que vamos a hacer ahora es ver cómo podemos empezar

[02:17] a hacerle preguntas a ese modelo de datos para poder ir recuperando información que podemos utilizar en nuestros reports de una forma más flexible que si lo hacemos directamente con la estructura de tabla dinámica, que estamos limitados pues a lo que nos permite hacer la tabla dinámica.

[02:31] Entonces, primera función super importante, conjunto cubo. Conjunto cubo lo que nos va a permitir es saber qué valores tenemos en alguna dimensión por la cual queremos preguntarle a la base de dato. ¿Cómo podemos hacer esto? Pues básicamente escribiendo la función conjunto cubo.

[02:50] Aquí la tenemos. Lo primero que nos pide es la conexión. Siempre que estemos trabajando en en con el modelo de datos de nuestro Excel, siempre va a ser this Workbook data model fijo. Ya nos lo pone cuando vamos poniendo eh comillas, ya nos muestra este modelo. Si tuviésemos más modelos vinculados al Excel, tipo estamos buscando el de Power BA, por ejemplo, y estamos pinchando un un modelo externo, aquí nos aparecería reconocido y lo podríamos elegir también para trabajar con ese modelo externo.

[03:21] Luego lo que nos pide es una expresión y esa expresión normalmente es una expresión mdx. Si abro aquí pongo doble comilla. ¿Veis aquí? Acabo de abrir doble comilla y ya me aparece todo este cuadro de todo lo que tengo en el modelo de datos y puedo navegar, digamos, hacia los valores que necesito. Por ejemplo, en este caso vamos a de los usuarios.

[03:46] Vamos a ponerlo aquí. Vamos a elegir usuarios. Si pongo un punto, me abre el siguiente nivel y entonces ya estoy en usuarios y tengo una serie de nombres para esta tabla. Pues cuando se creó el mail que tiene el último nombre, vamos a aquí el el nombre del usuario, este de aquí. Le doy a tabulador, pongo punto y aquí me empieza ya a mostrar una serie de eh jerarquías por si quiero todo agrupado, por si lo quiero eh por detalle. podría ir hasta el hasta un elemento concreto, pero lo que voy a

[04:19] hacer aquí es que me ponga todos los valores. Para que me ponga todos los valores, tengo que utilizar la expresión children. Children lo que me va a poner aquí es el resumen de todos los valores que tengo disponibles. Ahora veremos cómo funciona. Eh, y luego título. El título lo que me permite es, como en esta celda voy a meter un conjunto de valores, un cubo, le puedo poner un nombre para verlo en en pantalla. Pues voy a poner aquí usuarios.

[04:49] Vale, aquí ya me dice si lo quiero ordenar y no. Ahora veremos estas opciones. Cierro y me genera aquí me pone usuarios, que es el texto que le he puesto aquí, pero no me muestra nada más. Yo si hago clic aquí doble, nada, no puedo ver nada. Lo primero que voy a tener que hacer es utilizar dos funciones de apoyo que tiene conjunto cubo, que una es una que nos va a decir cuántos elementos ha encontrado. Es decir, si yo voy aquí y le digo recuento conjunto cubo, le voy a eh aquí abajo, aquí digo igual recuento

[05:19] conjunto cubo. Marco el conjunto que acabo de crear, este de aquí y cierro paréntesis. Y este me va a decir el número de elementos que encuentra dentro de ese cubo. Me dice que 15. Okay, pero ¿cuáles son esos? Y aquí es donde entra otra función. Es una función que se llama eh miembro, conjunto miembro rango cubo. Esto lo que nos permite es decirle dentro de este cubo qué qué valor quiero ver, el uno, el dos, el 3, el 4, el 5, hasta 15 en este caso. Vamos a ver cómo sería.

[05:52] miembro conjunto cubo me hace que le pida la que que le diga qué a qué modelo de datos accedo. Como estamos en Excel siempre es este de aquí. Punto y coma expresión conjunto. Aquí es donde tengo que hacer referencia al cubo que he creado. Aquí lo tengo en la celda con usuarios.

[06:14] Y ahora le tengo que decir qué elemento quiero ver. Por ejemplo, si yo pongo pues el número uno, cierro paréntesis, el resultado es que me va a dar el primer nombre que encuentra dentro de usuarios. Pero claro, yo voy a querer saber, por ejemplo, todos los que hay dentro. ¿Cómo puedo hacer eso? Como tengo el número de elementos que hay, yo podría arrastrar y poner 1 2 3 4 5 6 repitiendo la la fórmula, pero también puedo utilizar la función secuencia para que me los vaya a buscar todos de golpe. Y donde aquí

[06:42] había puesto un uno fijo, yo puedo poner secuencia. y el número de usuarios. Recordar que secuencia me va a generar una lista eh del 1 al 15. Ahora hago clic y aquí tendría ya todos los usuarios que está encontrando dentro de la tabla usuarios porque es lo que le he pedido. Me he generado un cubo, he mirado cuántos elementos había y ahora me los está enseñando. ¿Vale? ¿Qué otras funciones se puede hacer con esto? Voy a copiar estas de aquí. Las copio aquí. Okay, ahora ya tengo lo mismo, pero vamos a

[07:15] ver porque ahora imaginaos que yo este listado lo quiero ordenado por nombre, no por nombre no, que ya lo tengo. Ordenado por una de las medidas que tengo. Hemos visto que teníamos dos medidas, una que era ventas y otra que era hay uno que era días y otra que era horas realizadas. Pues bueno, voy a elegir una cualquiera. Antes, cuando estábamos escribiendo la función, hemos llegado a este punto, hemos puesto el título, pero nos quedaban aquí un par más de parámetros, orden y ordenar por,

[07:43] ¿vale? Entonces, orden yo puedo utilizar una medida, una medida que me ayude a ordenar estos valores. Voy a poner punto y coma. Aquí ya me sale el que cómo lo quiero ordenar, si de arriba abajo, si de abajo arriba. Vamos a poner descendente.

[07:59] Aquí va. Es decir, quiero que los que hagan más horas en este caso, eh, salgan arriba. Y aquí puedo seleccionar una medida. Todas las medidas que creo dentro del modelo me genera un conjunto que se llama meures, que lo tengo aquí, le doy punto y coma, y me salen todas las que tengo creadas, orden, días, tal. Vamos a quedarnos con estas dos. Por ejemplo, elijo horas y lo que le estoy diciendo aquí es que me ordene de mayor a menor por esta medida todos los usuarios que tengo dentro de esta tabla. Ahora, al

[08:31] hacer clic, el número de usuarios es el mismo, pero si nos fijamos ya el orden ha ido cambiando en función de las horas que tienen dentro del modelo calculado a través de esa medida. ¿Vale? ¿Qué otras cosas puedo hacer?

[08:46] Vamos a copiar aquí y lo que vamos a poner aquí es que me filtre, que me haga un ranking y tenemos dos tipos de ranking, top o bottom. Pues vamos a empezar por el por el de arriba y voy a escribir top count. Abro paréntesis. Aquí ya le estoy pasando estos datos de aquí. Okay, pero aquí pongo una coma porque quiero poner más cosas porque le voy a pedir que top counto, le tengo que decir cuántos elementos quiero, pues le voy a decir que me ponga cinco, por ejemplo, y en función de qué

[09:24] medida. Vale, pues yo aquí ahora otra vez le voy a indicar, ¿no? Esto de aquí, esta comilla de aquí desaparece aquí y le voy a indicar que dentro de medidas, measures en inglés, me ordene el top cinco por el número de horas realizadas. ¿Vale? Aquí he generado esta otra expresión. Si la marcamos aquí, a ver si la podemos ver un poco más grande. Exacto.

[09:51] Y en el fondo, si os fijáis, todo esto de aquí dentro es un texto, ya que está dentro de, entre comillas, y lo que le estoy diciendo es que me coja de este listado de aquí de los usuarios, me coja cinco y me los ordene y me haga un ranking en función de las horas que de la medida horas que tengo definida.

[10:13] Cuando yo hago esto, esto de aquí ya no hace, ya no es necesario esta parte de aquí. Y esto pues podría ser ranking top, un nombre que me sirva como referencia. Ranking top. Venga. Vale. Bueno, me da error. Me he olvidado aquí este paréntesis. Le pongo el paréntesis y ahora sí que me reconoce. Y entonces me está haciendo el ranking y me está poniendo estos cinco eh cinco usuarios, cinco cinco personas del equipo, en el cual me estoy quedando con el top cinco.

[10:52] Si aquí yo le pongo tres, veremos que automáticamente esto me lo ajusta y me pone solo los tres primeros. Vale, lo mismo. Vamos a por aquí. Copio aquí, pero en este caso puedo poner que en vez de top count. count. Vamos a ponerlo en mayúsculas y lo que tendría aquí son los tres que menos horas han hecho. ¿Vale? Al final estos son formas de ir a una dimensión.

[11:21] Lo podríamos hacer con cualquiera de las que tuviésemos y filtrar elementos que queremos que recuperar. Y podemos hacerlo directamente, podemos hacerlo ordenando un completo por una por una medida que tengamos o bien podemos decir que nos haga rankings, ¿no? Que nos cojan los de arriba o los de abajo, ¿vale? Pero claro, normalmente si yo tengo estos valores, lo que voy a querer hacer es añadirles un valor, una cuenta, es decir, el resultado de una medida aplicado a estos elementos.

[11:51] ¿Cómo lo puedo hacer? Y aquí entra otra función clave dentro de las funciones cubo, que es valor cubo. Valor cubo. También me pide la conexión, se la pongo aquí y aquí le tengo que ir poniendo todos los valores que me van a filtrar el resultado de la medida que quiero hacer. Por buena práctica la puedo poner como en el orden que quiera, pero yo le puedo decir que quiero el valor cubo. Siempre indico pues la medida que quiero utilizar. Pues medidas, vamos a ponerlo aquí, ¿no? Perdón,

[12:21] medidas, no, measures. Ahí va. Punto. Y pues quiero saber el número de horas, que si yo pongo esto y lo dejo así, me va a poner las horas totales porque no estoy filtrando por nada. El cubo va a va a hacer la medida entera. Yo le doy aquí y me dice, pues 25,600 horas. Pero yo quiero filtrar por cada uno de estos valores. Voy vamos a estos, por ejemplo. Entonces, lo que tengo aquí es que puedo irme aquí, punto y coma, y añadirle este contexto, es decir, el contexto de que los usuarios

[12:57] sea lo que yo le ponga aquí. Yo puedo ir aquí y decirle, "No, que sea este de aquí." Hago intro y ahora estas 889 ya corresponden a esta versión de aquí. Yo esto podría arrastro para abajo y me iría dando el resultado de cada uno de las personas que están dentro de este conjunto que hemos creado. En este caso pues el real ranking top, pero también podría hacerlo, por ejemplo, con este de aquí.

[13:24] Y lo vamos a hacer utilizando una función map para ver que también la combinación de funciones dinámicas con las funciones cubo funciona bastante bastante bien. Entonces, vamos a hacer esta misma función. La copiamos, pero lo vamos a hacer sobre este valor, estos valores de aquí, por ejemplo.

[13:46] Entonces, vamos a poner función map. Recordar que map necesita un array, que este sería una array porque es el resultado de una secuencia que está yendo al cubo y cogiendo un un determinado número de elementos. Lambda. Abro paréntesis. Le ponemos el guion bajo para que me me tome como referencia en cada celda que va a analizar eh el valor que tiene. Y aquí le pongo la la fórmula que ya tenía, que está aquí, ¿vale? valor cubo y sustituyo lo que era el valor fijo que tenía a una celda al

[14:20] valor que me está dando en cada iteración de la función map gu bajo v y cierro los paréntesis correspondientes. Ahora el resultado que tengo es que para todos estos valores de aquí me está dando la respuesta. Es decir, Dwight 2,250 horas, Toby 2030, Oscar 1902.

[14:41] Por supuesto, esto es dinámico respecto al número de elementos que tengo. ¿Qué quiere decir? Que si me voy aquí y digo que en el cubo que ha generado este listado en vez de tres, pues quiero siete, el resultado automáticamente se me va a expandir por todo este lado de aquí. Le pongo en negro que estabais apagado, ¿vale? Y tengo los que me aparecerían en este punto, ¿vale? Esto ha sido cómo trabajar con conjunto cubo, es decir, yo tengo unas tablas, sé el nombre del conjunto, hago una serie de

[15:18] filtros sobre sus elementos y los voy a poder aplicar a los cálculos que hagamos. Si lo que estás viendo en este vídeo te está gustando, hay [música] mucho más, te lo prometo. Así que si quieres estar al tanto de todo lo que hacemos, dale like al vídeo, suscríbete al canal y activa la campanita para que te lleguen los mensajes inmediatamente cuando publicamos nuevos vídeos. Así no te perderás nada de todo lo que viene. Y te prometo que lo que viene es mucho.

[15:44] Así que clic, clic, clic, clic, clic, clic, clic a todo, clic a todo, clic a todo. ¿Qué más puedo hacer? Pues normalmente nos gusta también trabajar con segmentadores y aquí he generado dos segmentadores, un segmentador de fechas y un segmentador de tipos de evento.

[16:02] ¿Cómo se accede a los inventadores? Porque es muy parecido, pero no es igual. Como veíamos antes en el en el ejemplo del conjunto cubo, crebamos creábamos un cubo, buscábamos los elementos e íbamos a buscar a ese cubo para poder ir extrayendo línea a línea los elementos que había.

[16:22] Pero, ¿qué pasa en el en el caso de un slicer, en este caso normal, un segmentador de datos, en el cual el conjunto cubo, si os fijáis, lo tenemos que definir con el nombre del segmentador. Esto es muy fácil porque una vez lo tenemos creado, recordar que para crearlo es insertar segmentación de datos y al y al añadir este valor nos pondrá conexiones, pero también nos pondrá modelo de datos. Y aquí al seleccionar nos pondrán todos los campos que hay disponibles dentro del modelo.

[16:58] Seleccionamos el que queremos y el resultado es que tendremos aquí estos cuadros para filtrar que nos van de maravilla. Entonces, ¿cómo podemos hacer esto? Bueno, definimos el cubo y el cubo aquí en vez de hacer esta esta expresión MDX que va a buscar unos valores al modelo y tal, lo que hacemos es literalmente escribir el nombre que tiene el segmentador que hemos creado. Si ponemos sec, todos se llaman segmentación de datos y luego el nombre del campo.

[17:30] Seleccionamos. Sobre esto, puedo preguntarle cuántos cubos hay. ¿Cuántos cubos? cuántos elementos hay nos va a dar el número de elementos que están seleccionados. Si fijáis, aquí tengo tres, pero si yo añado otro, el resultado es que aquí me indica cuatro. Es decir, está recogiendo no los valores totales, no todos los tipos de evento, sino que me está yendo a buscar precisamente los valores que he seleccionado dentro de ese cuadro.

[18:01] ¿Y cómo los puedo luego mostrar? Igual que antes hacíamos que íbamos a aplicar la función BM rango cubo con una secuencia sobre el valor el el conjunto cubo que habíamos creado. Aquí no tenemos que ir al conjunto cubo, tenemos que ir otra vez al segmentador.

[18:24] Es decir, el segmentador es una pieza que de por si ya nos hace la función de conjunto cubo en la en cuanto a los elementos que se han seleccionado. Si yo aquí solo selecciono uno, formación, me sale uno. Si le pongo aquí dos o tres, pues tengo el resultado que me los va añadiendo en este resultado. Esto es muy esto es muy útil incluso para trabajar con el modelo de datos, con las funciones que hubo o incluso como algún una especie de apoyo de listas de apoyo que nos permitan integrar tanto los

[18:58] valores que tengo seleccionado dentro de un segmentador a otro tipo de funciones que no tengan que ver con las funciones cubo, pero voy a tener un array con los valores que he seleccionado de un segmentador y con las fechas es algo parecido. Aquí he creado este segmentador de fechas.

[19:17] Tienen otro nombre, se llaman, son parecidos, pero suele se llaman timeline. Empiezan como timeline, timeline y el nombre del campo que estoy filtrando. Y aquí la forma de pensar, digamos, sería la misma. Hago un conjunto cubo donde estoy poniendo el nombre del segmentador. Aquí busco el número de elementos.

[19:36] Aunque el segmentador esté filtrando por meses, el número de elementos final que estoy seleccionando es uno por día, que es lo que tiene la tabla calendario. Si yo aquí aumento y cojo otro mes, por ejemplo, veremos que aquí nos coge ya 92 días los que corresponden a estos 3 meses. Y si lo disminuyo a uno único, pues me lo baja a 30. Y una vez aquí tenemos esto, la forma de operar es idéntica, es decir, tenemos esta información, le hacemos una secuencia sobre el propio slicer,

[20:08] no sobre el conjunto de de no sobre el conjunto cubo y tengo los elementos que estoy seleccionando dentro del slicer. Es decir, si yo aquí de repente amplío, veremos que tendremos los datos correspondientes a los meses de marzo hasta septiembre. Okay.

[20:27] Y por supuesto, esto lo podemos y aplicarles las medidas, igual que estábamos aplicando antes a la parte de eh de los usuarios o de las personas que estaban eh realizando las horas o el número de días. Pues una vez hemos entendido el por qué tenemos unos conjuntos cubos, podemos iterar en ellos, podemos extraer los valores, vamos a darle un pequeño formato de report, que es simplemente el inicio de unas propuestas de cómo podéis utilizarlo. Si quieres practicar con los archivos que he utilizado en este vídeo,

[20:59] vete a influexcel.com, allí encontrarás los vídeos y cada vídeo tiene asociado un botón para poderte descargar el fichero que hemos utilizado. Así puedes aprender no solo viendo, sino también haciendo. Y si eso se queda corto, no te preocupes, porque además hay una comunidad de WhatsApp gratuita para que puedas comentar tus dudas, pedir ayuda y allí un montón de gente que nos gusta el Excel, estamos siempre dispuestos a ayudarte. Así que vente para la comunidad, descárgate el fichero y te lo

[21:25] recuerdo, dale like, suscríbete, canal, clic, clic, clic, clic, sin parar, sin. Vale, pues ahora hemos visto ya cómo crear un conjunto, cómo utilizar los segmentadores y lo que vamos a hacer ahora es cómo aplicarlo a un formato más tipo report, que no es un report especialmente complejo, pero sí que creo que es la base para que luego podáis desarrollar los que vosotros necesitéis.

[21:46] Recordar, vamos a utilizar la función valor cubo y valor cubo lo que necesita es varios contextos y una medida. y le vamos a generar dos contextos, filas y columnas. Aquí he creado este primer este primer cubo en el cual estoy yendo a la tabla calendario y cogiendo los periodos. Vamos a ver cómo es la tabla calendario.

[22:05] Aquí la tenemos. Pues los periodos es una composición que se hace entre año y mes separado con un guion. Okay. Vale. Y aquí lo que veremos, vamos a poner el primero. Lo que hago es el recuento del conjunto cubo. Y ahora voy a mostrarlos.

[22:20] Los voy a poner como columnas. Recordar que para hacer eso teníamos el miembro eh rango cubo. Le pongo la conexión punto y coma. ¿Qué expresión conjunto? La que tengo calculada aquí. ¿Y qué rango? Antes poníamos la función secuencia, ahora también secuencia. Pero como esta vez lo que quiero es que me lo ponga en la como cabeceras de columna, voy a dejar las filas en blanco y le voy a indicar que me genere tantas columnas como elementos tiene. Le paso este numerito de aquí, cierro aquí, cierro

[22:57] aquí y el resultado que tengo es estos 12 elementos aquí marcados, ¿vale? Y aquí quiero poner pues los nombres igual que habíamos calculado antes. Una de las cosas buenas que tiene estas funciones es que yo puedo hacer referencia si lo tengo calculado en otra parte del de Excel, irlo a buscar directamente como si fuese una función e una función a la cual hago referencia como matriz. Le doy aquí y ya me muestra los valores sin tener que volver a recalcular el valor cubo. Voy a traer

[23:27] también aquí para simplemente por comodidad lo el los elementos que también los tenía calculados y ya tendría una estructura que se parece más a un report. Vale, llegado en este punto yo lo que necesito es calcular el valor de una medida, por ejemplo, las horas, como venimos haciendo en los ejemplos, y generarle estos dos contextos para que me dé el resultado. ¿Cómo sería? Valor cubo. Abro paréntesis.

[23:52] este modelo y aquí le paso la primera expresión o el primer cubo que tengo que aplicarle, digamos, el primer filtro a la información, el primer contexto que va a generar sobre las medidas. Bueno, antes hemos dicho que una buena práctica era poner la medida de la primera, o sea, que vamos a seguir con eso. Le ponemos aquí también medidas, measures, eh, horas, la suma de horas. Luego el contexto, contexto uno es este. Contexto dos que le quiero poner es pues el nombre de la persona.

[24:22] Cierro. Y aquí tendría pues las horas que ha hecho cada uno de estos. yo la podría arrastrar o o podía tirar hacia arriba, hacia abajo, para que esta fórmula se se fuese adaptando, pero pero realmente si luego hay más empleados o estamos hablando de un periodo más corto o otro tipo de detalle de periodo, no se me iría ajustando. Entonces, como hemos visto que las funciones cubo también se llevan bien con las funciones matriciales, vamos a aplicar una función que es archivo make array que nos va a

[24:52] generar precisamente nos va a rellenar este cuadro que hemos generado con estas filas y estas columnas. ¿Cuántas cuántas filas quiero que tenga? Pues el número de elementos que tiene este conjunto. Le doy aquí. ¿Cuántas columnas? Pues el número de elementos que quiere que tiene o que o que tiene el conjunto en este caso de los periodos. Y sobre esto voy a montar la función lambda, fila y columna. Lo dejo con un guion bajo y el nombre de de fila o columna F o C. Y ahora es cuando voy a tener que

[25:26] sustituir dentro de esta función para que en esta combinación de valores donde eh la función va a ser 1 2 3 4 5 6 7 numérico hasta 15 y numérico hasta 12, que me utilice esos valores para ir a buscar el elemento que quiero que genere contexto para cada uno de los cruces de celda. ¿Vale? ¿Cómo hago esto?

[25:46] Aquí tengo las horas y aquí estaba utilizando pues el nombre del periodo. El nombre del periodo, ¿qué será ahora? Pues el nombre del periodo será índice de esta matriz de nueve. En vez de hacer referencia a ella como una celda, le pongo el hashtag. ¿Qué número de fila?

[26:08] Pues va a ser siempre la fila número uno. ¿Y qué columna? Ah, pues aquí la columna sí que va a ser la variable C que me está le estoy pasando a este lambda C. Okay. Y ahora nos llegaría el pasar el contexto de el nombre de persona. Pues un poco lo mismo. Índice C10. En este caso le vamos a poner el hashtag para que me lo tome como matriz.

[26:35] Y el número de fila, pues el número de fila directamente va a ser la variable número de fila. Entonces, ahora le puedo dar aquí, voy cerrando los paréntesis y ahora veo de golpe todos los cálculos que están en función pues del número de personas que tenía o el número de periodo, el cruce de la información. Como veis, muy ágil en este sentido. Además, como hemos visto, también podemos utilizar segmentadores. Yo puedo irme ahora a buscar el segmentador este, por ejemplo, que tenía aquí. Copio,

[27:08] me lo llevo aquí a mi report y como decíamos, la función valor cubo al final lo que está cogiendo es diferentes contextos, en este caso periodo y y empleado o persona, usuario, y está calculando una medida que le hemos indicado. Pero yo le puedo seguir añadiendo más contextos, es decir, me puedo ir aquí y decir, "Vale, ahora quiero, como hemos visto que los segmentadores también generan contextos, puedo ir a buscar este segmentador que tenía aquí."

[27:39] Okay. Y le doy a intro. Sí, vemos, ahora nos ha cambiado. ¿Por qué? Porque ahora nos está marcando solo los tipos de eventos que tengo yo marcados aquí, vacaciones, permiso de personal, formación. Por ejemplo, si yo le digo que me diga en blanco, que sería los días de trabajo o las horas de trabajo, me pone los las horas de trabajo. Si le digo que me diga las vacaciones, me pone las vacaciones. Si además quiero que además de vacaciones me añada baja médica y formación, pues aquí lo

[28:09] tendría. Aquí se me queda. A veces se queda así como que no no acaba de responder. Si os pasa, marcáis la celda y le volvéis a dar una y dos veces si hace falta. Y aquí estaría el resultado. Y con esto, si voy quitando, veremos que ahora quito vacaciones.

[28:25] Vacaciones, me quedo con vacaciones. Bueno, puedo ir haciendo todas las combinaciones que considere y voy a ir viendo el resultado de los valores. Es decir, estoy aplicando este segmentador al resultado de lo que tengo. Y una de las cosas buenas que tiene es que al final lo que tengo aquí son literalmente celdas que se están rellenando de una forma especial, que es yendo al modelo de datos, pero les puedo aplicar formato condicional, puedo generar estos valores de forma única, puedo hacer todas las

[28:51] combinaciones que quiera y me da una flexibilidad que las tablas dinámicas no me pueden aportar, pues porque están estructuradas de una forma más estricta y me y en ocasiones va a ser difícil operar con ellas. Además, también puedo incorporar a partir de aquí cálculos manuales, lo cual quiere decir que yo voy a poder operar con estas con estas celdas como quiera o puedo poner subtotales, bueno, puedo hacer un montón de cosas. Así que espero que os haya gustado. Realmente abre un mundo de posibilidades que sin

[29:24] utilizar estas funciones, pues bueno, no acaban de existir, ya que las funci las tablas dinámicas nos aportan mucho, pero también en algunos casos no nos dan la respuesta que queríamos en cuanto a flexibilidad y estructurar la información. tenemos un modelo de datos único, lo cual es un concepto que a nivel de integridad de los datos es muy es muy útil y luego sobre todo que en casos donde es imprescindible, como cuando tenemos que mezclar información que vienen de dos cubos o de dos de dos

[29:48] informaciones. En este caso solo hemos visto horas y días, pero imaginaos que también tenemos pues número de ventas o cualquier cosa y lo queremos mezclar a través de los usuarios, de los periodos, de lo que sea. El modelo de datos es lo que nos permite hacer todo eso con una rapidez y con una integridad que no es comparable hacerlo con funciones aisladas. Pues bueno, hasta aquí. Espero que os haya gustado y veremos más cosas de esto del cubo porque creo que es una cosa muy una parte muy interesante y muy

[30:12] desconocida. Hasta pronto. Me voy a ver un vídeo de Influ Excel. ¿De quién? De Influ Excel. [música]
