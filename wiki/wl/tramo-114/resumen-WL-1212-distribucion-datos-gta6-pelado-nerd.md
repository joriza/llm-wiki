# WL-1212 — ¿Cómo se distribuyen los datos de GTA 6? (Pelado Nerd)
![Thumbnail](https://i.ytimg.com/vi/sOrGL9OzEao/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-19-como-se-distribuyen-los-datos-de-gta-6.md (YouTube sOrGL9OzEao, canal Pelado Nerd, 2026-11-19, ES con subs automáticos, 10:12).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — fundamentos de distribución de contenido a escala masiva (CDN, DNS, IXP, caché).

## Qué es

Explicación divulgativa del desafío de distribuir un juego de más de 200 GB a ~12 millones de jugadores (lanza­miento de GTA VI): por un link de 1 GB tardarías más de 600 años en servirlo 12M de veces; la solución es una arquitectura de distribución de contenido en capas.

## Conceptos clave

- **Escalonamiento temporal de la carga**: habilitación a las 12 de la noche hora local de cada país + pre-descarga anticipada (desde el 10 de noviembre, 9 días antes del lanzamiento del 19) reparten los picos de tráfico.
- **DNS como primer repartidor**: la consola resuelve el nombre del servidor de descarga; el DNS devuelve IPs distintas según ubicación geográfica del cliente y balancea entre varias IPs — cada usuario va a un servidor diferente.
- **CDN (Content Delivery Network)**: servidores distribuidos por región (los POP, Point of Presence). Funcionamiento por caché por tirada (pull): si el POP local no tiene el archivo, lo descarga una sola vez del servidor de origen, lo guarda y sirve localmente el resto. El juego no es un archivo de 200 GB sino muchos archivos chicos; las actualizaciones solo cambian algunos, identificados por nombre con hash/versión.
- **IXP**: data center físico donde ISP y CDNs comparten red; el tráfico CDN-ISP se resuelve «en la LAN» a costo reducido. En el IXP mostrado se ahorraban ~1 TB/s de tráfico internacional. Caso famoso: los servidores rojos de Netflix (Open Connect) instalados en el rack del ISP con el catálogo precargado.
- **Cifras del momento**: PlayStation ~22.000 IPs (12.000–15.000 IPv6 + 7.000 IPv4) frente a ~10.000 de Xbox — indicio aproximado del doble de capacidad de distribución de Sony.

## Relacionado

- Dominio informatica/ de la wiki (redes, DNS, CDN) y self-hosting/ por el contraste entre infraestructura propia y tercerizada.
- «Par con» WL-994 (despliega tu propio Bitly) — ambos tocan cómo se sirve contenido web a escala, aunque a órdenes de magnitud distintos.
- Para consolidación: buen material para una página de concepto sobre CDN/caché jerárquica.
