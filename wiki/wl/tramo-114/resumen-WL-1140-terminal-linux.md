# WL-1140 — 10 herramientas de la terminal que de verdad te sirven en Linux (xeyt)
![Thumbnail](https://i.ytimg.com/vi/LbcyTbM38zQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-15-10-herramientas-de-la-terminal-que-de-verdad-te-sirven-en-linux.md (YouTube LbcyTbM38zQ, canal xeyt, 2026-11-15, ES con subs automáticos, 14:40).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — herramientas de línea de comandos para Linux, uso diario, encaja en el dominio informático práctico.

## Qué es

Cuarta parte de la serie de herramientas de terminal del canal, esta vez enfocada en utilidades de **uso diario real** (no cosméticas), orientada a principiantes que llegan de Windows. Cada herramienta se presenta con su caso de uso e instalación en Arch (pacman), Debian/Ubuntu (apt) y Fedora (dnf).

## Conceptos clave

- **wttr.in** (servicio, no instalación): el clima en la terminal vía `curl wttr.in/<ciudad>`, con arte ASCII y pronóstico a 3 días; `?format=3` da una línea (útil para fastfetch o barras). Sin ciudad, geolocaliza por la conexión.
- **bat**: reemplazo de `cat` con resaltado de sintaxis, números de línea y marcas de cambios git; ideal para revisar configuraciones (.bashrc, hyprland.conf). Ojo: en Ubuntu el binario se llama `batcat`.
- **fd**: búsqueda de archivos con sintaxis simple frente a `find` (`fd término`, `fd -e pdf`); ignora por defecto ocultos y carpetas irrelevantes, con resultados más rápidos y limpios. En Ubuntu el paquete es `fd-find`.
- **trash-cli**: la más recomendada para principiantes — sustituye `rm` (borrado irreversible) por `trash-put`, mandando a la misma papelera del explorador de archivos; recuperación con `trash-list` y `trash-restore`, vaciado con `trash-empty`.
- **micro**: editor de terminal con atajos universales (Ctrl+S/C/V/Z/Q), soporte de mouse y colores; la alternativa a vim/nano cuando un tutorial dice «edita este archivo». Junto a trash-cli, las dos recomendadas para empezar.
- **atuin**: reemplaza el historial de la shell por una base de datos con fecha, directorio y estado de éxito/fallo de cada comando; buscador con Ctrl+R y sincronización opcional entre máquinas (funciona sin cuenta). Requiere una línea en .bashrc/.zshrc.
- **croc**: transferencia cifrada de archivos entre computadoras con un código de palabras (`croc send <archivo>` → `croc <código>`), sin USB ni nube; multiplataforma (Windows/Mac/Linux).
- **ouch**: compresión/descompresión universal con dos comandos (`ouch compress`, `ouch decompress`) que detecta el formato — adiós a memorizar flags de `tar` y `unzip`. Alternativa de instalación vía cargo (Rust).
- **nvtop**: monitor de GPU en tiempo real (uso, memoria de vídeo, temperatura, proceso); pese al nombre sirve para Nvidia, AMD e Intel — útil para diagnosticar juegos lentos o verificar que una exportación de vídeo usa la GPU.
- **topgrade**: unifica la actualización de todo el sistema (pacman+AUR, apt/dnf, flatpak, snap…) detectando lo instalado y pidiendo contraseña cuando corresponde, con resumen final de qué se actualizó y qué falló. En Arch solo vía AUR (paru/yay).

## Relacionado

- Serie del canal: parte 4 de sus herramientas de terminal (menciona Ranger, fzf, btop, cmatrix, toilet en anteriores).
- Complementa fuentes de self-hosting/ e informatica/ sobre Linux y línea de comandos; trash-cli/atuin/croc encajan con la línea de ergonomía CLI moderna (Rust, en su mayoría).
