# Dicen que la IA ha ROTO Bitcoin. ESTO es lo que encontró de verdad

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=h8LrtVtz_0Q)
- **Canal**: Bitcoin con Jaime
- **Publicado**: 2026-12-01
- **Recopilado**: 2026-12-05
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 18:38

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Una inteligencia artificial acaba de publicar 541 páginas de matemáticas. Y antes de enseñarlas, su empresa avisó a 21 criptógrafos y al gobierno de Estados Unidos. Ha encontrado una grieta en el escudo contra los ordenadores cuánticos.

[00:16] ¿Llega hasta tus bitcoins? La respuesta no es la que estás leyendo en redes. Empecemos por lo que ha pasado. Anthropic, la empresa que hace Claude, ha subido a internet cuatro artículos científicos. No los ha escrito un equipo de matemáticos. Según la propia empresa, los descubrió un modelo interno de Claude, uno que todavía no ha salido al público. Y no son artículos cualquiera.

[00:42] Las demostraciones están escritas en un lenguaje que una máquina puede comprobar paso a paso. 132 teoremas principales revisados por un verificador automático. Eso sí, ningún matemático humano los ha revisado todavía de forma independiente.

[00:57] El tema es la criptografía de retículos. Suena raro, pero es justo la base de los nuevos candados digitales que gobiernos, bancos y empresas están instalando ahora mismo para protegerse del ordenador cuántico, el candado del futuro. Y lo que dicen los artículos es que ese candado tiene una debilidad, una debilidad teórica que necesitaría un ordenador cuántico gigantesco, pero una debilidad que nadie había visto antes.

[01:25] Por eso Anthropic no lo publicó sin más. Dos semanas antes se lo pasó a un grupo de 21 criptógrafos independientes y avisó al gobierno de Estados Unidos. Todo esto después de una semana en la que en redes corría un rumor, que la inteligencia artificial había roto la criptografía y que bitcoin podía irse a cero. Soy Jaime y en este canal explico bitcoin con datos, no con humo. Así que en este vídeo vas a entender desde cero cómo están protegidos tus bitcoins, qué es exactamente lo que ha encontrado la

[01:56] inteligencia artificial y cuál es el peligro de verdad, porque verlo lo hay, pero no es este. Para entenderlo, primero hay que saber qué protege tus bitcoins y no es una contraseña guardada en un servidor, es un número. Tu clave privada es un número elegido al azar con 78 cifras. Es tan grande que si cada persona del planeta probara 1000 millones de números por segundo desde el Big Bang, no habría hecho ni un rasguño a la lista. De esa clave privada sale tu clave pública y de

[02:31] la clave pública tu dirección, lo que tú le pasas a alguien para que te envíe bitcoins. Cada paso es fácil hacia adelante y prácticamente imposible hacia atrás. Piensa en mezclar pintura. Mezclar azul y amarillo para sacar verde es fácil. Separar el verde y volver a tener el azul exacto no se puede. Así funciona la criptografía de clave pública, una función que solo va en un sentido. Cuando envías bitcoins, firmas la transacción con tu clave privada.

[02:59] Todo el mundo puede comprobar que la firma es buena usando tu clave pública, pero nadie puede sacar tu clave privada de esa firma. Esa es toda la seguridad de Bitcoin y ahora vamos a ver por qué funciona. [música] Bitcoin usa una curva elíptica, la que se llama SECP256K1.

[03:22] Olvídate del nombre. Imagínala como un reloj gigante con un número enorme de posiciones. Empiezas en un punto fijo que todo el mundo conoce y saltas tantas veces como diga tu clave privada. Si tu clave es siete, das siete saltos. Si tu número tiene 78 cifras, das ese número de saltos. Y donde caes, esa es tu clave pública. Con un ordenador normal, dar todos esos saltos es instantáneo porque hay trucos para saltar de golpe, pero al revés no hay atajo. Si alguien ve dónde has caído, para saber cuántos saltos

[03:56] diste, tendría que probar uno por uno. ¿Cuánto tardaría? Un informe de Chaincode Labs lo calculó con el Capitán, uno de los superordenadores más potentes del mundo. Unos 10 elevado a 17 años, 100.000 billones de años, 7 millones de veces la edad del universo.

[04:15] Así que con ordenadores normales tus bitcoins están a salvo. El problema es que existe otro tipo de ordenador, uno que no prueba los saltos uno por uno. En 1994 un matemático llamado Peter Shor demostró algo que cambió la criptografía para siempre. Un ordenador cuántico lo bastante grande podría resolver el problema del reloj en un tiempo razonable. No porque pruebe más rápido, es que funciona distinto. Un ordenador cuántico puede poner todas las respuestas posibles en juego a la vez y

