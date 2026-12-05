# ¿La IA rompió RSA? Lo que sabemos y lo que no

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=7q5Q2SVGZs0)
- **Canal**: Conciencia Artificial
- **Publicado**: 2026-11-29
- **Recopilado**: 2026-12-05
- **Idioma**: es (subtítulos automáticos es (auto), transcripción literal)
- **Duración**: 12:16

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:01] ¿La inteligencia artificial ya rompió la criptografía? Esta semana lo leíste en todos lados. Que un laboratorio de IA ya puede abrir el candado que protege tu banco y medio internet. Pero el científico al que todos citan dice otra cosa. [música] Scott Aaronson, uno de los mayores expertos en los límites de lo que una computadora puede calcular, lo aclaró en su blog. [música] Lo que viene, escribió, es un avance teórico y no pone en peligro inminente a ningún sistema en uso.

[00:32] ¿Entonces qué es rumor y qué es dato? [música] Hoy vas a ver qué pasó en realidad, cómo funciona ese candado explicado con un licuado y qué hacer si programas. Y al final, una señal pública que tú mismo puedes vigilar para saber si de verdad hay que preocuparse.

[00:49] [música] El rumor ya llevaba días rodando en redes, pero la semana que lo cambió todo empezó el lunes 23 de noviembre. Ese día Anthropic publicó una prueba matemática hecha por Claude de un problema abierto desde 1979. Horas después, OpenAI publicó la suya.

[01:11] Se llama VP contra VNP. Guarda ese nombre, ya verás por qué no rompe nada. Dos días después, Aaronson, profesor de la Universidad de Texas, escribió en su blog la frase que más se repitió esa semana. Estoy prácticamente seguro, por varias fuentes confiables, de que los laboratorios de IA tienen guardadas una o más bombas en criptografía. La segunda mitad se compartió mucho menos. [música] Que no sabía bien qué eran esas bombas y que no quería esparcir rumores sin verificar.

[01:44] Ya era tarde. Pasó lo del teléfono descompuesto. En cada vuelta la frase cambió hasta convertirse en la IA rompió RSA. El 27 Aaronson puso orden. Dijo tener información específica de una cosa. [música] Los laboratorios publicarán pronto un avance mayor en criptoanálisis teórico sin peligro inminente. De todo lo demás, dijo, solo ha oído rumores y, aun así, los toma en serio.

[02:13] Y el domingo 29 se volvió viral una página, la del CIRC, un grupo de 21 criptógrafos de primer nivel. [música] Un ingeniero de Antropic compartió el enlace sin más contexto y medio internet lo leyó como una confesión. Horas después aclaró que el grupo es independiente y que no era un anuncio.

[02:33] La primera declaración del grupo al grabar este vídeo sigue sin publicarse. Para saber qué está en juego, primero el candado. Cuando entras a tu banco, tu navegador tiene que mandar un secreto por un cable que cualquiera puede espiar. La solución de los años 70 parece magia. El banco te manda un candado abierto, tú cierras tu secreto con él y solo el banco tiene [música] la llave. Uno de los primeros candados de este tipo se llama RSA. Tiene casi 50 años y sigue en uso en medio internet.

[03:07] [música] ¿Y de qué está hecho ese candado? De una multiplicación. Piensa en un licuado. Metes fresa y plátano, aprietas un botón y en 10 segundos [música] está listo. Ahora haz lo contrario. Devuélveme la fresa y el plátano enteros. [música] Multiplicar dos números es hacer el licuado. Separarlos otra vez se llama factorizar.

[03:29] Mira, 61 por 53 da 3233. Eso lo haces en un papel, pero si solo te doy el 3233 y te pido los dos números, te toca probar uno por uno. Con las frutas sería imposible. Con los números solo es lentísimo. En RSA los dos números secretos son primos gigantes y su producto tiene 617 cifras. Ese producto es el candado. Los dos primos son la llave.

[04:01] Con el mejor método conocido a una computadora le tomaría muchísimo más que la edad del universo separar un número así. Pero nadie ha demostrado que no exista un atajo. RSA es una apuesta [música] que en casi 50 años nadie lo ha encontrado y ahora lo buscan matemáticos nuevos, las inteligencias artificiales que no se cansan.

[04:24] ¿Se podrá demostrar que ese atajo no existe? Esa duda es parte del problema más famoso de la computación, P contra NP. Piensa en un rompecabezas de 1000 piezas. [música] Armarlo te lleva una tarde. Revisar que está bien armado, un vistazo. Se llama P a los problemas que una computadora resuelve rápido y NP a los que al menos puede revisar rápido, como tu candado. Revisar que 61 por 53 da 3233 es un instante. Encontrar esos dos números, no. Y la pregunta que vale 1 millón de dólares es esta.

[05:02] ¿Todo lo que se revisa rápido también se puede resolver rápido? La mayoría de los expertos cree que no, pero nadie lo ha demostrado. VP contra VNP, lo que se demostró esta semana es el hermano menor de esa pregunta. Es la misma duda en un mundo más sencillo donde la máquina solo suma [música] y multiplica. Como practicar en la alberca antes de cruzar el mar. Y fíjate en la dirección. Romper un candado sería encontrar un atajo. Esto va al revés. Demuestra que en otro problema el atajo no existe. [música]

[05:36] Por eso no rompe nada. Ahora viene lo que casi nadie te cuenta. Supón que mañana alguien demuestra que P es distinto de NP. ¿Queda a salvo RSA? No, por dos razones. Primera, eso solo diría que existe al menos un problema sin atajo y nadie sabe si factorizar es uno de ellos. Es como demostrar que en la escuela hay un examen imposible. No dice que sea el el Segunda, [música] no basta con un caso difícil. Imagina una fábrica donde uno de cada 10 candados es de acero y los otros nueve,

