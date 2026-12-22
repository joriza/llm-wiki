# WL-1186 — Así se arma un agente de código a tu medida con Pi (Fazt)
![Thumbnail](https://i.ytimg.com/vi/umfFbfApSAc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-24-asi-se-arma-un-agente-de-codigo-a-tu-medida-con-pi.md (YouTube umfFbfApSAc, canal Fazt, 2026-09-24, ES con subs automáticos, 49:30).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — tour completo de personalización del harness Pi (extensiones, skills, paquetes, MCPs).

## Qué es

Tutorial extenso sobre **Pi**, un **harness de código abierto y minimalista**: a diferencia de Claude Code, Codex u OpenCode, no trae nada incluido (sin subagentes, MCPs, permisos ni modo plan de fábrica) y todo se añade vía extensiones, lo que da control total para armar un agente a medida. Funciona con cualquier proveedor (~40 vía API; suscripciones de OpenAI, Anthropic, Kimi, OpenRouter, GitHub Copilot, xAI vía `/login`).

## Conceptos clave

- **Modelos y esfuerzo**: `/model` lista los modelos de cada suscripción; Ctrl+P rota entre ellos, Ctrl+S fija el por defecto, y `/scope models` filtra cuáles aparecen en el selector. El "grado de esfuerzo" (min/medium/high/max) se cambia con `/thinking` o con Shift+Tab sin cambiar de modelo.
- **Custom prompts vs skills**: los *prompt templates* (`/review-react`) son snippets markdown que se invocan manualmente; los **skills** se cargan solos cuando la tarea coincide (se leen de `~/.pi/agent/skills` y del estándar `~/.agents/`, compatible con skills de Claude Code/Codex). Catálogo en skills.sh; instalación global o por proyecto.
- **Extensiones**: Pi está hecho en TypeScript y sus extensiones también se escriben en TS — el propio agente las genera (banner ASCII al iniciar, directorio actual en la UI, confirmación al borrar archivos). Se listan y borran desde el propio chat.
- **Paquetes**: empaquetan extensiones + skills + prompts + temas; `pi install <paquete>`. Ejemplos: *calm* (oculta la verbosidad de las herramientas, modos on/thinking/off), un task-list estilo Claude Code (~68k descargas/mes), un paquete de planificación, y el paquete de **MCPs** (Pi no soporta MCP nativamente). Nota del autor: mucha funcionalidad de MCP se logra igual con skills + CLI, que consumen menos tokens.
- **Contexto y sesiones**: archivos `AGENTS.md`/`CLAUDE.md` como reglas de proyecto (mejor cortos: se cargan en cada pregunta); sesiones nombrables (`/name`), almacenadas como JSONL en `~/.pi/agent/sessions`, con `/tree` para volver a un punto histórico, `/fork`, `/clone` y `/compact` (el % de contexto lleno visible abajo; a partir de ~70-80% el modelo responde peor).
- **Demo integral**: skill Playwright CLI en modo headed para testear la app; skill propio "tester-deploy" que testea + commit/push o resume opciones si falla; MCP de TestSprite (testing en la nube con IA, panel web con videos de cada test y PRD del proyecto) configurado por el propio agente.

## Relacionado

- La propia wiki de este proyecto se mantiene con pi — fuente directamente aplicable al harness en uso.
- Par con los videos de harness/agentes de código ya en la wiki (comparativas Claude Code/Codex/OpenCode y skills).
