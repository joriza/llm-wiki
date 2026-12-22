# WL-1277 — La IA te va a reemplazar pero aún podés hacer ESTO (Soy Dalto)
![Thumbnail](https://i.ytimg.com/vi/kCGV1yt-54o/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-03-la-ia-te-va-a-reemplazar-pero-aun-podes-hacer-esto.md (YouTube kCGV1yt-54o, canal Soy Dalto, 2026-12-03, es con subs automáticos, 14:35).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — arquitectura práctica de tres agentes de programación + fuente de la verdad; sección de fundamentos candidata a futuro-programacion/.

## Qué es

Continuación del video previo de Dalto («la IA te va a reemplazar»): cómo programar con IA si empezaras hoy. Asume el reemplazo como dato y propone un sistema concreto de trabajo: fundamentos + fuente de la verdad + tres agentes (programador, centinela, verificador). Con un bloque patrocinado (CodeRabbit Secure) que aquí se excluye salvo la mención funcional del «centinela».

## Conceptos clave

- **Aprender los fundamentos primero**: sin entender el código, la IA toma decisiones que no sabés que estás tomando. No hace falta ser senior (5 años de carrera + experiencia); los fundamentos se aprenden en ~3 meses de práctica: HTML/CSS, JavaScript, Node, SQL, Docker, HTTP vs HTTPS, deploy, VPS vs hosting compartido vs dedicado, SSH.
- **Fuente de la verdad (single source of truth)**: una wiki del negocio/proyecto con un `index.md` gigante que enlaza cada regla, rol, permiso, lógica de negocio y módulo a su archivo. Inmutable: define cómo funciona todo. Razón práctica: ahorrar tokens — aunque la ventana de contexto llegue a 1M o 10M, meter todo el contexto en cada tarea sigue siendo caro.
- **Arquitectura de tres agentes** (práctica que atribuye a gente del evento de Anthropic):
  - **Agente programador**: escribe y modifica código leyendo la wiki; respeta manual de marca, estética y consistencia. Puede ser reemplazado por uno mismo dando los cambios.
  - **Agente centinela**: corre 24/7 (o a demanda) buscando bugs, avisa y propone cambios que se propagan al código, a la wiki y al repo.
  - **Agente verificador**: filtro final — contrasta cada cambio del programador y del centinela contra la wiki y las pruebas antes del deploy; si detecta conflictos, manda correcciones y exige reverificación.
  - Más un **repo privado** (GitHub) como backup. «Tres agentes y una fuente»: el sistema completo con el que, según Dalto, trabajan los «titanes» y casi nadie más.
- **Código con IA es más inseguro**: estadísticamente el código generado con IA es más vulnerable que el hecho a mano; la misma tecnología facilita los ataques — por eso el patrón centinela/verificador importa (segmento donde encaja el sponsor).
- **Lógica de negocio y ética**: la IA no reemplaza el criterio de dominio; para negocios sensibles (salud, medicina) hay que juntarse con especialistas — «el criterio humano todavía» (su chiste: «en 2028 nos reemplazan a todos, por ahora no»).

## Relacionado

- Par directo con el dominio agentes-de-codigo de la wiki: la wiki como fuente de la verdad es exactamente el patrón de repos de conocimiento (AGENTS.md/index) que usa esta wiki.
- Cruza con WL-1279 (Slezak): ambos coinciden en que el criterio humano y los fundamentos siguen siendo la variable crítica en 2026-2027.
- Contrasta con WL-1275: el «cómo aprende la IA por dentro» vs el «cómo trabajar con ella por fuera».
