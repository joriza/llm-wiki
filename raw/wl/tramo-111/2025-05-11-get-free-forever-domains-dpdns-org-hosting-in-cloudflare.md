# Get Free Forever Domains (dpdns.org) & Hosting in Cloudflare

- **Fuente**: [Vídeo en YouTube](https://www.youtube.com/watch?v=7kfsTsTKYBs)
- **Canal**: NetSec
- **Publicado**: 2025-05-10
- **Recopilado**: 2026-11-29
- **Idioma**: es-US (subtítulos automáticos es-US (auto), transcripción literal)
- **Duración**: 12:23

> Transcripción a partir de los subtítulos automáticos del vídeo, sin normalizar; puede contener errores de reconocimiento. Las marcas de tiempo indican el inicio aproximado de cada bloque.

---

[00:13] Hola a todos. Bienvenidos de nuevo al canal de YouTube de Johnny's Nsac. En el video de hoy, les voy a mostrar esta plataforma de dominios gratuitos Digital Plat, que puede darles algunos dominios gratis. Anteriormente en mi canal, hice un par de videos hablando sobre dominios gratuitos como eu.org, cloud DNS y us.kg. Especialmente sobre us.kg, ya que este dominio ha sido mal utilizado por criminales. A principios de este año, la empresa detrás de us.kg decidió detener el registro de

[00:55] cuentas nuevas para este dominio y se implementarán nuevos sistemas KYC para validar los registros. Muy brevemente, ahora la empresa Digital Plat detrás de US.KG nos trae una nueva plataforma, digitalplat.org es la empresa detrás de US.KG. Como pueden ver en su lista de proyectos, US.KG e IC son uno de sus proyectos. El nic.us.kg apunta a la nueva plataforma de dominios gratuitos de Digital Plat: domain.digitalplat.org . Todavía ofrece US.KG, este dominio corto para registro, pero requiere

[01:43] verificación KYC y además hay una tarifa de $ 2 dólares. Pero al mismo tiempo, hay otros dominios disponibles para registro que también son gratuitos. La parte más importante es que también permite alojarlos en el DNS gratuito de Cloudflare, ese tipo de proveedores de servicios DNS de terceros. En este video, les mostraré el proceso de registro y también cómo se puede alojar e integrar con Cloudflare. Ahora, entremos en materia.

[02:23] Para registrar un nuevo nombre de dominio en el sitio web digitalplatform.net, solo necesitan visitar domain.digitalplat.org y verán el botón para registrar un nuevo dominio. Hagan clic en él. Si no han registrado un dominio antes, tendrán que completar el proceso de registro.

[02:46] Así que, comencemos con eso. Voy a usar esto como mi nombre de usuario. Voy a usar mi correo electrónico de Yahoo. Deben ingresar su número de teléfono y dirección. Una vez que llenen toda la información, pueden comenzar el registro. Se les ha enviado un correo electrónico de verificación . En un minuto deberían recibir este correo. Copiemos el enlace de verificación. Una vez verificado, verán este mensaje: registro exitoso.

[03:30] Puede que el enlace de volver no funcione. Entonces, lo que pueden hacer es ingresar directamente a dash.domain.digital-plata.org. Ahora pueden usar su dirección de correo electrónico para iniciar sesión. Perfecto. Así es como pueden obtener su cuenta debido al mal uso anterior de US.KG. Por eso les piden que hagan esta verificación. El método KYC. Podemos usar GitHub OAuth para verificar su identidad de desarrollador a través del inicio de sesión con GitHub.

[04:11] Asumiendo que ya tienen una cuenta de GitHub, pueden iniciar sesión con ella . Yo tengo una. Ahora pueden autorizar a Edward Lab. Perfecto. Verificación de GitHub completada. Ya pueden iniciar sesión directamente en el panel de control. Ese es el proceso para obtener una cuenta gratuita en la plataforma Digital Ocean. Después de iniciar sesión en el panel, verás algunos avisos. Todo el sistema está operativo . xx.kg, este dominio es un nuevo dominio disponible. Hay dos dominios

[04:55] nuevos. Uno es xx.kg. Las primeras 2,000 suscripciones no requieren verificación KYC. Pero, el 4.qzz.io es 100%gratuito para registrarse siempre. Básicamente, no necesita KYC. Sin embargo, tiene algunos inconvenientes. No admite la devolución de llamadas de forma gratuita. El segundo aviso es sobre el espacio para dominios. Por defecto, solo puedes tener un dominio gratuito, es decir, el máximo permitido. Pero, si le diste una estrella a este proyecto de GitHub, como yo hice. Entonces debes

[05:37] verificarlo después de dar la estrella . Después de eso, solo actualiza la página. Obtendrás un máximo de dos dominios permitidos. Por eso, recomiendo encarecidamente que lo hagas . El siguiente paso es, por supuesto, realizar el registro del dominio. Hay bastante documentación por leer. TOS, privacidad, AUP. Pero para nosotros, solo queremos un dominio. Así que voy a usar mi john.tech para registrar el dominio. Hay bastantes cuatro dominios disponibles en US.KG. Dominio US.KG

[06:14] ahora. Hay información especial aquí. US.KG requiere $ 2 USD por una clave única. Básicamente, si quieres obtener este dominio US.KG, debes pagar $ 2 debido a casos de abuso con este dominio US.KG. Así que intentaremos obtener otros dominios en ese caso.

[06:40] q.q.io, access.kg y el US.KG. Esos dos podrían ser una opción, pero probaremos Cloudflare para DPDNS, que siempre es bueno. Así que vamos a usar ese. Bueno, está disponible. Necesitamos obtener el servidor de nombres aquí. Intentemos iniciar sesión en Cloudflare y ver si podemos agregar el dominio. Ya tengo algunos dominios aquí. Tengo uno, dpdns.org.

[07:18] Vamos a añadir un dominio nuevo. Esos dos dominios nuevos no son compatibles con Cloudflare. Así que intentaré poner johnasag.xyz y hugh.z.io. Obtendremos al menos: asegúrate de proporcionar un dominio raíz y no subdominios. Pero, si queremos poner el eso funcionará. Continuar. Esta es la herramienta DNS que funciona bien. Así que podemos seleccionar nuestro plan.

[07:56] Hay un par de planes, pero el plan gratuito es más que suficiente para nosotros. Así que vamos a seleccionar este plan gratuito. Como todavía estamos registrando este nuevo dominio, no hemos puesto nuestros servidores de nombres. No tenemos ningún registro aquí. Así que podemos continuar con la activación. No tenemos ningún registro DNS. Está bien. Um, aquí está lo que necesitábamos.

[08:21] Necesitamos un servidor de nombres para poner en el panel de Digital Ocean. Esos dos registros de servidores de nombres deben guardarse con su dominio en Digital Ocean. Entonces, ahora podemos registrar eso. Registro exitoso . Podemos ir a mis dominios. Podemos cambiarlo por los servidores de nombres . Pero para esos registros DNS, necesitamos un proveedor de servicios DNS como Cloudflare para gestionarlos.

[09:07] Es por eso que intentamos agregar este nombre de dominio en Cloudflare aquí. Así que estamos en el último paso para activar este nombre de dominio en Cloudflare. El primer paso está hecho. Ya tiene este dominio registrado. Y no hicimos nada en DNSSEC. Está desactivado por defecto. Y ya agregamos esos dos servidores de nombres de Cloudflare a este dominio. Entonces, ¿ qué podemos hacer? Podemos verificar el servidor de nombres ahora. Puede tomar un tiempo, un par de minutos según mi experiencia anterior. En este

[09:48] momento, porque Cloudflare todavía está verificando esos dos servidores de nombres. Así que muestra una notificación aquí, servidores de nombres no válidos. Toma un par de minutos según la nota aquí, 24 horas, pero generalmente es mucho más rápido en la mayoría de los casos. Para mí, un par de minutos. Así que voy a refrescar esta página para ver qué sucede. Funciona, se activó. En este caso, eso significa que podemos agregar registros DNS como www. Podemos poner esa dirección IPv4 y luego agregar

[10:31] este registro, y también podemos habilitar el proxy para nuestro sitio web porque Cloudflare es una CDN. Ellos proporcionan un proxy para su contenido . Esa es una de las funciones interesantes que querría para su sitio web. Aparte de eso, Cloudflare puede proporcionar enrutamiento de correo electrónico, certificado SSL gratuito y WAF, DDoS, protección de API, protección contra bots, protección de páginas y todo tipo de funciones de seguridad. También proporciona optimización para el tráfico de red,

[11:13] haciendo que su sitio web o aplicación web sea más rápido. Por supuesto, tiene servicio de caché, servicio de caché básico. También puede crear reglas de página para su sitio web. Hay muchas cosas que puede usar de forma gratuita. Es por eso que siempre me gusta agregar mis dominios a Cloudflare. Comparado con otros proveedores de servicios de dominio, Cloudflare es hasta ahora el mejor que ofrece esos servicios gratuitos. Eso es prácticamente todo lo que quería presentar en este video. Espero que les

[11:54] guste. Si lo haces, dale un pulgar arriba y suscríbete a mi canal si aún no lo has hecho. Gracias por ver el video. Nos vemos en mi próximo video.
