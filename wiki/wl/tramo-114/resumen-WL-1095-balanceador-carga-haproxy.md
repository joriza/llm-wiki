# WL-1095 — Qué hace un balanceador de carga en una aplicación real (Torti Code)
![Thumbnail](https://i.ytimg.com/vi/OI-shxUoK0U/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-24-que-hace-un-balanceador-de-carga-en-una-aplicacion-real.md (YouTube OI-shxUoK0U, canal Torti Code, 2026-09-23, ES con subs automáticos, 12:27).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — fundamentos de infraestructura web (escalado horizontal, HAProxy, health checks) con demo práctica en contenedores.

## Qué es

Explicación didáctica con demo real de **qué hace un balanceador de carga**: una tienda con tres copias de la aplicación detrás de **HAProxy** en contenedores, mostrando el reparto, los health checks y qué pasa al apagar y recuperar servidores.

## Conceptos clave

- **Analogía central**: el mostrador de un centro de copiado con tres fotocopiadoras — cada máquina hace un trabajo completo; nunca parten una hoja entre las tres. El balanceador reparte solicitudes completas entre copias completas de la app.
- **Balanceador + proxy inverso**: recibe las conexiones de los clientes y habla con los servidores por ellos. Opciones reales: HAProxy (dedicado), NGINX (servidor web que también balancea), o servicio administrado (AWS ALB) — nunca programarlo dentro de cada app.
- **Configuración HAProxy**: sección `frontend` (entrada, `bind` al puerto 8080, `default_backend`) y sección `backend` (líneas `server` con dirección:puerto de cada copia); `balance roundrobin` = reparto por turnos; editar el archivo no cambia el proceso vivo hasta recargar.
- **Viaje de una solicitud**: navegador → entrada única (localhost:8080) → HAProxy elige una copia → respuesta vuelve por el mismo camino. El cliente nunca ve las direcciones internas. Las tres copias comparten catálogo (mismo archivo/BD): replicar el programa no sincroniza datos.
- **Estado**: un carrito guardado en memoria de la app 1 desaparece si la siguiente petición la atiende la 2 — el estado compartido exige BD común u otra estrategia de continuidad.
- **Health checks**: ruta `/health` con estado 200; `check` por servidor, intervalo 2 s, 2 fallos consecutivos para retirar (evita reaccionar a un tropiezo aislado) y 2 éxitos para reincorporar. La caída y su detección ocurren en instantes distintos: hay una ventana donde peticiones pueden fallar.
- **Límites**: apagar las tres copias → HAProxy responde **503** (el balanceador no crea capacidad); el health check solo comprueba lo que comprueba (una app puede responder /health con la BD rota); los reintentos necesitan reglas propias (repetir un cobro ≠ repetir una consulta); y el balanceador mismo es un punto único de fallo — alta disponibilidad exige redundancia también ahí. Reparto y cifrado (HTTPS) son decisiones separadas.
- **Matiz de rendimiento**: tres copias no garantizan ir 3× más rápido; round-robin no pondera el coste de cada petición (existen reglas como leastconn).

## Relacionado

- Complementario de fuentes de self-hosting e informatica de la wiki; eslabón natural de la serie del canal sobre comunicación entre APIs.
- Cruza con conceptos de escalado horizontal y alta disponibilidad; el patrón entrada única + destinos replicables reaparece en cualquier stack con NGINX/Traefik.
