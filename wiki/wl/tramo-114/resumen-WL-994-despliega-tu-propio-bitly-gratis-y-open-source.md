# WL-994 — Despliega tu propio Bitly - GRATIS y OPEN SOURCE (Pelado Nerd)
![Thumbnail](https://i.ytimg.com/vi/rGwNTdniad0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-22-despliega-tu-propio-bitly-gratis-y-open-source.md (YouTube rGwNTdniad0, canal Pelado Nerd, 2026-09-22, es con subs automáticos es, 10:02).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto self-hosting/** — tutorial de despliegue Docker de un acortador de enlaces propio (Link Shortener) como reemplazo de Bitly.

## Qué es

Motivación + tutorial de instalación desde cero de **Link Shortener**, el acortador de enlaces open source del propio Pelado Nerd, como alternativa a **Bitly** después de que este empezó a insertar publicidad intersticial (~10–15 s) en las redirecciones sin avisar. El canal ya lo usa en producción (`go.peladonerd.com/...` para enlaces de afiliados). Demo real sobre un VPS vacío (sin Docker preinstalado), guiado por la guía del repo.

## Conceptos clave

- **Pasos de despliegue**: 1) crear un VPS Ubuntu y anotar su IP; 2) apuntar un subdominio propio (registro A) en el proveedor DNS del dominio; 3) script que instala Docker; 4) copiar el `.env` de producción con dos valores seguros generados (contraseña de PostgreSQL y session key con `openssl rand -base64`), configurar el dominio; 5) levantar todo con **Docker Compose**: Caddy (proxy con HTTPS y certificados automáticos), PostgreSQL y la app — sin instalar Node, npm ni Postgres en el host. Comando de chequeo y creación de usuario admin, dashboard en `/admin/dashboard`.
- **Caddy como «nginx integrado»**: maneja el proxy inverso y los certificados TLS sin configuración extra — el video lo elige por eso.
- **Tip clave — códigos de redirección**: el autor recomienda siempre **302** (temporal) y no 301 (permanente): el navegador cachea el 301 y dejaría de preguntar al servidor, impidiendo cambiar el destino del enlace después. Soporta 301/302/307/308.
- **Estadísticas incluidas**: por cada clic muestra fecha, país (geolocalización implementada en un video anterior), referrer, navegador e IP.
- **Contexto de hosting**: patrocinio HostGator (LatAm) — VPS desde ~2–3 USD/mes suficiente para esto; se excluyen la promoción y el evento Nerdearla del resumen.
- **Filosofía self-hosting**: control total sobre el servicio (sin ads insertados, sin depender de términos de terceros), repositorio abierto para pull requests, y opción de probarlo en local.

## Relacionado

- Encaja con el eje self-hosting de la wiki (alternativas libres a servicios de pago que empeoran con ads).
- Secuela directa del video anterior del canal donde implementó la geolocalización de clics.
- Cruza con ia-uso-practica/ por la mención del vibe coding como método con el que se construyó el proyecto.
