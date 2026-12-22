# WL-1258 — Hoy! les vuelo la peluca, yo que vos entro (Gentleman Programming Vods)
![Thumbnail](https://i.ytimg.com/vi/_Ex50pLRnXY/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-26-hoy-les-vuelo-la-peluca-yo-que-vos-entro.md (YouTube _Ex50pLRnXY, canal Gentleman Programming Vods, 2026-10-26, ES con subs automáticos, 132:28).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — stream de desarrollo en vivo del ecosistema Gentle Shell/Engram: orquestación, ODD, contexto, UI de terminal.

## Qué es

Stream de ~2 h del Gentleman en el que anuncia y muestra en vivo **Gentle Design** (su alternativa a Claude Design), repasa mejoras de Gentle Shell, arregla la landing de gentlemanprogramming.com y la página de telemetría **con el propio agente**, y entrevista a una colaboradora de la comunidad («Sinlo») que viene armando temas/status bar/plugins para Gentle Shell. Es una fuente de primera mano sobre cómo está montado el flujo de trabajo agéntico del canal.

## Conceptos clave

- **Gentle Design**: alternativa a Claude Design que se usa desde cualquier agente y con cualquier proveedor (NAN, modelos locales, DeepSeek…). Escanea la aplicación, extrae estilos y genera un **system design** (colores, tipografía, espaciados, radios, shadows, componentes). Comentarios sobre el canvas que se envían al agente, que edita en tiempo real y marca implementado. Integrado con **ODD**: cada diseño queda asociado a la feature en el markdown de ODD.
- **Práctica de desarrollo**: «la landing está en Astro»; arregla espacios/scroll bugs mandando capturas al agente vía comentarios; verificación comparando implementación vs. diseño; pruebas en emulador Chrome/Android. Más de 69,9 millones de ejecuciones reportadas de Gentle.
- **Seguridad opsec del streamer**: cookies/sesiones fuera de la máquina en una partición virtual extraíble que solo se monta al hacer streaming (alias que lanza Chrome solo si está montado; al desmontar borra cookies y cierra); publicaciones automatizadas vía agente browser; limpieza de cookies al cerrar cada tab.
- **Contexto y subagentes**: al 15% de la ventana de contexto (~150k de 1M) delega escritores/subagentes para que el orquestador se mantenga limpio (**context rot**); el *backstop* distingue unidades grandes (delegar) de ediciones chicas (inline). La ventana efectiva de compactación la fija el proveedor (OpenAI avisa ~272k), no metas más «a mano» porque el modelo se degrada; la compactación acumula resúmenes de resúmenes.
- **Engram como memoria**: detección de compactación → summary guardado → nueva sesión con `memory context` que reconstruye el estado; handoff como alternativa a compactar.
- **Renders de terminal (con la invitada)**: la status bar va abajo porque la terminal re-renderiza línea por línea; todo elemento dinámico arriba multiplica re-renders y hace lenta la UI (lección de la v1 de Gentle Shell, que tenía todo «vivo» a la derecha). Colores de lint por lenguaje son caros; themes/UX a integrar en Gentle Shell (status placement, tabs de git, worktrees en el grafo, perfiles/modelos, alertas de cuota 5h/semanal, stats de sesión).
- **Worktrees para subagentes**: Gentle Shell usa worktrees de git para que los subagentes no se pisen los archivos entre sí.
- **Comunidad/plan**: workshops pagos y exclusivos por tema (seguridad agéntica, automatización) para retribuir a los mantainers; disciplina de enseñanza «deja que la persona haga y rompa» antes de intervenir.

## Relacionado

- Complementario a [[resumen-WL-1256-crear-agente-ia-strands]] (mismo tramo): ahí se construye un agente mínimo desde cero; aquí se ve el harness completo en producción.
- Línea de agentes-de-codigo/ de la wiki: ODD, orquestador/subagentes, worktrees, contexto y memoria persistente.
