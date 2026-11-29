# Router propio

- **Tipo**: página de concepto (umbral ×3 — WL-817/825/826, todas del tramo 111; cerrado en relevo 3).
- **Dominio sede**: `self-hosting/`.
- **Creada**: 2026-11-29 (consolidación T50 relevo 3 — candidata registrada en lectura-tramo111.md TOTALES).
- **Fuentes que la tratan**: [[resumen-WL817-pc-vieja-router-openwrt-roger-biderbost]] (PC vieja como router OpenWrt desde pendrive, PPPoE) · [[resumen-WL825-ont-modo-bridge-roger-biderbost]] (ONT en modo bridge con VLAN+IPoE, advertencia CGNAT) · [[resumen-WL826-router-opnsense-proxmox-loco-y-su-tecnologia]] (mini PC N100 con OPNSense+Proxmox, Triple Play/VLANs/DMZ).

## El concepto

**El router de fábrica del ISP es el eslabón débil del homelab**; las tres fuentes lo reemplazan en niveles crecientes de la cadena, con hardware libre o reciclado:

1. **La ONT en bridge** (WL-825): sacar el enrutado del equipo del ISP — VLAN 500/802.1p, IPoE/DHCP — con la advertencia que cambia el diseño: sin IP pública real (CGNAT 100.64.0.0/10) el acceso remoto pasa por túnel ([[resumen-WL814-cloudflare-tuneles-homelab-hector-pulido]]).
2. **El router reciclado** (WL-817): la PC vieja como router dedicado con OpenWrt desde pendrive — la puerta de entrada de costo cero, con tropiezos documentados (driver kmod).
3. **El router-appliance** (WL-826): mini PC fanless N100 con OPNSense + Proxmox para todo en uno (firewall, VLANs IoT, DMZ, Tailscale, cluster virtualizable).

## Criterio compartido

El hardware genérico x86 + software libre (OpenWrt/OPNSense) gana al router-ISP en control y en costo, y la progresión recomendada es la misma del dominio: empezar por lo simple (bridge + OpenWrt) y subir solo cuando el problema lo pida (VLANs, DMZ, virtualización). El complemento del acceso remoto no es abrir puertos sino túneles (WL-814) — sobre todo tras el CGNAT de WL-825.

**Ver también**: [[self-hosting]] · [[roger-biderbost]] (2 de las 3 fuentes) · [[docker-homelab]] (la capa de aplicaciones sobre ese router).
