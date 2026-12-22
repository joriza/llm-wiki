# WL-1274 — El editor de 1991 que sigue humillando a VS Code (Linux Maxxing)
![Thumbnail](https://i.ytimg.com/vi/Poisgx74hoc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-01-el-editor-de-1991-que-sigue-humillando-a-vs-code-como-vim-hace-mi-vida-mas-facil.md (YouTube Poisgx74hoc, canal Linux Maxxing, 2026-12-01, es con subs automáticos es, 09:15).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — herramientas de edición en terminal, arquitectura de software (Electron) y eficiencia.

## Qué es

Defensa argumentada de **Vim** frente a **VS Code** en 2026: no como IDE para programar 8 horas, sino como herramienta de ediciones de 10 segundos (configuraciones, logs, crontab). Tesis: VS Code es literalmente un Chrome empacado (Electron) y para micro-ediciones arrancar un navegador entero es desproporcionado; en la era de la IA que escribe el código, gana lo que abre al instante.

## Conceptos clave

- **Electron como raíz del bloat**: en 2013 GitHub tomó Chromium (+30M de líneas) + Node.js para hacer Atom; Microsoft montó VS Code encima en 2015. Cada app Electron (Slack, Discord, Obsidian, Signal, Notion) trae **su propio Chrome completo**; abrir VS Code lanza 13 procesos (ventana, GPU, extensiones, vigilancia de archivos, servidor de lenguaje) y ~1 GB para un archivo de 12 líneas, vs 30 ms y 17 MB de Vim.
- **El caso de uso real**: cambiar una variable de entorno o una contraseña de BD 20 veces al día; con Vim el editor ya está en la terminal donde trabajas — abrir, cambiar, salir, seguir, sin ratón ni ventanas. Los «10 segundos» sumados son la diferencia entre trabajar a gusto o querer tirar el portátil.
- **Ubicuidad**: vi está en el estándar POSIX; Debian/Ubuntu y Fedora/Red Hat traen Vim de serie, Alpine lleva el vi de BusyBox. En SSH no hay VS Code (su Remote SSH instalaría cientos de MB y un Node.js en el servidor de producción); en un sistema roto en modo recuperación o un contenedor pelado, el editor que tienes es vi — «más te vale saber salir de él» (`:q` / `:q!`).
- **Historia funcional**: Bill Joy escribió vi (1976) en un terminal ADM-3A — H/J/K/L son las teclas bajo la mano derecha en la fila home; todo Vim hereda esa filosofía de no despegar los dedos. Matiz: está pensado para teclado inglés (en español, barra/corchetes/llaves exigen Shift/AltGr). Bram Moolenaar lo mantuvo 30+ años gratis hasta su muerte en 2023, pidiendo donaciones para niños de Uganda; mientras, el editor «gratis» de Microsoft se paga en telemetría y RAM.
- **Mínimo viable**: modo normal (moverse) / inserción (i, Esc) / comandos (`:w`, `:q`, `:wq`); 4 extras — `/` buscar, `dd` borrar línea, `u` deshacer, `G` ir al final. 5 minutos de aprendizaje cubren el 90% de las ediciones de sistema.
- **Giro de 2026**: el gran argumento histórico (escribir código más rápido) perdió vigencia — la IA escribe el código y tú lo revisas. Las herramientas de IA que de verdad cambian el flujo (Claude Code, Codex, Gemini CLI) viven en la **terminal**; el IDE gigante pierde sentido cuando el editor es donde entras 1 minuto, no donde pasas 8 horas. Cursor, el editor IA de moda, es más Electron encima de Electron.

## Relacionado

- Dominio informatica/ (vim, terminal, self-hosting, administración de servidores).
- Cruza con [[resumen-WL-1270-bilinkis-ia-que-viene]] y la línea futuro-programacion/: la IA escribe el código y redefine qué herramienta importa.
- Eje self-hosting/ (SSH, contenedores, recuperación de sistemas).
