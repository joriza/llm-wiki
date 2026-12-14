# WL-896 — El editor de 1991 que sigue humillando a VS Code
![Thumbnail](https://i.ytimg.com/vi/Poisgx74hoc/hqdefault.jpg)

- **Fuente original (raw)**: `raw/agentes-de-codigo/2026-12-01-el-editor-de-1991-que-sigue-humillando-a-vs-code-como-vim-hace-mi-vida-mas-facil.md`
- **Video**: https://www.youtube.com/watch?v=Poisgx74hoc
- **Canal**: Linux Maxxing (1.ª fuente del canal; es-ES)
- **Publicado**: 2026-12-01 · **Duración**: ~9:10 · **Idioma**: es (subtítulos automáticos es)

## Qué trata

El caso Vim-vs-VS Code contado desde la física de Electron: 30 ms y 17 MB vs los procesos de VS Code (ventana + GPU + servicios), con la historia de Vim/Vi (Bill Joy 1976, Bram Moolenaar 1991) y el argumento que «ningún vídeo de Vim te va a contar»: **«en 2026 ya casi nadie escribe código a mano — lo escribe la IA. El IDE gigante que lo hace todo está perdiendo el sentido»**.

## Contenido

- **La demo que abre**: cambiar una contraseña de un `.env` — VS Code: segundos esperando procesos; Vim: 30 ms y 17 MB. «Lo que hacés de verdad muchas veces al día: cambiar una variable de entorno, mirar un log — Vim ya está en la terminal en la que estás».
- **La física de Electron**: GitHub construyó Atom (2013) con HTML/CSS/JavaScript → **Microsoft sacó VS Code en 2015 montado encima de eso**; Slack, Discord, Obsidian también son Electron; «lo que pasa cuando abrís VS Code y miráis sus procesos: el principal, el de la ventana, el de la GPU…» — «y lo más triste es que VS Code es de las aplicaciones de Electron mejor hechas que existen».
- **Historia**: 1976 Bill Joy (luego Sun Microsystems) crea Vi — «todo está pensado para el teclado inglés; en el español la barra, los corchetes…»; 1991 Bram Moolenaar saca Vim para el Amiga y lo mantiene más de 30 años; la pregunta de Stack Overflow «cómo salir de Vim» tiene base real.
- **Los básicos que salvan vidas**: barra para buscar, dd para borrar línea, u para deshacer — «no hace falta saberse los 1000 atajos; para el 90 % de las cosas esto basta»; Vi está instalado en casi cualquier Linux — «el día que te toque arreglar un servidor por SSH, ahí no hay VS Code».
- **El argumento que ningún video de Vim te cuenta**: «durante años el gancho fue Vim te cambiará la vida como programador — pero en 2026 ya casi nadie escribe código a mano; lo escribe la IA»; lo que queda es cambiar variables de entorno, configuraciones, notas — «y aun así lo abro decenas de veces al día»; **«el IDE gigante que lo hace todo está perdiendo el sentido; si la IA escribe el código, ¿para qué necesitas un IDE gigante?»**.
- **El cierre**: «respeta tu RAM; tu procesador no ha sobrevivido a tantas actualizaciones de Windows para esto»; si me decís que tu VS Code con 70 extensiones vuela: «abre el monitor del sistema».

## Notas críticas

- El ensayo técnico más agudo del tramo: la crítica de Electron es correcta y verificable (procesos reales mostrados), la historia de Vim/Vi correcta (Bill Joy 1976, Moolenaar 1991, SO en teclado inglés), y el argumento central — **«el IDE gigante pierde el sentido cuando la IA escribe el código; lo que queda es cambiar configuraciones y ver logs»** — es la tesis más aguda del tramo 113 sobre el futuro del IDE post-IA. Cruza directamente con WL-871 (Software 3.0: el prompt es el programa) y WL-884 (Qwen en Xeon: la inferencia local sin gráfica). El tono es es-ES sin garbiñeos. Sin patrocinios.

## Cruces

- **Par directo con WL-871** (Chris Tech: Software 3.0 — «el IDE gigante pierde el sentido cuando la IA escribe el código» es la consecuencia práctica del «el prompt es el programa») y con WL-884 (Teo Tokens: la inferencia local sin gráfica — la filosofía «menos hardware, más eficiencia» es la misma). El «Vim ya está en la terminal» cruza con el hilo escritorio-servidor Linux (WL-756/776/779). Previsto agentes-de-codigo/ o informatica/.
