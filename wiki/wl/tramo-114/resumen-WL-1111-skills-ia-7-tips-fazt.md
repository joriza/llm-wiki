# WL-1111 — Así creo skills de IA que realmente uso todos los días (7 tips) (Fazt)

![Thumbnail](https://i.ytimg.com/vi/oZTXrgHRi-k/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-13-asi-creo-skills-de-ia-que-realmente-uso-todos-los-dias-7-tips.md (YouTube oZTXrgHRi-k, canal Fazt, 2026-10-13, ES con subs automáticos, 19:45).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — metodología práctica para escribir skills propios para agentes de código.

## Qué es

Guía práctica de Fazt sobre **crear skills propios** (archivos de instrucciones Markdown reutilizables por cualquier agente: Claude Code, Codex, Cursor, agentes open source) en vez de solo instalarlos. Demuestra en Claude Code la carpeta `.claude/skills/`, los comandos `/skill`, `/reload-skills` y el uso con Playwright CLI / Chrome DevTools para controlar el navegador. (Incluye patrocinio de Sinut, excluido del resumen.)

## Los 7 tips

1. **Skills mínimos y legibles**: pedirle al agente un skill directo produce 100 líneas infladas; instruir "reducílo a los pasos pedidos, sin explicar lo obvio, genérico, sin textos redundantes" da un Markdown de 7 segundos, fácil de editar y extender.
2. **Modulares**: un skill por tarea (browser test, code review light, ship, diagrama). Dividir skills que hacen dos cosas; evitar encadenamientos internos salvo un skill orquestador ("prueba completa" que invoca a los otros en orden).
3. **Automatizar tareas repetidas enseñándole los pasos en vivo**: ejecutar el flujo una vez (abrir Hacker News, filtrar IA/agentes, generar reporte HTML) y pedir que anote los pasos como skill reutilizable con URL variable; para uso personal es más genérico que web scraping.
4. **Dar herramientas al agente**: FFmpeg (audio), MCPs de DaVinci Resolve/After Effects (video), descargadores de YouTube — el skill encadena herramientas que el agente no tiene por defecto; flujos tipo N8N sin N8N.
5. **Plantillas en `assets/`**: guardar formatos HTML dentro del skill para que la salida sea siempre igual; referenciarlas por nombre según el tipo de reporte.
6. **Restricciones explícitas**: en cada skill, reglas como "nunca merge ni push a main; push a la rama actual y PR" — más fácil de auditar en skills pequeños y separados.
7. **Versionar**: los skills de proyecto viajan con el repo (commit y clone); los globales viven en una carpeta `dotfiles` en GitHub y se sincronizan a `~/.claude/skills/`, `~/.codex/` etc.

## Relacionado

- Mismo canal que [[resumen-WL-999-stack-ia-programar-fazt]] (stack de IA para programar).
- Par directo con la línea agentes-de-codigo/ de la wiki: skills como alternativa liviana a flujos tipo N8N; cruza con fuentes sobre MCP y extensión de capacidades de agentes.
- Nota: la wiki misma funciona con un patrón similar (instrucciones estructuradas por operación de ingesta/consolidación).