[04:51] hacer que se cancelen entre ellas hasta que solo destaque el patrón correcto. Y ese patrón te da la clave privada. Durante años eso fue teoría pura, pero los números se están acercando. En 2019 se calculaba que romper el cifrado RSA, el que protege buena parte de internet, necesitaba 20 millones de cúbits. En 2025 Google lo bajó a menos de 1 millón.

[05:15] Y en 2026 un equipo de Google publicó el cálculo para la curva de bitcoin, menos de 500.000 cúbits físicos. Y un dato que da escalofríos, unos 9 minutos desde que ve tu clave pública hasta que saca la privada. Los bloques de bitcoin salen de media cada 10. ¿Y dónde estamos hoy? El chip Willow de Google tiene 105 cúbits.

[05:38] Harían falta unos 5.000 como él. Y el récord público de romper una clave de curva elíptica con un ordenador cuántico es una clave de 15 bits. Bitcoin usa 256. Así que hoy no existe esa máquina. Pero ojo, porque hay un detalle que mucha gente no conoce. No todos los bitcoins tendrían el mismo riesgo el día que llegue.

[06:02] ¿Te ¿Te de la cadena? Clave privada, clave pública, dirección. Pues la dirección normal no muestra tu clave pública, muestra un resumen de ella, un hash. Y un ordenador cuántico no sabe deshacer un hash. El problema es cuando la clave pública ya está a la vista.

[06:20] Pasa en las direcciones más antiguas de Bitcoin, las de los primeros años que guardaban la clave pública directamente. Pasa cuando alguien reutiliza una dirección después de gastar desde ella y pasa en Taproot, que también la deja visible. ¿Cuántos bitcoins hay así?

[06:35] Según el informe de Project 11 de 2026, unos 6,9 millones, casi un tercio de todos los que existen. Casi 5 millones por direcciones reutilizadas, 1,7 millones en esas direcciones antiguas y unos 200.000 en Taproot. Y en esas direcciones antiguas hay un nombre propio. Se calcula que Satoshi Nakamoto minó alrededor de 1,1 millones de bitcoins en los primeros meses de la red. Nunca se han movido y sus claves públicas están ahí, a la vista de cualquiera. No todo el mundo cree que

[07:09] sea para tanto. Coindesk calculó que la mayor parte de esas monedas antiguas está repartida en más de 32.000 direcciones de unos 50 bitcoins cada una. Romperlas una por una llevaría mucho tiempo. Si quieres entender Bitcoin con datos y sin miedo, suscríbete a Bitcoin con Jaime porque ahora viene la parte que nadie te está contando, el escudo que se está preparando contra todo esto y la grieta que ha encontrado la inteligencia artificial.

[07:41] La solución que se ha buscado se llama criptografía postcuántica, candados matemáticos que ni siquiera un ordenador cuántico sepa abrir. En 2024 el Instituto de Estándares de Estados Unidos, el NIST, aprobó los tres primeros. Dos de esos tres se basan en lo mismo, retículos. Uno se llama Kyber para cifrar, otro Dilithium para firmar.

[08:03] El tercero, Sphinx, se basa en otra cosa, en funciones hash. Acuérdate de esto porque va a ser importante. Y qué es un retículo. Imagina una cuadrícula de puntos, como un papel milimetrado infinito. Te doy un punto que no está en la cuadrícula, un poco desplazado, y te pregunto, ¿cuál es el punto de la cuadrícula más cercano? En dos dimensiones lo ves a simple vista. Ahora pon la cuadrícula torcida y pásala a tres dimensiones y luego a 100. Kaiber, en su versión estándar, trabaja con 768

[08:36] dimensiones. Ahí encontrar el punto más cercano es como buscar una aguja en un pajar del tamaño del universo. Ni los ordenadores normales ni los cuánticos conocen un atajo. Pero hay una trampa. Una cuadrícula así, guardada entera, ocuparía muchísimo. Así que Kaiber y Dilithium usan cuadrículas con estructura, un patrón que se repite girando como un caleidoscopio. Guardas una pieza y el resto se obtiene girándola. Las claves quedan pequeñas y rápidas. Esa estructura siempre fue la

