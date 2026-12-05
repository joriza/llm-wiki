# Offline-first vs local-first: dónde vive el dato y por qué importa

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=KevETd53nmc)
- **Canal**: Gentleman Programming
- **Publicado**: 2026-11-23
- **Recopilado**: 2026-12-05
- **Idioma**: es-419 (subtítulos manuales es-419 (manual), transcripción literal)
- **Duración**: 09:26

> Transcripción a partir de los subtítulos originales del vídeo, sin normalizar. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:00] Misma aplicación, mismo servidor, misma red horrible. Acá cada clic espera, acá no espera al servidor. ¿Y saben qué cambia? ¿Dónde vive el dato? Este vídeo tiene una integración paga con RxDB. Lo que opino es mío, igualmente, ya lo saben, ¿sí?

[00:22] Así que solamente les voy a mostrar dónde entra. Arranquemos por cómo hacemos casi todas las aplicaciones hoy. Quiero que te imagines un restaurante. Vos tenés un cliente, que es medio un chapelotis, ahí y pide una milanesa.

[00:34] Y Hermoso, antes de anotarla, se va hasta la cocina a preguntar si hay milanesa. Vuelve. Le pide ahora una gaseosa. Otra vez, se va a la cocina. Eso es una aplicación online first. Cada click es un viaje al servidor y vuelta.

[00:48] A esa ida y vuelta le decimos round trip. Y lo que tarda es lo que se llama la latencia. Podés tener 100, 200 milisegundos por viaje según dónde está el servidor. Y eso es con conexión. Y acá me vas a decir, pero Alan, yo tengo fibra, loco.

[01:04] Buenísimo, mirá, la fibra te da más ancho de banda. Pensalo como una bandeja más grande, ¿sí? Pero una bandeja más grande no corta el pasillo hasta la cocina. Mejora la conexión, puede ayudar a mejorar esta situación, pero claro, no elimina la distancia del servidor ni los saltos por la red.

[01:20] Y eso, por ejemplo, en el subte, en un tren o en el wifi de un evento, el pasillo directamente se corta. El problema no es solamente cuántos datos podés mandar, es tener que hacer el viaje para cada acción. Entonces, ¿qué hacemos los de frontend?

[01:36] En el approach clásico tenés lo que se llama una UI optimista. ¿Qué quiere decir esto? Que la interfaz muestra el cambio antes de que el servidor lo confirme. El mozo te dice, sale la milanice, sin preguntar. Pregunta. Y si en la cocina no hay, vuelve y te pide perdón.

[01:52] Dice, oh, lo siento mucho, la verdad que no lo sabía. Era la última cabrita que nos quedaba. La queríamos mucho. Y bueno, no pudimos hacerlo, señor. Mil disculpas. Eso es el rollback. Deshacer lo que ya mostraste. Funciona, pero si además vos querés sobrevivir sin red y cerrar la pestaña sin tener que perder ningún tipo de cambio, aparece un caché persistente, una cola de pendientes, reintentos y recuperaciones.

[02:17] Ya no estás cambiando solamente cómo se ve la interfaz. Estás resolviendo persistencia y sincronización. Y acá está el tema. Pusimos el dato, ¿bien? Que necesita la interfaz lejos, del otro lado del pasillo. LocalFirst lo da vuelta.

[02:31] El mozo ahora va a anotar en su comanda, en su mano, sin esperar a la cocina. La aplicación lee y escribe en una base local. Y los cambios viajan cuando pueden. Eso que viaja en segundo plano es el sync, la sincronización.

[02:44] Offline First pone el foco en funcionar sin internet. Local First pone la copia local en el centro del trabajo del usuario. Se superponen, no son mandos opuestos. Y el servidor sigue siendo un papel. Intercambiar cambios y coordinar las reglas que no podemos resolver solos en cada dispositivo.

[03:03] Bien, ¿y cómo se ponen de acuerdo justamente las comandas con la cocina? En el protocolo que usamos acá hay dos ideas. Primero, el checkpoint. Un marcador de hasta acá ya tengo. El mozo no le pide a la cocina toda la historia de restaurante.

[03:19] Le dice, pasame qué cambio hay desde la comanda 42. Segundo, cuando manda un cambio, manda también lo que él creía que había. En la mesa 4 había dos milanesas, pero ahora son tres. Si la cocina tiene lo mismo, se acepta.

[03:34] Si tiene otra cosa, hay un conflicto. Se parece como un merge de Git, ¿no? ¿Se entiende? No entendiste. Anda a estudiar. Y para no escribir todo eso a mano, en esta aplicación uso lo que se llama RXDB. RXDB es una base de datos, no SQL.

[03:50] Guarda documentos tipo JSON y puede correr adentro de otra aplicación en el navegador. Y trae también lo que es un motor de sincronización. Espectacular. Miren, una aplicación de comandos en Angular. Esta consulta está conectada a una signal, bien a una señal.

[04:04] Un valor que avisa cuando cambia. Y la pantalla se actualiza sola, como un pizarrón de salón. Ahora, apago el servidor. ¿Qué pasa? Sigo cargando pedidos sin esperarlo. Incluso recargo y siguen acá. Lo prendo y en la otra tablet aparecen solos.

