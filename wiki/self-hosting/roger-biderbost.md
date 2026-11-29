# Roger Biderbost

- **Tipo**: página de entidad (canal de YouTube).
- **Dominio**: `self-hosting/`.
- **Creada**: 2026-11-29 (consolidación T50 relevo 2, tramo 111 — umbral ≥2 con WL-817 + WL-825, pedido explícito del encargo; WL-825 migra a `self-hosting/` en el relevo 3).
- **Fuentes**: [[resumen-WL817-pc-vieja-router-openwrt-roger-biderbost]] (WL-817 — PC vieja como router OpenWrt desde pendrive) · [[resumen-WL825-ont-modo-bridge-roger-biderbost]] (WL-825 — ONT en modo bridge con VLAN+IPoE, advertencia CGNAT).

## Identidad

**Roger Biderbost** — canal en español de redes domésticas y homelab de bajo costo: la cadena completa de la conexión de casa (ONT → router → servicios) resuelta con hardware libre y reciclado.

## Sello observado en sus fuentes

- **Hardware reciclado como puerta de entrada** (WL-817): la PC vieja como router dedicado con OpenWrt desde pendrive, tutorial con tropiezos incluidos (driver kmod) y PPPoE con el módem en bridge.
- **Profundidad sobre la cadena completa** (WL-825): la ONT en modo bridge con VLAN 500/802.1p e IPoE/DHCP, y la advertencia técnica que casi nadie da — el CGNAT 100.64.0.0/10 del ISP y su respuesta (túnel, [[resumen-WL814-cloudflare-tuneles-homelab-hector-pulido]]).

**Ver también**: [[self-hosting]] (hilo router-propio ×3: WL-817/825/826 — anotado para el relevo 3 del tramo 111).
