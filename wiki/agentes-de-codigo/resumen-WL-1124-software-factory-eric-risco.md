# WL-1124 — Programar con agentes ya no basta: monta tu Software Factory (Eric Risco | Inteligencia Artificial)
![Thumbnail](https://i.ytimg.com/vi/p6nnqerea7w/hqdefault.jpg)

- **Fuente original**: raw/agentes-de-codigo/2026-10-23-programar-con-agentes-ya-no-basta-monta-tu-software-factory.md (YouTube p6nnqerea7w, canal Eric Risco | Inteligencia Artificial, 2026-10-23, ES con subs automáticos, 17:21).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/**

## Qué es

Explicación de la arquitectura de «AI Factory» / «Software Factory» del autor: pasar de chatear con un agente (donde el cuello de botella eres tú, tengas 1 o 4 ventanas de Claude Code/Codex abiertas) a un pipeline repetible y auditable donde entran errores/issues/tareas y sale trabajo delegado. Incluye su factoría real montada sobre Sentry y su Content Factory para edición de vídeo.

## Conceptos clave

- **Definición**: una AI Factory es cualquier proceso **repetible y auditable** con IA dentro (analogía de la fábrica de coches: entra acero, sale coche, con máquinas intermedias que deciden). Tres tipos de paso: **código** (determinista), **agente** (razonamiento según el input) y **revisor humano** (aprobación).
- **El brain / memoria de contexto persistente**: pieza crítica. Sin contexto continuo el agente alucina o decide mal (ej.: haber elegido Postgres hace 3 meses y que el agente te proponga MySQL al optimizar). Cada decisión se registra en el brain y toda tarea nueva lo consulta antes de actuar — la misma lección que su arnés previo (RSC).
- **Su pipeline real**: entrada unificada (errores de Sentry, issues de GitHub, tareas por voz) → **spec writer** (Opus, estilo SDD, consulta el brain antes de escribir) → **builder** (Opus, rama nueva/worktree, TDD: primero test que falla, luego código hasta que pasa) → **4 revisores paralelos con contexto limpio y modelos distintos para evitar autocsesgo**: seguridad (Sol/Codex), UX (Sol), UI (Astra, entrenado para computer use), consistencia de código (Sonnet, tarea menos crítica) → **approver** (Opus) que buclea el feedback negativo al builder hasta aprobar.
- **Enrutado de riesgo**: un agente clasifica si el cambio es trivial (cambiar el color de un botón → PR directa a main) o crítico (backend, base de datos, core de negocio → aprobación humana por PR), reforzado con hooks/código que bloquea el camino rápido. Error de clasificación en tarea de base de datos = aplicación rota; por eso es tarea para modelo grande (Opus/Sol).
- **Ejecución en paralelo**: cada tarea tiene su identificador, rama y tests; no es una cola secuencial.
- **Democratización**: conectado a Slack, gente de marketing/ventas sin saber programar puede pedir landing pages o cambios de texto; la factory decide si requiere aprobación humana. Extensible a cualquier proceso de ordenador: su **Content Factory** edita sus vídeos (audio bruto → recorte de silencios/errores → transiciones → miniaturas → YouTube), y él aún revisa antes de publicar.
- **Contexto de industria que cita**: ingenieros de OpenAI con >1M líneas de código generadas sin escribirlas a mano; Stripe con >1.000 PRs en una semana hechas por agentes. Criterio: si haces algo más de una vez por semana y es revisable/auditable, es candidata a factory. Anuncia su proyecto open source «RSC factory».

## Relacionado

- Previsto agentes-de-codigo/: continuación directa de su «arnés de agentes» anterior; mismo eje brain/memoria persistente y TDD por agente.
- «Par con» WL-1123 (la vista del desarrollador individual al que la factory quita el trabajo repetitivo) y con las fuentes del tramo sobre orquestación multiagente y subagentes revisores.
