# WL-1020 — 7 pasos para programar mejor con coding agents (return(GiS);)
![Thumbnail](https://i.ytimg.com/vi/dhkiC4Iq1eM/hqdefault.jpg)

- **Fuente original**: raw/agentes-de-codigo/2026-10-14-7-pasos-para-programar-mejor-con-coding-agents.md (YouTube dhkiC4Iq1eM, canal return(GiS);, 2026-10-14, ES con subs automáticos, 27:32).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/**

## Qué es

Guía de método de trabajo con agentes de código (Codex, Copilot CLI, etc.) en 7 pasos, aplicable a cualquier agente, demostrada sobre un repo pequeño Next.js. Diagnóstico inicial: la gente pide cambios sin preparar el proyecto, sin explicar bien y sin revisar.

## Los 7 pasos

1. **Preparar el entorno**: conocer el proyecto antes de nada (qué es, cómo se arranca, cómo luce) y crear el `agents.md` en la raíz. Formato recomendado (del curso de Codex, ~49 líneas): project summary, archivos clave con descripción breve, development & validation (comandos de install/run/lint/format), guardarraíles y **definition of done** (lint + format + build). Todos los agentes tienen `/init` para un primer borrador.
2. **Planificar con modelo muy capaz**: usar el modo plan (presente en todos los agentes, también vía shift+tab en CLI) con un modelo "senior" (p. ej. Opus/GPT de gama alta); el plan debe generar las preguntas que faltan. Alternativa: la skill *Grill Me* de Matt Pocock (~300k estrellas en su repo de skills), un interrogatorio que produce una planificación rica.
3. **Implementar con modelo adecuado, no el mismo**: planificación ≠ implementación. Un modelo menos capaz con el plan detallado es más rápido y barato; el planificador puede orquestar subagentes y escalar a un modelo superior si el ejecutor no termina (ejemplo OpenAI: planifica Astra, delega en Sol/Luna según la dificultad).
4. **Revisar siempre**: revisión humana + revisión por IA. Antes de push: pedir al agente que pare y muestre los diffs en local; todos los agentes traen `/review` para revisar cambios locales o PRs.
5. **Entrega revisable**: toda PR con cuatro bloques — qué, por qué, cómo se probó, qué queda pendiente. Skill *Show Me* (también de Pocock) para acompañar la PR con diagramas del cambio; en cambios visuales, adjuntar capturas antes/después (GitHub CLI ya admite imágenes/vídeos).
6. **Nueva tarea, nueva sesión**: no inflar el contexto de una sesión con tareas no relacionadas; ralentiza y dispersa al agente.
7. **Instrucciones a nivel de usuario** (bonus): además del `agents.md` de repo, mantener instrucciones personales (`.codex`, `.copilot/instructions.md`, etc.) que aplican a todos los repos: avisar cuando la petición se sale del objetivo de la sesión y sugerir abrir nuevo chat; dejar que el planificador recomiende qué modelo implemente (no fijarlo en el archivo, porque cambia cada mes); verificar que la planificación queda registrada en un issue de GitHub con etiquetas adecuadas; crear branch propio con Conventional Commits; avisar antes de push para revisar en local; adjuntar evidencia visual en cambios de UI.

## Relacionado

- Núcleo del dominio agentes-de-codigo/ de la wiki: metodología de contexto (agents.md, sesiones por tarea, modelo planificador vs ejecutor).
- Par con las fuentes de flujo de trabajo con subagentes/orquestación y con WL-1021 (perfil del desarrollador en la era IA) del mismo tramo.