[09:07] duda de los criptógrafos. ¿Y si alguien encuentra la forma de aprovechar ese patrón para hacer trampa? Pues eso es exactamente lo que ha encontrado la inteligencia artificial. El artículo principal tiene 283 páginas y su título empieza con una palabra curiosa, galáctico. Describe un algoritmo cuántico que aprovecha precisamente esa estructura que se repite para encontrar el punto más cercano mucho más rápido de lo que se creía posible. ¿Por qué galáctico? En informática se llama así a un algoritmo

[09:41] que es más rápido en teoría, pero solo cuando el problema es tan enorme que nunca lo vas a usar en la práctica. Es como un atajo que solo ahorra tiempo si el viaje es más largo que la galaxia. Y aquí está la cifra. El grupo de 21 criptógrafos revisó el ataque contra la versión más ligera de Kaiber y de Dilithium. Su conclusión, ni con 2 elevado a 1000 operaciones cuánticas bastaría. Es un número con 302 cifras.

[10:08] Además, no mejora nada con ordenadores normales y no sirve contra los retículos sin estructura. De hecho, los otros tres artículos refuerzan la confianza en ellos. La propia Anthropic lo dice claro. Los resultados no tienen consecuencias prácticas para los sistemas de seguridad de hoy. Entonces, ¿por qué tanto revuelo? Porque en criptografía una grieta teórica es una señal. Anthropic dice que su confianza a largo plazo en estos retículos ha bajado y el grupo de criptógrafos escribe algo

[10:38] importante. Es razonable esperar que el ataque mejore. El criptógrafo Chris Peikert, de la Universidad de Michigan, lo resumió en la BBC. A corto plazo, ninguna preocupación. Pero piensa en lo que significa. Una inteligencia artificial ha encontrado algo que no habían visto los mejores especialistas del mundo.

[11:00] [música] Y esto no ha salido de la nada. Hace unos meses, Anthropic ya había contado que su modelo encontró un ataque contra otro candidato postcuántico, llamado Hawk, que dejaba su seguridad efectiva en la mitad. Le llevó unas 60 horas y unos 100.000 dólares de uso.

[11:16] Luego llegaron los rumores. El profesor Scott Aaronson, uno de los grandes de la computación cuántica, contó en su blog que modelos de Anthropic habrían demostrado una versión de la famosa hipótesis de Riemann. Todavía se está revisando. Y empezó a correr la voz de que algún laboratorio habría roto el cifrado RSA. Elon Musk dijo que se lo habían contado varias personas. El inversor Chamath Palihapitiya preguntó en público si bitcoin iba a acabar inevitablemente en cero. Y en una semana

[11:46] en la que bitcoin ya venía a decaer con fuerza, el miedo encontró gasolina. Sailor respondió que esa tesis se basa en una falacia lógica. Adam Back, el inventor de Hashcash, citado en el documento original de bitcoin, fue más directo. La inteligencia artificial no es magia. ¿Y qué había de verdad de romper el cifrado RSA? Ninguna prueba.

[12:08] ¿De romper la curva de bitcoin? Ninguna prueba. Lo único real era esto, un ataque teórico contra los retículos con estructura. Y algunos criptógrafos han criticado con dureza cómo se gestionó. Damian Stelle llegó a llamarlo irresponsable. ¿Y el precio? Bitcoin estaba en 57.800 dólares antes del anuncio. Unas horas después rondaba los 60.600.

[12:33] El mercado no vendió por miedo, hizo lo contrario. Vamos a lo importante. ¿Esto afecta a tus bitcoins? Directamente, no. Bitcoin no usa retículos, usa la curva elíptica que te he explicado. Rob Hamilton, que contribuye al código de Bitcoin, lo dijo sin rodeos, impacto cero. Pero un criptógrafo de Zcash, Dev Ojha, añadió la frase que de verdad importa. Las curvas elípticas caerán primero. El peligro para Bitcoin nunca fueron los retículos, es el ordenador cuántico contra su curva actual. Y para eso

[13:08] Bitcoin tiene que cambiar de firma algún día. Y aquí está la ironía. Una de las opciones para ese cambio era precisamente Dilithium, la firma de retículos con estructura. La propuesta que más se ha movido, el BIP 360, todavía no elige firma y pide estudiar a fondo los candidatos antes de usarlos.

[13:27] La otra vía son las firmas basadas en hash, las que solo dependen de algo que Bitcoin ya usa para minar, SHA-256. Blockstream lleva tiempo trabajando en una así y en 2026 ya hizo las primeras transacciones con firma postcuántica en su red Liquid. El problema de todas es el tamaño. Una firma de Bitcoin hoy ocupa 64 bytes, una de Dilithium 2.420, una de Sphinx casi 8.000. La de Blockstream baja a 324, pero a cambio tiene sus propias limitaciones. Por eso el hallazgo de la inteligencia

