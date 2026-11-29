# Unstructured vs Docling vs LlamaParse: comparativa real para procesar documentos con IA

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=N2vUe7LCRXs)
- **Canal**: Aritz Jaber
- **Publicado**: 2025-10-24
- **Recopilado**: 2026-11-29
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 13:01

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:01] ¿Alguna vez has intentado extraer texto de un PDF y el resultado ha sido caos? Saltos de línea por todos lados, tablas deformes o que dejan de existir y un resultado prácticamente imposible de utilizar para un LLM. Hoy te voy a enseñar tres librerías que están cambiando esto, Unstructured, Docling y Llamaparse.

[00:21] Vamos a ver qué hacen, cómo funcionan y cuál elegir según tu caso. Cuando trabajas con IA, ya sea para construir RAGs o chatbots empresariales, el parsing de documentos es el primer paso crítico. Si el modelo no entiende bien el contenido del PDF, todo lo que hacemos después pierde precisión.

[00:40] Y ahí es donde entran estas tres librerías. Empezamos por Unstructured, que es probablemente la más madura y la más conocida y también la más simple. Unstructured tiene dos eh modalidades, tiene tanto, bueno, de hecho tiene tres, pero vamos a dividirla en dos principales.

[00:59] Eh un servicio en la nube, una API de pago, evidentemente, y tiene también una versión gratuita, que es la que podemos nosotros instalar eh ya sea como un paquete de pip install, como vamos a ver aquí. Eh como un paquete de pip install normal o como un contenedor Docker, ¿vale?

[01:22] Tenemos estas tres opciones, dos de ellas gratuitas, una de pago. Bueno, vamos a probar a hacer un pequeño programa de Python con Unstructured. En este caso vamos a hacerlo con el con el método de pip install, ¿vale? Porque no no me apetece montar un Docker para esto.

[01:42] Entonces, tengo ya el entorno creado. Vamos a hacer el pip install y vamos a utilizar dos imágenes de ejemplo para comparar, ¿vale? Una sería esto, que es básicamente un albarán de un de un envío, y esto es pues un PDF aleatorio que he encontrado por por Google sobre cómo convertir imágenes a PDF.

[02:04] He elegido este PDF porque, bueno, tiene un poco de todo, tiene tiene fotos, tiene títulos, tiene logos. Eh, y luego la foto esta también, pues, porque tiene tablas. Entonces, con esto vamos a poder ver un poco eh, las capacidades que tienen estas librerías.

[02:26] Bueno, vamos a hacer aquí un copia pega de esto. Vamos a crear aquí un structure example.py. Copiamos. Ejemplo.pdf. Bueno, vamos a especificar el lenguaje porque nos ha salido un Vamos a especificar el lenguaje. Vamos a ponerlo en es español o es inglés este.

[02:56] Es español, ¿vale? Aquí he visto que se puede convertir a JSON. A ver. A ver si esto es verdad. Vale, sí que existe. Vamos a ver si existe to markdown. To md, eso es. Elements to md, vale. Y vamos a hacer un open. Uy. Vamos a poner ejemplo un structure.md.

[03:36] Vale, vamos a fiarnos y ejecutamos. Vale, tenemos aquí el markdown. Y, pues, bueno, como podéis ver, es bastante bastante poco texto, ¿no? Quiero decir, es sube PDF de seis páginas. [resoplido] Pero bueno, vamos a mirarlo, vamos a visualizarlo un poquito. Vale, pues este sería el resultado obtenido con un structured. Ahora vamos a probar con la imagen.

[04:03] Eh, voy a voy a cambiarle ejemplo. Unstructured, voy a poner voy a poner PDF. Y ahora vamos a hacerlo con eh foto. .jpg Vale, ahora vamos a hacerlo con la foto. Ejecutamos. Este sería el resultado con un structured que, bueno, no tiene muy buena pinta, ¿verdad? Mmm, y efectivamente esto es un un asco, básicamente.

[04:40] Algo muy bueno de un structured, como podéis ver, es que soporta un buen puñado de diferentes tipos de archivos. Eh, cabe destacar que de aquí los archivos de vídeo y de audio únicamente estarían disponibles en la versión de pago, en la versión de API.

[04:57] Entonces, por ejemplo, en el MP4 no estaría accesible desde la versión local, ni en Docker, ni con pip install. Lo malo que tiene un structured es que para PDFs grandes puede ser un poco lento y que de entre las tres opciones es el que devuelve un resultado de peor calidad.

[05:20] Aún así, va a tener mejor calidad que si simplemente haces tú un extractor de texto de PDFs eh a mano. Ahora vamos a seguir con Docling, que es una alternativa impulsada por la comunidad de Hacking Face y lo que la diferencia que tiene, la principal diferencia que tiene es que aquí sí que aprovecha los modelos multimodales para entender mejor la estructura del documento.

[05:47] Bueno, como podemos ver, Doclin también soporta bastantes tipos diferentes de archivos. También soporta audio de forma nativa, digamos, sin sin tener que pagar la API externa, el SAS. Y bueno, al final, eh como digo, la ventaja de Doclin es que tiene visión, es decir, em ah, entiende ampliamente el las la estructura que hay en el PDF o en la imagen, no solamente los textos.

