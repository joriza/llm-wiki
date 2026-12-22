# WL-999 — Mi stack real de IA para programar: agentes, imágenes, cloud y más (Fazt)
![Thumbnail](https://i.ytimg.com/vi/tR632IiOxaY/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-23-mi-stack-real-de-ia-para-programar-agentes-imagenes-cloud-y-mas.md (YouTube tR632IiOxaY, canal Fazt, 2026-09-23, ES con subs automáticos, 26:34).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-uso-practico/** — inventario de herramientas reales de un desarrollador que trabaja con agentes de IA a diario.

## Qué es

Recorrido por el **stack diario de un desarrollador que trabaja con agentes de IA**: orquestación de agentes en terminal, harnesses (Claude Code, Codex, OpenCode, Pencil), asistentes, skills, gestión de tareas vía MCP, generación de imágenes y diagramas, y despliegue en nube. La idea de fondo: lo difícil ya no es generar código, sino **revisarlo, priorizarlo y confiar en él** (lo llama *gestión de cambios agénticos*, en el bloque patrocinado de CodeRabbit, excluido aquí salvo el concepto).

## Conceptos clave

- **Herder (orquestador de agentes)**: interfaz de terminal para administrar múltiples sesiones de agentes (Claude Code, Codex, OpenCode) en paralelo. Modo *detach* (las sesiones sobreviven al cerrar/apagar), navegación con mouse (a diferencia de tmux), *spaces* para agrupar proyectos, aviso al terminar, plugins extensibles y mensajería entre sesiones. Consumo de recursos bajo — permite lanzar varios agentes a la vez.
- **Harnesses de código**: Claude Code como principal (modelos Claude solo ahí; suscripciones de 100–200 $ en uso real, la barata es una demo); Codex le gusta poco como CLI pero su suscripción se reutiliza desde otras herramientas y acumula límites si no se usa; **OpenCode** para modelos chinos (Qwen, DeepSeek — mejor reglas que los harnesses propios, suscripción desde 10 $, conecta modelos locales); **Pencil** como harness minimalista «que no trae nada» (sin MCP ni planificación por defecto, se extiende con plugins; va bien con GPT).
- **Hermes**: asistente de IA (no generación de código) que delega en herramientas de consola existentes (p. ej. Himalaya para correo); útil dentro de Herder como pestaña de «asistente» junto al agente de código.
- **Skills**: archivos Markdown que dan contexto y capacidad de ejecutar herramientas al agente. Ejemplo: **Playwright CLI skill** (Microsoft) para que el agente lance un navegador y pruebe la aplicación (vistas móviles, navegación) — no reemplaza el testing manual de interactividad compleja.
- **Gestión de tareas con MCP**: Notion o Linear conectados vía MCP para que el agente cree planificaciones, tableros y descripciones de tareas (demo: plan de un todo-app generado en ~45 s y escrito en Notion). Alternativa: sistema propio con CLI.
- **Imágenes y diagramas**: Hixfield (CLI multi-proveedor de generación de imágenes, de pago — útil para que el skill `/design` de Claude Code genere propuestas visuales reales en vez de imágenes de stock); Scalidraw (MCP de pago, en beta por suscripción) para diagramas de secuencia generados y editables en el navegador.
- **CLI de infraestructura**: GitHub CLI (repos y PRs desde el agente), Railway CLI + skills (despliegue sencillo, competidor de Vercel), AWS CLI (escala barata a cambio de complejidad y coste inicial), Azure CLI (`az`) para clientes del ecosistema Microsoft.
- **Terminal WezTerm**: open source, mantenida por una persona, multiplataforma (Windows/Linux/Mac con la misma config), rendimiento alto; recomienda la versión *nightly* por encima de la estable.
- **Coste oculto del multi-agente**: muchos proyectos en paralelo consumen mucha RAM (procesos en segundo plano, pruebas en navegador, builds simultáneos) — el recurso limitante del flujo ya no es el código sino el hardware y la revisión humana.

## Relacionado

- El panorama de harnesses/orquestadores encaja con el dominio frontera-industria-ia (cómo cambia el oficio de programar) y con ia-local (OpenCode + modelos locales).
- El problema de revisar PRs generados por IA (bloque CodeRabbit) cruza con la crítica de [[resumen-WL-1000-serverless-cuando-conviene]] sobre pagar por complejidad invisible: aquí, la confianza es el recurso escaso.
