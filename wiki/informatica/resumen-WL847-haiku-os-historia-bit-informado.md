# WL-847 — Haiku OS: el sistema operativo que ignora a Windows y Linux
![Thumbnail](https://i.ytimg.com/vi/8ezBeW-Iegw/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-12-01-haiku-os-el-sistema-operativo-que-ignora-a-windows-y-linux.md`
- **Video**: https://www.youtube.com/watch?v=8ezBeW-Iegw
- **Canal**: El Bit Informado (5.ª fuente — WL-653/756 y precedentes; censo de consolidación lo tenía a 4)
- **Publicado**: 2026-12-01 · **Duración**: 27:17 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio**: `informatica/`

## Qué trata

Historia completa de Haiku (reimplementación open source de BeOS): genealogía Be Inc./Gassée → la compra fallida por Apple (NeXT ganó, Jobs volvió) → el boicot de facto de Microsoft en los OEM → Palm compra los restos → OpenBeOS/Haiku 2001 → beta 6 (ago 2026) con Firefox oficial. Cierre con la polémica vigente: política anti-código-IA del proyecto.

## Contenido

- **BeOS (1990-2001)**: Gassée sale de Apple y funda Be; BeBox dual PowerPC con luces de carga y «GeekPort»; multihilo omnipresente (cada ventana un hilo — videos múltiples sin tirones en 1996); **BFS** de 64 bits con atributos (archivos como fichas de BD, búsqueda instantánea, carpetas virtuales).
- **La contrafactual**: Apple en crisis (Copland muerto) ofrece ~$120M; Gassée pide el doble; Apple compra NeXT por $429M (dic 1996) — «si Gassée hubiera aceptado, quizá no habría iMac/iPod/iPhone». Dominic Giampaolo (diseñador de BFS) acaba en Apple haciendo **Spotlight y APFS**: «Apple no compró BeOS, pero una parte de sus ideas acabó dentro igualmente».
- **El fin**: BeOS para Intel (1998), Hitachi Flora Prius con BeOS instalado pero fuera del menú de arranque; demanda a Microsoft cerrada por $23M (2003) sin admisión; Palm compra la PI por $11M.
- **Haiku**: Michael Phipps, 18-ago-2001, reconstrucción limpia-room desde R5 con compatibilidad binaria; nombre en homenaje a los errores-poema haiku de NetPositive; alfa 2009, beta 2018, **R1 beta 6 el 26-ago-2026** (530+ tickets, 25.º aniversario).
- **Arquitectura**: núcleo propio híbrido en C++, sin X11/Wayland; coherencia vertical (todo diseñado junto); Deskbar, pestañas amarillas, **Stack & Tile**; BFS vivo; Haiku Depot con paquetes HPKG que **se montan, no se descomprimen** + rollback de estados («idea que Linux moderno explora ahora, Haiku la tiene hace años»).
- **Ecosistema**: compatibilidad POSIX + HaikuPorts (LibreOffice, VLC, Qt); hito 2026: **Firefox 155 oficial** (no ESR) en Haiku Depot, más LibreWolf/Waterfox/Falkon/Thunderbird; WebPositive aguanta Gmail.
- **Polémica IA**: política de rechazo a contribuciones generadas con LLM (riesgo legal de procedencia) — el port ARM64 hecho con IA probablemente no se integre; un dev paró su trabajo; el effort PowerPC sigue como fork «Tabi PC» (ASR, verificar nombre). El debate: pureza legal vs. escasez de manos.
- **Drivers y límites**: capa de compatibilidad con drivers de red FreeBSD 15 (fines 2025) y Wi-Fi OpenBSD (2026); sin aceleración 3D en la mayoría de GPUs, multi-monitor limitado, monousuario sin login, no-servidor; bus factor bajo (1 dev financiado por donaciones) + Google Summer of Code.
- **Veredictos**: Liam Proven (The Register, beta 6 en ThinkPads X220/X200, 8 GB y menos): no como sistema principal pero «su SO moderno favorito, muy por delante de cualquier escritorio Linux»; Action Retro lo instala en portátiles de $1. Cierre: «Haiku como herramienta en el sentido de antes» vs. SO-como-servicio con telemetría — soberanía computacional.

## Notas críticas

- La fuente técnica-central del tramo hasta ahora: historia verificable con cifras ($120M vs $429M vs $11M vs $23M), fechas, fuentes nombradas (The Register/Proven, notas oficiales, Hacker News) y limitaciones honestas (drivers, GPU, bus factor). La polémica IA está bien enmarcada como decisión legal, no como manía. Garbiñeos esperables del ASR (Tabi PC probablemente «Tabi-PC»/otro; «Easy»=«ifs»; «NVMM» correcto). Sin patrocinios; solo CTA final.

## Cruces

- **[[el-bit-informado]]** a actualizar (5.ª fuente WL; sigue el registro de calidad heterogéneo pero esta es de las sólidas — historia documentada, espejo de WL-776 Mint). **[[historia-software-corporativa]]**: Be/Apple/NeXT es un caso canónico del patrón «la decisión comercial que define dos décadas» (WL-764 Free Pascal, WL-765 core rope memory, WL-729 VisiCalc/Excel). Hilo **«SO como herramienta vs SO como servicio»** ×1 (converge con WL-770 TeleDrive/terceros, WL-843 IA local — soberanía computacional del relevo). La política anti-código-IA cruza [[agentes-de-codigo]] (WL-846: código-IA más inseguro) y abre hilo «licencias/procedencia del código IA» ×2 (WL-843 abliteration retirada de HF + Haiku). Previsto informatica/.

## Cableado

Incluido en [[soberania-computacional]] (×3 con WL-843/851); [[historia-software-corporativa]] y [[el-bit-informado]] actualizados.
