# WL-808 — Install Linux on Android Without Root, Without Termux (2026)
![Thumbnail](https://i.ytimg.com/vi/WICZCLT2dlE/hqdefault.jpg)

- **Fuente original (raw)**: `raw/general/2025-02-27-install-linux-on-android-without-root-without-termux-2026-rootless-linux-install.md`
- **Video**: https://www.youtube.com/watch?v=WICZCLT2dlE
- **Canal**: Tech Jarves (1.ª fuente del canal)
- **Publicado**: 2025-02-27 · **Duración**: 06:06 · **Idioma**: en (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: general/ (tutorial móvil)

## Qué trata

Micro-tutorial (6 min): instalar un escritorio Linux completo en un Android **sin root y sin Termux**, mediante una app de pago con prueba (nombre ASR no confirmado: «noon desktop» — posibles candidatas reales: Andronix/UserLAnd; señalado).

## Contenido

- **Instalación**: descargar la app (conTrial: «continue trial»), pulsar el icono Linux y esperar la descarga de la imagen; ajustes: arrancar Linux a pantalla completa, opciones generales de arranque.
- **El fix clave — Phantom Process Killing**: Android mata procesos en background y tumba la sesión de Linux. Solución: activar opciones de desarrollador → depuración inalámbrica (requiere Wi-Fi), copiar el **número de puerto** de Wireless Debugging (ej. 37303) e introducirlo en la app — con eso la sesión queda conectada vía ADB wireless y Android deja de matarla.
- **Uso**: lanzador limpio tipo escritorio; terminal con **neofetch** para verificar el sistema; gestor de paquetes para instalar lo que se necesite «como en un desktop Linux completo»; **Firefox preinstalado** para navegar/ver YouTube.
- Cierre: tema de iconos, estilo de cursor y personalización de UI; sin riesgos de root ni «hassle de Termux».

## Notas críticas

- El nombre de la app queda como **no confirmado por el ASR** — verificar en descripción del video antes de citar. Marco promocional leve (app de prueba); demo verificable con neofetch. Sin patrocinios de terceros.

## Cruces

- Par móvil con el hilo Linux/escritorio del tramo (WL-756/776/789) y tangencial con [[self-hosting]] (un teléfono como terminal Linux portátil); umbral alcanzado con WL-811: página nueva [[android-como-linux]] creada en la consolidación T50 relevo 2. Candidata pendiente: 2.ª fuente del truco ADB-wireless contra phantom processes (×1).
