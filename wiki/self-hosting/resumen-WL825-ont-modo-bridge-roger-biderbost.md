# WL-825 — Configurar ONT en MODO PUENTE o BRIDGE | Fibra Óptica
![Thumbnail](https://i.ytimg.com/vi/B-DzMD5xmDQ/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2023-04-08-configurar-ont-en-modo-puente-o-bridge-fibra-optica.md`
- **Video**: https://www.youtube.com/watch?v=B-DzMD5xmDQ
- **Canal**: Roger Biderbost (2.ª fuente — WL-817 OpenWrt)
- **Publicado**: 2023-04-08 · **Duración**: 11:30 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (redes)

## Qué trata

Segunda parte del tutorial de router propio (WL-817): poner la ONT del ISP en **modo puente** para que TU router reciba la IP pública — esta vez con **DHCP/IPoE** en lugar de PPPoE (fibra vs ADSL del video anterior).

## Contenido

- **El concepto**: «bridgear es extender una red en otro punto» — la línea divisoria del diagrama separa la red de internet de la LAN; al poner la ONT en bridge, **el puerto 1 de la ONT entrega la IP pública al puerto WAN del router propio**, y todo lo que cuelga de los puertos LAN del router queda en la red interna (el router compra el «edificio» y la ONT queda «en modo tonto»).
- **Preparación**: acceder a la ONT desde un equipo en su misma red (192.168.100.2/55) — contraseña en la descripción del video; deshabilitar las WLAN 2,4/5 GHz de la ONT.
- **Los dos datos que hay que robar antes de puentear** (el corazón del tutorial): de la configuración WAN actual de la ONT se sacan el **VLAN ID** (ej. 500), la prioridad **802.1p** (0) y el **modo de encapsulación** — el indicio «IPoE» = la asignación de IP pública es por **DHCP** (típico de cablemódem y también de fibra). En la ONT se crea la nueva WAN: encapsulation IPoE, WAN mode **Bridge**, VLAN ID 500; aplicar y llevar el cable del puerto 1 de la ONT al puerto 1 del router propio.
- **Configuración del router propio**: interfaz WAN como **cliente DHCP** (no PPPoE como en el video anterior — «si hubiésemos puesto esa opción no funcionaría»); demo en dos firmwares distintos (TP-Link de fábrica y MikroTik/RouterOS — «la lógica es la misma»); al conectar, el router recibe la IP pública (158.x.x.x en la demo) y la LAN queda tras su NAT.
- **El matiz final importante**: si tu ISP usa **CGNAT** ( direccionamiento privado a nivel ISP, rango 100.64.0.0/10 — Carrier-Grade NAT), el puenteo **no te da IP pública real** — «se puede bridgear pero no sirve igual» — punto que el tutorial anterior con PPPoE no cubría. Mención del ISP del autor (Claro Argentina) «anda muy bien».

## Notas críticas

- Tutorial práctico sólido y honesto sobre el caso CGNAT (la advertencia que falta en la mayoría de tutoriales de bridge); contraseña de la ONT en descripción (práctica común pero señalable como riesgo leve). Sin patrocinios (mención espontánea del ISP). Garbiñeos: «modo brillo»=bridge, «discador»=WAN/dialer, «one»=WAN, «Q»=MikroTik, «carriet right not»=Carrier-Grade NAT, «eje Nat»=CGNAT.

## Cruces

- **Par directo con WL-817** (mismo canal: PPPoE/OpenWrt ↔ DHCP/bridge — «la lógica es la misma», router propio como serie); cruza [[self-hosting]] y **WL-814** (túneles Cloudflare: la respuesta a la advertencia CGNAT — si no tenés IP pública real, el túnel es LA solución); el diagrama internet/LAN refuerza el hilo redes domésticas. Entidad del canal: [[roger-biderbost]] (creada en el relevo 2 con esta fuente); umbral cerrado en relevo 3: página nueva [[router-propio]] (WL-817+825+826, ×3).
