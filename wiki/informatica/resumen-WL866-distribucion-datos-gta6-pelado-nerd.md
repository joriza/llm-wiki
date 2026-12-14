# WL-866 — ¿Cómo se distribuyen los datos de GTA 6?
![Thumbnail](https://i.ytimg.com/vi/sOrGL9OzEao/hqdefault.jpg)

- **Fuente original (raw)**: `raw/wl/tramo-112/2026-11-19-como-se-distribuyen-los-datos-de-gta-6.md`
- **Video**: https://www.youtube.com/watch?v=sOrGL9OzEao
- **Canal**: Pelado Nerd (8.ª fuente — censo lo tenía a 7 tras WL-849)
- **Publicado**: 2026-11-19 · **Duración**: 10:12 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica/

## Qué trata

Cómo se reparten 200 GB a 12 millones de jugadores sin colapsar internet: la arquitectura de distribución de un AAA (DNS por región, CDN, PoPs, IXPs, cachés de ISP como las de Netflix) con números reales del lanzamiento.

## Contenido

- **El problema dimensionado**: 200 GB × 12M de descargas por un link de 1 GB = «más de 600 años» — por eso la arquitectura importa.
- **La distribución temporal**: habilitación a medianoche hora local (España antes que Argentina) + **pre-carga desde 9 días antes** — «evitás que todo el mundo descargue el mismo archivo al mismo tiempo».
- **La resolución**: la consola resuelve la URL (DNS) → el ISP devuelve una IP **según tu ubicación** (Argentina → 2.23.164.x, España → 3.162.x) y con varias IPs posibles por nombre (tu vecino cae en otro servidor) — «no todos van al pobre servidor de 1 GB».
- **CDN**: servidores por región; el **PoP** (Point of Presence) que no tiene el archivo lo baja del origen una vez y lo sirve local («la descarga del original una sola vez por servidor»); escalable a muchas capas. **IXP**: data center donde ISP y CDNs comparten red — el tráfico va por la LAN («más barato», ahorra los cables intercontinentales); gráfico real: ~0,9-1 TB/s ahorrados en un IXP durante el pico.
- **Actualizaciones**: no es un archivo de 200 GB sino muchos chicos; los servidores saben versiones por nombre-hash — tu consola pide la lista de hashes y descarga solo lo que difiere.
- **El caso Netflix**: si tu ISP es suficientemente grande, Netflix te regala un servidor (el famoso «caja roja») con los archivos precargados en tu rack.
- **Los números del lanzamiento**: PlayStation ~12-15.000 IPs IPv6 + ~7.000 IPv4 (~22.000 servidores) vs Xbox ~10.000 — «posible indicador de tráfico», con la cautela correcta («puede que los de Xbox sean más grandes»).

## Notas críticas

- Microlección de infraestructura correcta y bien escalonada (DNS→CDN→PoP→IXP→Netflix OCA) con datos reales del día (gráficos de tráfico a medianoche, conteos de IPs del anuncio). Simplificaciones declaradas («esto lo estoy resumiendo», «no vamos a complicarnos hoy»). El humor del cierre («el sponsor estaba jugando al GTA») es además la declaración de transparencia. Ideal puente hacia [[self-hosting]] técnico. ASR con garbiñeos menores («IX IXP», «Pablo»=Pelado). Sin patrocinios.

## Cruces

- **[[pelado-nerd]]** ×8 a actualizar. Par temático directo con **WL-865** (mismo evento GTA 6 desde el ángulo inverso: el negocio vs la infraestructura — hilo GTA-6 ×3 con WL-712). La lección CDN/IXP cruza con el hilo local-first de WL-864 (dónde vive el dato: en la red vs en el dispositivo — dos caras del mismo problema de distribución) y con [[almacenamiento]]/infraestructura (WL-847 Haiku). Previsto informatica/.

## Cableado

Incluido en [[gta-6]] (×3 con WL-712/865) y [[pelado-nerd]] a 9 fuentes.
