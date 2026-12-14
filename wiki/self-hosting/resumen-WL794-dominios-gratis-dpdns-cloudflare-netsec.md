# WL-794 — Get Free Forever Domains (dpdns.org) & Hosting in Cloudflare
![Thumbnail](https://i.ytimg.com/vi/7kfsTsTKYBs/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2025-05-11-get-free-forever-domains-dpdns-org-hosting-in-cloudflare.md`
- **Video**: https://www.youtube.com/watch?v=7kfsTsTKYBs
- **Canal**: NetSec (1.ª fuente del canal; el propio canal se presenta como «NetSec» — garbiñeos «Johnny's Nsac» señalados)
- **Publicado**: 2025-05-10 (metadatos) · **Duración**: 12:23 · **Idioma**: es-US (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/

## Qué trata

Tutorial de dominios gratuitos «para siempre» de Digital Plat (la empresa detrás de us.kg) y cómo apuntarlos al DNS/CDN gratuito de Cloudflare.

## Contenido

- **Digital Plat / dpdns.org**: nueva plataforma de la empresa detrás de us.kg. Registro con datos personales (correo, teléfono, dirección) y verificación por GitHub. Máximo 2 dominios por cuenta.
- **Panorama de sufijos**: `us.kg` ahora exige verificación KYC y una tarifa única de 2 $ (por casos de abuso); las primeras 2.000 suscripciones nuevas quedaron sin KYC; `*.dpdns.org` sigue 100 % gratuito y sin KYC (con salvedades: sin devolución/transferencia); otros sufijos con reglas propias (`.qzz.io`, `.xx.kg`). El video elige dpdns.org y lo apunta a Cloudflare.
- **Cloudflare gratis**: alta del dominio como zona (plan free «más que suficiente»), servidores de nombres copiados al panel de Digital Plat, activación que tarda «hasta 24 h» pero suele ser minutos; luego proxy CDN + caché + reglas de página — acelerar un sitio o app web sin costo.
- **Demo punta a punta**: registro → panel (`dash.domain.digitalplat.org`) → GitHub auth → registro de dominio → nameservers → Cloudflare verify → proxy habilitado.

## Notas críticas

- Nombres propios del ASR poco fiables en este audio («digitalplatform.net»=digitalplat.org, «Edward Lab»/«Digital Ocean» por el panel de Digital Plat, sufijos «q.q.io»/«4.qzz.io» con transcripción dudosa) — normalizados solo aquí y marcados como no confirmados donde aplica. Condiciones de us.kg/dpdns.org sujetas a cambio (el propio video documenta una).
- Sin patrocinios; solo petición de suscripción (excluida).

## Cruces

- Cruza [[self-hosting]] (DNS/CDN propio como pieza del stack), WL-766 (catálogo de webs útiles), WL-770 (Telegram como nube — mismo registro «servicio gratis con condiciones»); candidata para consolidación: micro-concepto «dominios gratuitos con condiciones cambiantes».
