# Android como máquina Linux

- **Tipo**: página de concepto (hilo transversal, umbral ×2 alcanzado dentro del relevo 2 del tramo 111).
- **Dominio sede**: `informatica/`.
- **Creada**: 2026-11-29 (consolidación T50 relevo 2 — WL-808 + WL-811, ambas del tramo 111; candidata registrada en el resumen de WL-811).
- **Fuentes que la tratan**: [[resumen-WL808-linux-android-sin-root-tech-jarves]] (Linux en Android sin root ni Termux — app de contenedor + fix del phantom process killing vía ADB wireless; nombre de la app no confirmado por ASR) · [[resumen-WL811-kali-nethunter-android-sin-root-geek-project]] (Kali NetHunter sin root vía F-Droid + Termux específico + KeX/VNC).

## El concepto

**El teléfono Android ya es una máquina Linux de bolsillo**; las dos fuentes atacan la misma limitación — conseguir un Linux completo SIN root — por vías complementarias:

1. **Sin Termux** (WL-808): una app que aísla la distro en contenedor, con el costo propio del sandbox de Android moderno — el *phantom process killing* que mata procesos en background, resuelto con ADB wireless. Vía más simple, dependiente de una app de terceros de nombre no confirmado.
2. **Con Termux específico** (WL-811): NetHunter instalado desde F-Droid sobre un build puntual de Termux (bug de KeX incluido) + escritorio remoto VNC. Vía más flexible y mantenida por la comunidad de Kali, con límites honestos del modo sin root.

## Criterio compartido

Ninguna de las dos vías requiere root ni rompe garantías: ambas conviven con el Android de fábrica y ambas chocan con la misma pared — el gestor de procesos de Android que no respeta a los entornos Linux invitados (WL-811 lo esquiva con VNC, WL-808 lo desactiva por ADB). El teléfono queda como terminal Linux portable para cómputo ligero ([[self-hosting]] tangencial), no como reemplazo del homelab.

**Ver también**: [[resumen-WL578-android-dual-boot-blissos-abraham-baez]] (dual boot Android/BlissOS — la vía de reemplazo total, fuera de este hilo) · [[self-hosting]].