[04:18] ¿Qué me ahorré? El motor que conserva el avance de la sincronización. Reintenta cuando vuelve la conexión y detecta conflictos. Eso a mano es muchísimo laburo. Y es justo el código que se rompe cuando menos lo esperás. Tu backend no tiene que ser una base especial de RxDB.

[04:37] de adaptar su protocolo para traer cambios, mandas cambios y avisas que hay novedades. Solo el backend, aparte que vos elijas, esa es la parte importante. Y ojo, las reglas de negocio y la persistencia del servidor siguen siendo tuyas. En el repo, yo se los voy a dejar exactamente qué es lo que utilizamos.

[04:54] El link de RxDB lo tienen acá abajo. Acá, no, ¿dónde estás mirando? En la descripción y en el comentario. O sea, chino. Pero a mí no me alcanza con que ande la demo bonita. Así que lo rompí a propósito. Apago el servidor y en las dos tablets toco la misma mesa.

[05:13] En una agrego sin sal, en la otra marco que pide la cuenta. Prendo el servidor y una de las dos ediciones no sobrevivió. ¿Bug? No necesariamente. En esta configuración el Conflict Handler, por defecto, conserva la versión del servidor cuando detecta un conflicto.

[05:30] No sabe que para nuestro negocio esos dos cambios se podrían combinar. Eso es lo que tenemos que decidir nosotros. Entonces, la decisión es tuya y está bien que lo sea, porque depende del negocio. Vos podés elegir una versión simple, pero los cambios de la otra pueden perderse.

[05:48] O hacer un merge propio. Acá, comparar con el estado anterior compartido. Una tablet cambió la nota, la otra cambió el estado de la cuenta y conservo ambos, porque está bien. ¿Por qué negocio lo permite? Repito la prueba y ahora sobreviven las dos ediciones.

[06:03] Si ambos cambian la misma nota, necesito otra regla más. Este ejemplo no adivina intenciones. También existen los CRDT, que permiten combinar operaciones con reglas bien definidas no resuelven automáticamente todos los conflictos del negocio.

[06:19] Por las dudas, CRDT significa Conflict Free Replicated Data Type a tu casa. O sea, que el tipo de datos replicados sin conflictos. Está pensado prácticamente bien es una estructura de datos que está hecho para cuando vos tenés varias copias que se van a modificar al mismo tiempo.

[06:38] Cada una por su lado y hasta sin conexión. ¿Se entiende ahora por dónde vamos? Y a juntarlas, lo que yo quiero es que justo terminen en el mismo estado. No necesitamos un servidor y tampoco tiene que haber un conflicto que tiene que resolver una persona.

[06:54] Con sincronización eventual, las copias pueden estar mirando estados distintos hasta que vuelven a comunicarse. Pensá, por ejemplo, en la última mesa libre del sábado a la noche con tu amigo copeteado arriba dando vueltas.

[07:07] Si dos mozos la reservan cada uno por su cuenta, vos tenés dos familias para una mesa. Un merge no crea otra mesa. Si vos querés garantizar que no se venda dos veces, esa confirmación necesita coordinación. Por ejemplo, con una operación atómica en el servidor.

[07:25] Vos podés preparar una reserva offline, pero no prometer que está confirmada. Lo mismo con stock y pagos. Separa lo que podés anotar de lo que tenés que garantizar. Aerolíneas que hacen overbooking. Y dos cosas que nadie te cuenta.

[07:39] Primero, el navegador puede borrar datos locales. Las condiciones dependen del navegador, del espacio disponible y de sus políticas de almacenamiento. Vos no tenés que confundir, persistir en el dispositivo con tener lo que es un backup, que está garantizado.

[07:55] El servidor puede respaldar lo que ya recibió. Lo que todavía no salió del dispositivo sigue ahí expuesto si esa copia se pierde. Y segundo, las migraciones. Si vos cambiás el esquema, cada dispositivo tiene que actualizar aparte su propia base.

[08:10] Y pueden convivir versiones distintas de la aplicación. Por eso RxDB está bueno, porque ofrece herramientas de migración, pero la compatibilidad y las reglas de transformación las tenés que diseñar vos. Bien, resumen. Más ancho de banda, directamente no elimina cada viaje al servidor.

[08:26] Local First cambia dónde trabaja tu aplicación. La comanda queda en la mano del mozo y los cambios viajan en segundo plano, sin seguir trabajando cuando se corta. El precio es que tenés que decidir qué pasa cuando dos versiones chocan.

[08:43] Proteger los datos que todavía no sincronizaron y distinguir qué operaciones requieren confirmación. Si lo querés probar El link de RxDB Está abajo En la descripción Y en el comentario Y les dejo el repo Que está De esta demo ¿Sí?

[08:58] Y la próxima vez Que veas un spinner Vos preguntate Eso tiene que esperar Al servidor realmente ¿Bien? Así que ya saben Gente hermosa en mi corazón Le van a dejar un buen comentario Al video Le van a dar un buen like De una buena suscribida Sobre todo Van a compartir Para llegar a muchísima más gente Y le van a avisar Hasta a su abuela Le van a decir ¡Abuela!

[09:14] Llegó el video del gentleman Muchas gracias Gente hermosa en mi corazón Nos vemos en la siguiente. ¡Chau!