[06:19] Y bueno, como podemos ver aquí, incluso fórmulas, código de programación. Y también interpreta bien en qué orden, o bueno, la jerarquía de los textos, en qué orden se leen los textos. Permite exportar a Markdown, a HTML, Doc Tags, eh JSON.

[06:42] Entonces, es una solución bastante más rica, pero evidentemente también es más pesada. Vale, ahora vamos con Doclin. Vamos a hacer un poco lo mismo, vamos a hacer pip install. Vamos a hacer eh Doclin ejemplo.py. Copia, uy, soy tonto. Aquí.

[07:04] Pip install Doclin. Vale, y ahora vamos básicamente a hacer un copia pega del código de ejemplo. Vamos a cambiar esto por ejemplo.pdf. Y aquí, en este caso, directamente ya lo exporta a Markdown, así que ejecutamos. Vale, lo único que vamos a cambiar es, pues, para guardarlo en en en un Markdown, igual que hemos hecho antes.

[07:33] Y ya lo tendríamos aquí, en PDF ejemplo Doclin. Vamos a abrirlo en el Markdown preview. Vale. Aquí parece que ha extraído más texto y sí que ha extraído los textos de Parece que ha extraído más texto. Y luego tiene una cosa que aquí no se ve, no se está viendo aquí, pero si os fijáis, em, como que le explica al LLM que en este en esta parte hay una imagen.

[08:17] Vale, vamos a ver el resultado foto ejemplo Docling. En este caso parece que por lo menos los textos sí que tienen sentido. Vamos a volver al live preview. Vale. El E- efectivamente se ha dado cuenta de que hay una tabla y ha creado una tabla.

[08:39] Eh, la tabla es un poco y no sé por qué ha puesto como tantas, es que ha puesto como un montón de líneas en la tabla, no sé por qué, pero bueno. Pero por lo menos sí que ha extraído eh los textos más o menos bien. Otra cosa a tener en cuenta sobre Docling es que todavía está madurando mucho y está evolucionando mucho, por lo que su API va a cambiar. Entonces, eh si implementas ahora Docling, ten en cuenta que tendrías o deberías de estar atento a posibles cambios que haga en los próximos meses. Y finalmente

[09:17] llama parse, que es el parser de llama index. En este caso el enfoque es diferente y es que en lugar de basarse únicamente en heurística o visión, también utiliza un LLM para reconstruir el contenido del la estructura del del documento, pero con comprensión semántica.

[09:36] Bueno, aquí estaría la web llama index, de llama parse. Y pues como podemos ver un poco ya lo que os he comentado, esa capacidad de definir la estructura del del documento. Em. Bueno, que sirve para diferentes tipos de documentos.

[09:57] Y la verdad es que lo empiezan, lo utilizan perdón, empresas bastante tochas, lo utiliza pues. Ahí vemos empresas [resoplido] tochísimas como pueden ser Michelin, Pepsi, Salesforce. He visto también Intel antes si no recuerdo mal.

[10:13] Entonces, realmente es la solución más potente. Pero en esta ocasión no hay versión gratuita, únicamente hay versión de pago. Vale, ahora vamos con llama cloud, en este caso bueno, eh, para que veáis va a ser un poco más complejo porque hay que crearse una piqui, vamos a crearla.

[10:33] Eh, generate. Test. Vale, copiamos. Eh, parse from, no, from file no, vamos a hacer mejor un. Un código, eh, voy a voy a quitar los await porque no me interesan. Vale, y vamos a convertirlo en markdown, lo queremos en markdown.

[11:04] Vale, un momento porque antes de de seguir. He encontrado que claro, no hemos configurado el. El multimodal digamos, entonces voy a probar con esto. Este copia pega. Foto ejemplo llama. Vamos a abrirlo aquí. Vale, ahora sí.

[11:29] Es. Es una brutalidad, o sea ya cuando le metes el O sea, digamos el punto fuerte de llama, de llama parse, es cuando ya le metes un LLM de visión y un LLM que reestructura ya, digamos, con con una comprensión real del documento.

[11:48] Y el resultado, pues, está muy guapo. Así que, bueno, una vez visto la comparativa de los resultados, em al final si lo que quieres es eh algo rápido y sencillo, pues una estructura es la mejor opción, es de fácil integración, es el más ligero, aunque tampoco es ligero, pero, bueno, de la comparado con Doclin, pues, es un poquito más ligero, es un poquito más rápido que el Doclin también, pero, evidentemente, pues, los resultados son peores.

[12:20] Si quieres buenos resultados y no quieres pagar, pues, la mejor opción sería Doclin. Y ya si lo que quieres es eh la mejor calidad posible, independientemente del coste, aquí habría que ir, sin duda, con llama parse. Al final no se trata de cuál de las tres opciones es mejor en general, sino de cuál se adapta mejor a tu caso o al de tu cliente. Y eso ha sido todo por hoy. Así que, bueno, si quieres más contenido, más herramientas de IA, eh suscríbete y muchas gracias por ver

[12:59] el vídeo, espero que te haya servido de algo.
