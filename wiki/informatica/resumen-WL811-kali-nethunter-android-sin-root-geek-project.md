# WL-811 — KALI LINUX NetHunter en ANDROID SIN ROOT
![Thumbnail](https://i.ytimg.com/vi/f-pwT150opo/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2025-08-25-kali-linux-nethunter-en-android-sin-root.md`
- **Video**: https://www.youtube.com/watch?v=f-pwT150opo
- **Canal**: GEEK PROJECT (1.ª fuente del canal)
- **Publicado**: 2025-08-24 · **Duración**: 09:14 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica/ (seguridad/hacking ético — móvil)

## Qué trata

Tutorial (9 min) para instalar **Kali NetHunter** en un Android sin root, como puerta de entrada al hacking ético «para quien no dispone de equipo de cómputo, Raspberry Pi u otro dispositivo portable». Con aviso de responsabilidad explícito al inicio.

## Contenido

- **Piezas**: navegador en modo escritorio → descargar la «tiendita» **F-Droid** (permitir orígenes desconocidos) → desde F-Droid instalar dos apps: **Termux** (versión ESPECÍFICA: las recientes tienen un problema con KeX, el módulo gráfico; se descarga el APK de un release anterior compatible con Android 7+ desde la página oficial) y **NetHunter KeX**.
- **Instalación en Termux**: conceder permisos de almacenamiento; `pkg install wget` → descargar el instalador oficial `nethunter.sh` (wget desde la web) → `chmod +x` → ejecutar; el instalador pregunta la variante (nano/full — ~5 GB de almacenamiento para full; «seleccioná acorde a tu espacio»); conservar el archivo rootfs descargado por si hay error.
- **Verificación y uso**: `nethunter` entra al sistema (`whoami` → usuario «kali»); ping a 8.8.8.8 funcional; herramientas vía apt (citas Metasploit).
- **Modo gráfico con KeX**: `kex passwd` → iniciar el servidor VNC (responder «no» si solo se quiere ver; «sí» para interactuar) → en NetHunter KeX conectar a localhost:1 (ID 1, puerto 590X) con la contraseña puesta; dejar el proceso corriendo en Termux.
- **Límites honestos del «sin root»**: no se pueden usar las apps dedicadas de NetHunter ni cierto hardware — esas instalaciones **sí requieren root** («complicado de abordar en un solo video», queda para otro). Tampoco recomienda cerrar sesión/salir de Termux sin más durante la sesión.

## Notas críticas

- Marco de hacking ético declarado con aviso de responsabilidad; contenido técnico correcto y reproducible. Título correcto pero matizable: es «sin root», no «sin Termux» (usa Termux). Garbiñeos normalizados solo aquí: «Ned Hunter/Cali Linux»=NetHunter/Kali Linux, «tiendita»=F-Droid, «Termox»=Termux, «KEX/Kcks»=KeX, «palomear/palomita»=marcar/casilla, «BNC»=VNC.

## Cruces

- Par móvil directo con WL-808 (Linux en Android sin root — la otra vía, sin Termux) y tangencial con [[self-hosting]] (el teléfono como equipo portable de cómputo); el aviso de responsabilidad lo alinea con el marco «hacking ético» (sin página propia aún). Umbral alcanzado: página nueva [[android-como-linux]] creada en la consolidación T50 relevo 2 (WL-808+811, ×2).
