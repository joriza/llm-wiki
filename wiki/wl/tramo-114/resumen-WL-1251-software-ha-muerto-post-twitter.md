# WL-1251 — "El software ha muerto": la verdad detrás del post que explotó en Twitter (Fazt)
![Thumbnail](https://i.ytimg.com/vi/pn-lBojduEs/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-13-el-software-ha-muerto-la-verdad-detras-del-post-que-exploto-en-twitter.md (YouTube pn-lBojduEs, canal Fazt, 2026-10-13, ES con subs automáticos, 13:29).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto futuro-programacion/** — debate sobre el futuro de la profesión con agentes de código (decisión en consolidación).

## Qué es

Análisis de Fazt del post viral «el software ha muerto»: la tesis de que ya no compramos software sino que cualquiera genera el que necesita al momento con IA. El autor opina que la frase elige «las palabras equivocadas»: lo que murió (o está muriendo) es **escribir código a mano**, no el software. Incluye bloque patrocinado de la plataforma de despliegue Synut, excluido aquí.

## Conceptos clave

- **Contexto del post**: el repo **Reverse Engineer Anything (REA)**, #1 en GitHub, da pautas y herramientas a un agente de código para decompilar programas (ej.: ingeniería inversa de la biblioteca del PS5). Y el proyecto **Arc Craft**: copias funcionales aceleradas de Photoshop, Premiere, Lightroom y de la suite de Microsoft (Word, Excel, PowerPoint, AutoCAD, FL Studio), en Rust. Sin prueba formal, Fazt sospecha de la técnica **clean room / Muralla China**: un agente decompila y genera especificaciones, otro agente escribe desde esas specs (técnica antigua, legalmente distinta de copiar).
- **«El fin de la programación»**: libro del CTO de InfluxData — escribir código manual y que otro humano lo revise «está muy cerca de su extinción». Con modelos frontera (Opus 5.5, GPT-6 Astra…) + guía técnica, se genera cualquier software en poco tiempo. Predice ~10 años más de código manual en organizaciones grandes por **inercia organizacional** (gobierno, banca, aprobaciones).
- **¿Y clean code?**: si el lector del código será una IA, los patrones orientados a humanos cambian. El propio autor de Clean Code responde: el código desordenado también hace lentos a los agentes. La respuesta de SpaceX (Lauren): se escribía código para otras personas; si lo lee/modifica una IA, las prácticas deben replantearse — con matiz de rendimiento.
- **Stack real de la era agéntica**: inferencia de IA + Hetzner (servidor de agentes y despliegue) + Cloudflare (almacenaje/escalabilidad) + backups. Con modelo frontera y conocimientos de desarrollo, ese stack basta para producir software propio.
- **Veredicto**: el software «está muerto» solo si vendes software a desarrolladores (que ya pueden generar el suyo). Fuera queda un mercado enorme sin digitalizar (clínicas con papel, gente en Excel): la barrera baja de generación es una oportunidad. La profesión siempre fue adaptarse; el conocimiento previo sirve para aprovechar ideas más rápido.

## Relacionado

- WL-1253: qué sigue importando cuando la IA escribe el código (diseño y medición).
- WL-1250: quién puede crear lenguajes/herramientas nuevas ahora (creador de Águila, en español).