[14:03] artificial para Bitcoin casi es una buena noticia. Justin Drake, investigador de Ethereum, lo resumió en tres palabras, cree en los hashes. La grieta ha aparecido en el camino que Bitcoin no estaba tomando. Pero hay un dilema que la inteligencia artificial ha vuelto a poner sobre la mesa. ¿Qué hacemos con las monedas que nunca se van a mover? Las de Satoshi, las de gente que perdió sus claves, las de los primeros mineros. Jameson Lopp y otros cinco autores han propuesto el BIP

[14:35] 361. Primera fase, unos 3 años después de activarse ya no se podría enviar dinero a direcciones vulnerables. Segunda fase, a los 5 años las monedas que no hayan migrado quedarían congeladas. Para los defensores es la única forma de que nadie con un ordenador cuántico se quede con el millón de bitcoins de Satoshi y hunda el precio. Para los críticos es tocar lo más sagrado de Bitcoin, que nadie puede congelar tus monedas. Hay una vía intermedia llamada Hourglass. No congela nada, pero limita el ritmo. De

[15:09] esas direcciones antiguas solo podría salir un bitcoin por bloque, unos 144 al día. Si alguien las rompe al menos no podría vaciarlas de golpe. Y ahora te pregunto a ti, ¿tú congelarías las monedas de Satoshi para proteger a Bitcoin o dejarías que se las lleve quien tenga la primera máquina capaz? Te leo en los comentarios.

[15:32] La gran pregunta es cuándo y aquí nadie tiene la respuesta, pero sí hay datos. El Global Risk Institute preguntó a 26 expertos. Le dan entre un 28 y un 49% de probabilidad a que exista un ordenador cuántico capaz de romper estos candados en 10 años. Project Eleven pone su escenario central en 2033.

[15:55] Jameson Lopp habla de al menos una década. Justin Drake es el más alarmista. Cree que las curvas podrían caer ya en 2027 o 2028 y los gobiernos no esperan. El NIST ha puesto fecha. Las firmas de curva elíptica serán obsoletas después de 2030 y quedarán prohibidas después de 2035.

[16:16] Estados Unidos pide firmas postcuánticas en sus sistemas federales más importantes antes de que acabe 2031. Ethereum se ha marcado 2029 y en Bitcoin cambiar algo así necesita años de debate, un acuerdo casi unánime y que millones de personas muevan sus monedas.

[16:35] La carrera no es contra la máquina, es contra el reloj. Si quieres que te avise cuando esto se mueva, suscríbete a Bitcoin con Jaime y activa la campana. Cada vez que haya un paso de verdad te lo cuento con datos. [música] ¿Y tú qué puedes hacer? Primero, no reutilices direcciones. Si tu monedero te da una dirección nueva cada vez y nunca has gastado desde ella, tu clave pública sigue escondida detrás del hash, salvo en Taproot, que la deja a la vista. Segundo, no te dejes llevar por

[17:06] los titulares. Habrás leído que la inteligencia artificial había roto Bitcoin. No era verdad. Lo que había era un trabajo teórico serio con consecuencias para dentro de muchos años. Y tercero, vigila la migración. El día que Bitcoin tenga una firma postcuántica aprobada habrá que mover las monedas a direcciones nuevas y ese día quien esté informado irá por delante. Esto no es un consejo de inversión, es seguridad básica.

[17:35] [música] Te digo lo que pienso yo. Lo que ha pasado no pone en peligro tus bitcoins hoy, pero sí cambia algo. Hasta ahora pensábamos que el riesgo era solo de hardware. ¿Cuándo habrá una máquina lo bastante grande? Ahora sabemos que también es de matemáticas y que las matemáticas las puede estar haciendo una inteligencia artificial. Si una máquina ha encontrado una grieta que no habían visto los mejores criptógrafos del mundo, nadie puede prometer que encontrará la siguiente. Por eso los

[18:05] expertos piden lo mismo, tener varias opciones preparadas y poder cambiar rápido. Y Bitcoin, que tarda años en cambiar, debería empezar cuanto antes. La buena noticia es que el camino de Bitcoin, el de los hashes, ha salido reforzado. La mala es que el reloj del cuántico sigue corriendo y ese reloj no se para. Y tú, ¿crees que bitcoin llegará a tiempo o que el ordenador cuántico llegará antes? Te leo en los comentarios. Si te ha servido, suscríbete y nos vemos en el próximo vídeo. Soy Jaime.
