# WL-1102 — Ya nadie escribe código. El trabajo real es otro (Fazt)
![Thumbnail](https://i.ytimg.com/vi/QoTuEx4J-DA/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-09-ya-nadie-escribe-codigo-el-trabajo-real-es-otro.md (YouTube QoTuEx4J-DA, canal Fazt, 2026-10-09, es con subs automáticos, 22:12).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto futuro-programacion/** — ensayo sobre el cambio de la ingeniería de software en la era del vibe coding.

## Qué es

Reflexión de Fazt sobre un post viral (~8M de vistas) de un ingeniero de una gran empresa: su equipo produce todo (specs, código, tests, PRs) con Claude Code, nadie revisa nada, la gente trabaja 12-13 h/día «solo para presionar Enter». La tesis del video: **generar código ya no es el trabajo; mantenerlo sí**.

## Conceptos clave

- **Generar ≠ mantener**: cualquier persona puede pedirle a un agente un clon de Adobe o un compilador de TypeScript en Rust en horas; el trabajo real está en las mejoras continuas, verificar PRs y responder issues. El propio autor del clon de Adobe admitió «no planeo mantenerlo, Claude lo hará» — el vibe coding del vibe coding.
- **Ejemplos citados**: proyecto *CraftingApps* (clon de la suite Adobe por reescritura, no ingeniería inversa; buena idea pero no usable, puro «AI slop»); el compilador de TypeScript en Rust de Theo (T3) es más rápido que el oficial, pero a «¿lo vas a mantener?» responde «probablemente no»; Bun Shell/Bun check de Jared Sumner sigue siendo más rápido porque es un experto que dedica su vida a compiladores.
- **La IA también revisa**: frameworks de testing para agentes (mezclan pasos deterministas de código con instrucciones en lenguaje natural); PRs generados por IA que reciben revisiones de otra IA (Copilot en GitHub, CodeRabbit). System76 bloquea explícitamente PRs/reports generados por IA en Pop!_OS/Cosmic para no ahogar a sus mantenedores.
- **DHH y el extremo opuesto**: promueve el vibe coding total en Omarchy (automatización de revisión, financiación de Meta/SpaceX con acceso a tokens de Grok).
- **Etapas del duelo** (post de DHH): negación → ira → negociación → depresión → aceptación; el creador de Minecraft («no usaré vibe coding») acabó admitiendo que lo disfruta. Recomendación: llegar a la aceptación, los modelos frontera (Opus 5.5, GPT-6) no se van.
- **Costo real de los agentes**: las suscripciones de $20 no alcanzan para un proyecto; en la práctica los modelos frontera cuestan desde ~$100/mes. Los modelos abiertos/privativos llegarán a local, pero para entonces los grandes harán cosas más complejas.
- **Conclusión práctica**: sí vale la pena estudiar código, pero para **entender lo que se genera** (redes, diseño de sistemas, algoritmos, seguridad), no para escribirlo a mano. El vibe coding sirve para apps pequeñas; gobiernos, clínicas y bancos necesitan ingeniería real y diseño de sistemas.

## Relacionado

- Cruza con WL-1105 (mismo canal, misma semana: clones de Adobe y decompilación accesible con agentes).
- Previsto dominio futuro-programacion/ — dialoga con la línea de «futuro del desarrollo» de la wiki.
