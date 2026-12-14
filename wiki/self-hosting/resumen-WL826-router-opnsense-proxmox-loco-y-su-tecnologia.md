# WL-826 — Así he montado mi nuevo router BESTIA con OPNSense y Proxmox 🔥 (Más AliExpress que nunca)
![Thumbnail](https://i.ytimg.com/vi/0hb16nuJCaA/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2025-03-17-asi-he-montado-mi-nuevo-router-bestia-con-opnsense-y-proxmox-mas-aliexpress-que-.md`
- **Video**: https://www.youtube.com/watch?v=0hb16nuJCaA
- **Canal**: Un loco y su tecnología (1.ª fuente del canal)
- **Publicado**: 2025-03-17 · **Duración**: 13:20 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (red/homelab)

## Qué trata

Montaje de un router «bestia» casero: **mini PC x86 de AliExpress** (fanless, Intel N100) con **Proxmox** como hipervisor y **OPNSense** virtualizado como router/firewall de la casa — reemplazando al MikroTik jubilado.

## Contenido

- **El hardware**: mini PC industrial «más AliExpress que nunca» (patrocinio del video — EXCLUIDO de la síntesis): pasivo y silencioso, N100 (o i5/i7 si se quiere Proxmox más cargado); con fibra simétrica de 1 Gbps el N100 «sobra»; consumo 10-15 W. 6 puertos Ethernet por detrás (la sorpresa del formato), NVMe M.2 + DDR4 (comprado con 16 GB + 512 GB en oferta). Teardown: pasta térmica de fábrica «que ya venía» retocada (los puritanos con las manos en la cabeza, dice el autor); stress test con Stress-NG sin pasar de ~50 °C.
- **La arquitectura**: Proxmox como base (añadido a su «cluster adulto» con nombres de ciencia ficción) y OPNSense como VM; sobre los NICs Realtek virtualizados en su equipo temporal lograba ~850 Mbps del giga — ahora con NICs Intel passthrough van los cables directos: 1 para gestión de Proxmox, 3 pasados a OPNSense (WAN, DMZ para cámaras/IoT con margen de banda, LAN).
- **El escenario difícil — Triple Play de Movistar**: internet + teléfono + TV por la misma fibra «pueden funcionar con OPNSense pero requieren un ratito de configuración»: las 3 VLANs de Movistar (la 2 para IPTV, la 3 para teléfono), DMZ para lo expuesto a internet, y el proyecto (aún) de una VLAN aparte para IoT — «con Matter es todo absolutamente terrible».
- **La filosofía**: «el hecho de tener el control absoluto de lo que hace y garantizar mi privacidad me vale cualquier esfuerzo»; VPN con **Tailscale** («no es la más segura pero es la más cómoda») — incluye la salida a internet del OPNSense (sin instalar nada por dispositivo) y planes de integrarlo con Home Assistant («activa la salida de internet» por altavoz); IPs por DHCP estático; backups remotos como si el equipo de la casa estuviera «al lado» (192.168.68.x).
- **La advertencia honesta**: al cambiar el router del operador por OPNSense «de primeras no va a funcionar bien» — probar-y-error un rato; si no queréis lidiar, resetear el del operador y seguir; refrigeración = longevidad de la electrónica.

## Notas críticas

- Patrocinio AliExpress (15 aniversario, códigos de descuento) EXCLUIDO de la síntesis — el contenido técnico es ajeno. Título con mayúsculas/emojis señalado. Garbiñeos: «Open sense»=OPNSense, «microtip»=MikroTik, «Us Industrial»≈Topton/China-brand (no confirmado), «Mob Star»=Movistar, «Mater»=Matter, «claser»=cluster, «Stress en G»=stress-ng, «la unt»=WAN, «Nava»≈nada/cliente.

## Cruces

- **Trilogía de router propio del tramo** (WL-817 OpenWrt en PC vieja → WL-825 ONT bridge → WL-826 OPNSense+Proxmox en mini PC) — «router propio» ×3, umbral superado con tres vías distintas; cruza [[self-hosting]], [[docker-homelab]] (Proxmox cluster), WL-814 (Tailscale — misma herramienta), WL-743 (Triple Play/Jellyfin tangencial). Umbral cerrado en el relevo 3 del tramo 111: página nueva [[router-propio]] (WL-817+825+826, ×3).
