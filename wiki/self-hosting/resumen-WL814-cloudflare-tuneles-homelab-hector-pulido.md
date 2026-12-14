# WL-814 — CLOUDFLARE: La forma MÁS FÁCIL de acceder a tu NUBE CASERA | Odisea Homelab #2
![Thumbnail](https://i.ytimg.com/vi/l3ot7jD7XOY/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2025-05-25-cloudflare-la-forma-mas-facil-de-acceder-a-tu-nube-casera-odisea-homelab-2.md`
- **Video**: https://www.youtube.com/watch?v=l3ot7jD7XOY
- **Canal**: Hector Pulido (1.ª fuente del canal; declaradamente usuario intensivo de Cloudflare — «no me patrocina», excluido el chiste)
- **Publicado**: 2025-05-25 · **Duración**: 16:16 · **Idioma**: es (subtítulos MANUALES)
- **Dominio destino previsto**: self-hosting/

## Qué trata

Episodio 2 de su serie «Odisea Homelab»: cómo exponer servicios caseros (web Django, portafolio, Jellyfin, servidor de Minecraft) **sin abrir puertos del router**, con túneles de Cloudflare — estructurado «en cinco niveles» de complejidad.

## Contenido

- **El concepto**: en vez de abrir puertos (inseguro e innecesario, tesis central), un servidor externo se conecta hacia adentro a tu máquina y transmite el tráfico indicado — túnel saliente.
- **Nivel 1 — túnel rápido desechable**: instalar el cliente `cloudflared` (paquete .deb en el servidor Linux); `cloudflared tunnel --url http://localhost:8069` → URL temporal con https automático. Limitaciones: caduca tras un tiempo, solo tráfico **HTTP** (nada de juegos/servicios TCP), y prohibición de uso con contenido ilegal (películas piratas en Jellyfin). Al matar el proceso, «el túnel está muerto».
- **Nivel 2 — túnel con cuenta y dominio propios**: cuenta gratuita de Cloudflare («capa gratuita extremadamente generosa»); comprar un dominio (ej. hectorpulido.net, ~7,5 $/año — «si eres desarrollador y no tienes web, no sé qué estás haciendo», comprado en vivo) o transferir uno existente; **Zero Trust → Networks → Tunnels → crear túnel** → comando con **token de instalación** («este no se lo pueden dar a nadie» — el autor lo revoca al terminar el video); luego **Public Hostname**: subdominio + dominio + servicio local (puerto) — instantáneo; un solo túnel puede servir múltiples hostnames (sin repetir subdominios), HTTP/HTTPS, **TCP sockets** e incluso compartir **redes SMB** («me voló la cabeza»).
- **Nivel 3 — WARP**: reemplazo de app de VPN para navegar seguro fuera de casa y **acceder a la red local** desde PC o teléfono — conviene si tenés Plex/Jellyfin/servicios de red casera.
- **Nivel 4 (fuera de Cloudflare)**: Tailscale — configuración más técnica pero gratuita y sin límites conocidos («hay gente que incluso gana dinero con esto» — referidos).
- **Nivel 5 — Pangolin**: túneles **totalmente autoalojados** (recomendación de un espectador); requiere una máquina externa (AWS/GCP/Azure) que «mata un poco el propósito del homelab», pero extremadamente recomendable si tenés muchos servicios y querés estabilidad.
- Tesis de cierre: «es un error buscar la forma de abrir los puertos de tu router — inseguro e innecesario».

## Notas críticas

- Demo en vivo completa, incluida la compra real del dominio y la revocación del token (higiene de secretos bien mostrada); datos personales censurados. Serie «Odisea Homelab» (episodio 2) con más episodios candidatos. Sin patrocinios. Garbiñeos menores: «Zamba»=SMB, «sync app»=sign up, «abalujar»=montar/apoyar.

## Cruces

- Núcleo de [[self-hosting]] — **cierra por la vía del túnel la laguna del acceso remoto** que WL-743 (stack *arr) y WL-734 (NAS) dejaron con «abrir puertos» como única opción; espejo directo de WL-810 (exponer servicios vs ejecutar CI en casa) y del hilo homelab (WL-769 Docker, WL-770 TeleDrive, WL-794 dominios gratis). Los 5 niveles como micro-concepto «acceso remoto sin abrir puertos» (×1; el tema es recurrente en la wiki — umbral probable en consolidación).