[06:12] de cartón. [música] Esa fábrica no protege a nadie. En 1995 el científico Russell Impagliazzo lo explicó con cinco mundos posibles, [música] como cinco islas. En la primera, algorítmica, todo tiene atajo y ningún candado matemático resiste.

[06:29] [música] En las dos siguientes hay problemas difíciles, pero no sirven para fabricar candados. En la [música] cuarta, minicripto, dos personas pueden cifrar si ya comparten una llave, pero no existe el candado abierto. Solo en la quinta, criptomanía, existe ese candado.

[06:46] Es la isla en la que creemos vivir. Demostrar que P es distinto de NP solo tacha la primera. Quedan cuatro y nadie ha demostrado en cuál estamos. Ahora sí, lo que circula y lo que hay. Rumor. Un laboratorio ya factoriza las llaves de 2048 bits. Dato. No hay artículo ni código ni demostración pública. Lo que sí es público es el récord, un número de 896 bits factorizado en septiembre con ayuda de Clow y con el método de siempre. Y de 896 a 2048 la dificultad no crece en línea recta, se dispara.

[07:28] Rumor. Van a vaciar las carteras de bitcoin. [música] Dato. Bitcoin ni siquiera usa RSA. Firma con otra matemática, las curvas elípticas. [música] Y de que alguien haya roto esas curvas tampoco hay una sola prueba pública.

[07:44] Ahora lo que no sabemos. Son cuatro cosas. Primero, ¿qué tienen guardado los laboratorios? Aaronson cree que sería una suerte asombrosa que todos nuestros candados sobrevivieran sin un rasguño. [música] Segundo, si las pruebas de esta semana se sostienen. Las verificó un programa, pero ningún humano las ha revisado completas. Anthropic misma lo avisa. [música] Tercero, ¿hasta dónde llegan estas máquinas? En julio, Anthropic contó que Claude, trabajando con un investigador, encontró una

[08:15] debilidad en un candado nuevo, todavía sin uso. Tardó unas 60 [música] horas y ese candado llevaba 2 años de revisión humana. Estas máquinas ya hacen criptoanálisis de verdad. Por eso los candados nuevos deben revisarse a fondo.

[08:30] Cuarto, ¿quién se entera primero? Lo que estas máquinas encuentren nos afecta a todos y hoy solo lo saben las empresas que las tienen. ¿Y hay candados de repuesto? Sí, y es probable que ya los estés usando sin saberlo. Desde hace más de 30 años se sabe que una computadora cuántica grande abriría RSA como una ganzúa hecha a su medida.

[08:56] Esa máquina todavía no existe, pero en 2024 Estados Unidos publicó los primeros estándares de criptografía postcuántica, candados hechos con otra matemática que no depende de factorizar. [música] Hoy, según Cloudflare, casi tres de cada cuatro conexiones de personas a sus sitios ya usan uno de esos candados nuevos junto al clásico. Son dos candados distintos en la misma puerta.

[09:20] Para [música] entrar hay que romper los dos. ¿Por qué dos? Porque los nuevos son jóvenes. En 2022 uno de los candidatos cayó en cuestión de minutos en una computadora común. De ahí sale la idea más importante de este vídeo, la agilidad criptográfica.

[09:38] Es poder cambiar la cerradura sin tirar la puerta, [música] que cambiar de algoritmo sea un ajuste y no reescribir todo tu sistema. Vinod Vaikuntanathan, uno de los 21 criptógrafos, lo resumió así. Ten listos el plan B y el plan C antes de que se rompa el plan A.

[09:57] Si programas, esto es lo que sí puedes hacer hoy. Sin pánico. Uno, haz inventario. Anota en qué partes usas RSA o curvas elípticas, certificados, llaves de firmas, respaldos. Dos, actualiza. Las versiones recientes de Open SSL, de Open SSH y de los navegadores ya traen de fábrica el candado doble para el intercambio de llaves. Ojo, los certificados que prueban quién es cada sitio todavía usan los clásicos.

[10:31] [música] Tres, compruébalo. Un solo comando te dice si tu servidor ya lo está usando. [música] Cuatro, no dejes el algoritmo clavado en el código, que sea una opción que puedas cambiar. Cinco, empieza por lo que debe seguir secreto en 10 años.

[10:47] Alguien puede guardar hoy tus datos cifrados y abrirlos [música] después. Y seis, lo que no debes hacer. No inventes tu propia criptografía ni compres nada que se anuncie como a prueba de IA. [música] Nada de esto es urgente por el rumor. Era importante desde antes.

[11:05] Te prometí una señal. Existen unos números de reto públicos desde hace más de 20 años. Los más grandes siguen sin factorse. Lance Fortnow, otro experto, los llama los canarios de la mina, como el que llevaban los mineros para saber si había gas. Si de pronto cae uno de 1536 bits o más, un salto enorme desde el récord, esa sí es la alarma. Mientras tanto, vigila tres cosas, la declaración de los criptógrafos, [música] el avance que anunció Aaronson y cualquier resultado que llegue con

[11:38] artículo y con código. Así [música] que no, hasta hoy nadie ha demostrado que la IA rompió la criptografía. [música] El canario sigue cantando, pero ningún candado dura para siempre y conviene tener otro listo. Y te dejo una pregunta. Imagina que un laboratorio descubre cómo abrir un candado que usa medio internet. ¿Debe publicarlo de inmediato o avisar primero, en secreto, a quienes pueden arreglarlo? Te leo en los comentarios. Y si quieres seguir esta historia con datos, sin miedo y sin humo, suscríbete.
