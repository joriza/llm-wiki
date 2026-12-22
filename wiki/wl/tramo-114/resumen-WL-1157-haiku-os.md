# WL-1157 — Haiku OS: el sistema operativo que ignora a Windows y Linux (El Bit Informado)

![Thumbnail](https://i.ytimg.com/vi/8ezBeW-Iegw/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-01-haiku-os-el-sistema-operativo-que-ignora-a-windows-y-linux.md (YouTube 8ezBeW-Iegw, canal El Bit Informado, 2026-12-01, es con subs automáticos, 27:17).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — historia de BeOS/Be Inc. y del proyecto Haiku, con estado técnico actual (R1 beta 6, agosto 2026).

## Qué es

Historia completa y estado actual de **Haiku OS**, el sistema operativo independiente que reconstruye BeOS desde cero como código abierto. En agosto de 2026, a una semana de cumplir 25 años, publicó **R1 beta 6** y logró el hito del **Firefox oficial** en Haiku Depot.

## Conceptos clave

- **Origen (Be Inc., 1990–2001)**: Jean-Louis Gassée (ex-Apple) funda Be; la **BeBox** (1995) con dos PowerPC, columnas de LEDs de carga y «GeekPort». **BeOS** destacaba por *multihilo omnipresente* (cada ventana en su hilo) y el sistema de archivos **BFS** de 64 bits con registro de transacciones y atributos (archivos como fichas de base de datos, búsqueda instantánea).
- **El «¿qué tal si…?» de Apple 1996**: Apple necesitaba sucesor del moribundo Copland; ofreció ~120 M$ por Be y Gassée pidió el doble. Apple compró **NeXT por 429 M$** — vuelta de Jobs, NeXTSTEP como base de macOS X/iOS. Si la negociación habría salido al revés, el iPhone podría tener raíces en BeOS. Be probaría suerte en PC Intel (1998), pero los acuerdos de Microsoft con los fabricantes lo impidieron (caso Hitachi Flora Prius: BeOS instalado pero ausente del menú de arranque). Palm compró los restos por 11 M$ (2001); la demanda antimonopolio a Microsoft se cerró por 23 M$ (2003).
- **Haiku (desde 2001)**: Michael Phipps propone reconstruir BeOS R5 con **compatibilidad binaria total**, sin copiar código (propiedad de Palm). Nombre como homenaje a las erratas en haiku del navegador NetPositive. Primer alpha 2009, beta 1 en 2018.
- **Arquitectura**: **no es Linux** — núcleo propio híbrido (monolítico+microkernel), sin X11/Wayland, escrito en C++ «del metal hacia arriba»; filosofía de diseño integrado (núcleo, interfaz y apps con las mismas reglas). Deskbar, Tracker, pestañas amarillas con **Stack and Tile**; BFS vivo con atributos y carpetas virtuales de búsqueda. Curiosidad: Dominic Giampaolo, diseñador de BFS, acabó en Apple desarrollando Spotlight y APFS. Paquetes HPKG que **se montan** en vez de descomprimirse (desinstalación sin rastro, arranque en estado anterior).
- **R1 beta 6 (26-08-2026)**: +530 tickets cerrados; **Firefox 155 oficial** (no ESR) más LibreWolf, Waterfox, Falkon y Thunderbird; virtualización por hardware (port de NVMM de NetBSD para QEMU), port de Go, gestor de memoria inspirado en OpenBSD.
- **Polémica IA**: la política del proyecto **rechaza contribuciones generadas con LLM** por riesgo legal de procedencia. Consecuencia: el port ARM64 quedó probablemente fuera del árbol oficial y el esfuerzo PowerPC sigue como bifurcación independiente «Tabi PC».
- **Limitaciones**: drivers (usa capa de compatibilidad con drivers de red de FreeBSD 15 / OpenBSD), sin aceleración 3D generalizada, multimonitor limitado, monousuario sin login. Liam Proven (The Register): aún no como sistema principal, pero «su SO moderno favorito para PC» y experiencia «por delante de cualquier escritorio Linux».

## Relacionado

- Cruza con la línea de sistemas operativos alternativos y con el debate de [[resumen-WL-1158-shirudo-ebpf]] sobre el ecosistema kernel Linux que Haiku evita por diseño.
- El rechazo de código IA en Haiku cruza con [[resumen-WL-1159-marcas-agua-ia]] y con la polémica de procedencia del código generado.
