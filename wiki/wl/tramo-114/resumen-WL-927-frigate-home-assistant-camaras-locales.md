# WL-927 — Frigate + Home Assistant: cámaras locales sin nubes y suscripciones (Home Assistant y Domótica Fácil)
![Thumbnail](https://i.ytimg.com/vi/n2IySV8mBKQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-06-25-frigate-home-assistant-camaras-locales-sin-nubes-y-suscripciones.md (YouTube n2IySV8mBKQ, canal Home Assistant y Domótica Fácil, 2026-06-25, es-ES con subs manuales es-ES, 17:13).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto self-hosting/** — guía de cámaras de seguridad 100% locales con Frigate + Home Assistant.

## Qué es

Guía de compra y montaje de un sistema de videovigilancia doméstico **sin nubes ni suscripciones**: cámaras estándar abiertas + **Frigate** (NVR libre con IA) como cerebro analista y **Home Assistant** como director de orquesta de automatizaciones, todo en red local.

## Las 3 trampas del mercado

- **Cámara dormilona**: las wifi a batería duermen y despiertan por movimiento; pierdes los primeros segundos, los únicos que importan.
- **Cámara secuestradora**: grabación accesible solo con suscripción mensual; dejas de pagar y te queda un pisapapel.
- **Cámara voyerista**: cámaras baratas con contraseña de fábrica que retransmiten tu salón a webs abiertas.

## Los 5 pilares de compra

1. **RTSP + ONVIF o nada**: RTSP es el «esperanto» del vídeo (stream local sin permisos de nadie); ONVIF permite que la cámara chive eventos (persona, coche) al sistema de domótica para automatizaciones locales. Sin ambas siglas, descartada por barata que sea.
2. **Cable y PoE antes que wifi**: el wifi saturado (consola + robot + streaming) congela la imagen justo cuando la necesitas; PoE lleva datos y corriente por un único cable de red. Wifi aceptable solo para usos secundarios o si no se puede tirar cable.
3. **El cuento del 4K**: manda el **tamaño del sensor**, no la resolución; cámaras baratas «4K» llevan sensores minúsculos que ven fatal de noche y saturan red y disco. Para el 99% de los casos, 1080p/2K con buen sensor basta (y trabaja mejor la IA).
4. **IA en 3 niveles**: nube del fabricante (lenta, de pago, priva) → IA integrada en la cámara (mínimo aceptable hoy) → **Frigate** en servidor local (detecta personas/animales/matrículas/caras y da cerebro incluso a cámaras tontas vía RTSP). Jugada ganadora: cámara con IA integrada como filtro rápido + Frigate como analista que confirma y dispara.
5. **Almacenamiento de peor a mejor**: nube del fabricante → microSD (el ladrón se lleva la prueba al arrancar la cámara) → NVR dedicado (vía rápida digna, p. ej. kits Reolink) → **Frigate**, que añade IA y control total. Detalle que casi nadie recuerda: un **SAI/UPS** para router, switch PoE y servidor, porque cortar la luz es el truco clásico del ladrón.

## Integración con Home Assistant

Frigate detecta (p. ej. persona en el jardín a las 3 AM) → HA enciende focos, dispara sirena, graba el clip y avisa al móvil, todo en local y en menos de un segundo, sin casarse con ninguna marca mientras la cámara hable RTSP/ONVIF.

## Recursos

- **CCTV Database** (cctv-database.com): base de datos abierta con +1.300 cámaras de ~70 marcas, filtrable por los cinco pilares; +1.000 incluyen el archivo de configuración exacto para Frigate (copiar-pegar).

## Relacionado

- Cruza con el eje de privacidad y dependencia de nubes del dominio critica-tecnologica/.
- Previsto self-hosting/ junto al resto de servicios autoalojados de la wiki.
