# WL-1078 — Taller de Skills para Agentes de IA desde cero (Claude Code, OpenCode, Codex, Cursor…) (MoureDev by Brais Moure)
![Thumbnail](https://i.ytimg.com/vi/UGh6q6rKVM4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-10-taller-de-skills-para-agentes-de-ia-desde-cero-claude-code-opencode-codex-cursor.md (YouTube UGh6q6rKVM4, canal MoureDev by Brais Moure, 2026-09-10, ES con subs automáticos, 96:15).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — curso práctico sobre el estándar de Agent Skills y su uso en agentes de código (Claude Code, OpenCode, Codex, Cursor, VS Code/Copilot).

## Qué es

Curso de ~1,5 h sobre **Agent Skills** (el estándar originado por Anthropic, hoy abierto en agentskills.io): qué son, cómo crearlas, cómo usarlas en cinco agentes distintos y cómo instalar skills de terceros. Tesis: una skill empaqueta las instrucciones que uno repite una y otra vez a la IA («el libro de recetas» de una tarea), para armar a la IA (garantías/arness) y acercar su salida al flujo profesional.

## Conceptos clave

- **Anatomía mínima**: carpeta oculta `.agents/skills/<nombre-skill>/` con un único archivo obligatorio `skill.md` con frontmatter YAML (`name` — que debe coincidir con el nombre de la carpeta — y `description`) y cuerpo Markdown libre. La `description` es lo que el agente usa para decidir si invoca la skill automáticamente.
- **Invocación explícita vs automática**: con `/` (o `$` en Codex) se llama explícitamente; pero el valor diferencial es que el agente puede **inferir** que una skill encaja con el prompt y usarla sin que se le pida — algo que los comandos personalizados no hacen.
- **Skills avanzadas**: el estándar admite subcarpetas `references/` (reglas/requisitos), `assets/` (plantillas de salida) y `scripts/` (p. ej. tests Python que la skill ejecuta). El `skill.md` referenciía cada fichero y define procedimiento y comprobación final. Ejemplo del curso: `explain-code` (explicar código con nivel y foco) y `review-progress` (revisar el cálculo de progreso contra requisitos, ejecutando tests).
- **Ámbito proyecto vs global**: a nivel de proyecto la skill vive en el repo; a nivel global (carpeta de usuario, p. ej. `~/.agents/skills/`) se comparte entre proyectos, pero cada agente aún usa su directorio global propio (OpenCode: `~/.config/opencode/skills`; Claude Code exige `.claude/skills` — el creador del estándar es el que menos lo cumple).
- **Buenas prácticas**: crear skills solo para tareas **repetitivas** con método conservable; pocas skills — demasiadas degradan los resultados y explotan el contexto (hay estudios que lo muestran); preferir ámbito de proyecto; descripciones cuidadas (influyen en la selección automática); formato simple mejor que complejo.
- **Skills de terceros**: agregadores/gestores — skills.sh (de Vercel, con CLI `npx skills`), repos de Anthropic, GitHub y Matt Pocock (259k stars; su skill «grill me», 2ª más instalada, entrevista al usuario para construir mejor el prompt). Advertencia de seguridad: una skill es texto plano — leerla antes de instalarla, porque puede contener instrucciones maliciosas (exfiltrar ficheros o API keys).
- **Matiz de responsabilidad**: la IA es indeterminista y la skill no lo vuelve determinista ni sustituye la revisión humana — el programador sigue siendo responsable del código.

## Relacionado

- Complementa fuentes de agentes-de-codigo sobre Claude Code/OpenCode/Cursor (cursos de MoureDev citados en el propio video) y sobre MCP y archivos de instrucciones (reglas).
- Cruza con WL-1079 (verificar que el agente realmente carga el archivo de instrucciones) y con la discusión sobre delegación y fundamentos de WL-1081.
