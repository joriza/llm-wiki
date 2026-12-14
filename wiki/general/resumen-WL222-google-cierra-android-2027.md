# WL-222 · Google cierra Android en 2027 (y nadie lo va a parar)
![Thumbnail](https://i.ytimg.com/vi/NLxyj4uwksA/hqdefault.jpg)

- **Fuente original**: `raw/general/2026-10-15-google-cierra-android-en-2027-y-nadie-lo-va-a-parar.md`
- **Video**: [Google cierra Android en 2027 (y nadie lo va a parar)](https://www.youtube.com/watch?v=NLxyj4uwksA)
- **Canal**: PepoTech
- **Publicado**: 2026-10-15 · **Duración**: 18+ min · **Ingesta**: 2026-11-15 (tramo 31, formato dominio pendiente de consolidación)
- **Marco**: ensayo técnico-opinión de creador con app propia afectada (Pepomote, en GitHub); hechos citados (fechas, multas, sentencias) verificables en prensa oficial; tesis y encuadre («control de masas») son opinión del autor; patrocinio Incogni excluido de la síntesis.

## Qué trata

Análisis de la verificación de desarrolladores de Android: desde el 30 de septiembre de 2026, en Brasil, Indonesia, Singapur y Tailandia, las tiendas (Google Play y las de Samsung, Xiaomi, Oppo, Vivo, Honor, Transsion) solo instalan apps de desarrolladores identificados ante Google (DNI + 25 USD); Google planea extenderlo a todo el mundo en 2027, incluyendo APKs externas y tiendas alternativas. Tesis del autor: nadie con poder para frenarlo tiene incentivo para hacerlo; la última puerta sin portero (custom ROMs) también se está cerrando.

## Puntos clave

- **La medida**: el «flujo avanzado» permite instalar una app no registrada tras activar opciones de desarrollador, esperar 24 h y confirmar con huella — esperar un día para instalar en «tu» móvil; el portero lo pone Google en un aparato que pagó el usuario. Cifra de Google: ~90× más malware fuera de la Play Store (sin explicar metodología); el malware existe (Toxic Panda ~1.000 móviles en España; RemControl via páginas que imitan Google Play), pero la solución identifica al editor, no desinfecta el ecosistema.
- **La ironía histórica**: Android ganó por lo abierto — primer tweet de Andy Rubin (oct 2010) como réplica a Jobs («abierto vs cerrado es cortina de humo»): cinco comandos para compilar el código. En el juicio Oracle (2012), Schmidt explicó que la apertura era estrategia contra Microsoft para asegurar el buscador de serie; la CE lo resumió en 2018: «Google usó Android como vehículo para afianzar el dominio de su buscador». Desde entonces, cierre progresivo: código de Android 3.0 retrasado (2011), traslado del código a servidores privados tras el hack de kernel.org, veto al AliOS de Acer (2012), Play Services cerrado (2012), abandono de las apps AOSP, contratos «todo o nada» a fabricantes, multa CE de 4.342 M€ (2018) y licencias de hasta 40 USD/móvil, y en 2025 Android pasa a desarrollarse en privado (código solo al terminar, 2 releases/año, primer boletín sin parches AOSP desde 2015).
- **Quién podría frenarlo y por qué no**: los 6 fabricantes metieron sus tiendas en el sistema (incentivo: no salir en noticias por un troyano «de la tienda sin portero»); Pixel cobra el desbloqueo (pierde la IA de serie) y el Pixel 10 impide downgrades; los jueces (caso Epic: tiendas rivales dentro de Play desde jul 2026, trabas ordenadas quitar en agosto) obligan a abrir la **tienda** pero no la **puerta** — la verificación aplica igual a apps de cualquier tienda; Bruselas acepta; los gobiernos (patronal bancaria brasileña Febraban, ministerios digitales de Indonesia/Tailandia, agencia de ciberseguridad de Singapur) apoyan: una lista con DNI de desarrolladores es un regalo contra las estafas; la cartera de identidad digital de la UE exige el sello Play Integrity (Alemania el nivel máximo; Italia lo usa en iOS; Suiza rechazó).
- **El riesgo de censura**: precedentes Apple/Google 2025 (retirada de Ice Block y Red Dot, apps de aviso de agentes de inmigración, tras presión de la fiscal general de EE. UU.); fuera de App Store ya no se pueden reinstalar en iPhone fuera de Europa; en Android, con el portero, pasa a depender de que Google no borre al desarrollador de la lista; la EFF avisó (nov 2025) de que este control «es un camino cada vez más ancho hacia la censura». Redefinición de «abierto»: en 2010 era compilar el código tú mismo; en 2026 es instalar lo que quieras «siempre que Apple o Google sepan quién lo ha hecho».
- **La salida residual**: ROMs sin certificación de Google (LineageOS — desactivará el verificador si llega por servicios de Google—, GrapheneOS) y móviles Linux (aún no listos); pero requieren bootloader desbloqueable, que los fabricantes cierran cada vez más. Truco práctico: comprobar en ajustes → opciones de desarrollador → «desbloqueo OEM»; si se puede activar, «todavía tienes salida».

## Observaciones de triage

- Fuente de primera mano parcial: el autor es desarrollador afectado (Pepomote, fuera de la Play Store) y experto en ROMs del propio canal; los hechos fechables (multa CE 2018, sentencia Epic, boletines AOSP, anuncios de Google de mar/sep 2026) son verificables; las interpretaciones («control de masas», «nadie lo va a parar») son opinión editorial señalada como tal.
- Cifra «99 % de apps ya registradas» citada de Google sin fuente independiente; predicción de 2027 global es el plan anunciado por Google, no hecho consumado.
- Cruces previstos: WL-150 (tecnología/privacidad), WL-174 (Winux 11 LTSC — alternativas de escritorio), WL-113 (herramienta cloud), WL-172/WL-173 (ecosistemas cerrados), concepto candidato «verificación de desarrolladores como puerta de censura». Canal PepoTech queda en texto plano (consolidación T40, 2026-11-15: una sola fuente en el conjunto, bajo el umbral ≥2 — precedente lint).
- Dominio previsto: general (tecnología/privacidad) — consolidación diferida, S4: no se crean dominios nuevos.


## Ver también

- [[agentes-de-codigo]]
- [[seguridad-fuera-del-modelo]]
