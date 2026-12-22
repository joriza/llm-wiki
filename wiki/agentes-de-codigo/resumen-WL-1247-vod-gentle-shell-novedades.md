# WL-1247 — Lo de hoy es una cosa de locos, yo que vos entro (Gentleman Programming Vods)
![Thumbnail](https://i.ytimg.com/vi/3Oxlzhk3pXA/hqdefault.jpg)

- **Fuente original**: raw/agentes-de-codigo/2026-10-08-lo-de-hoy-es-una-cosa-de-locos-yo-que-vos-entro.md (YouTube 3Oxlzhk3pXA, canal Gentleman Programming Vods, 2026-10-08, ES con subs automáticos, 114:36).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/**

## Qué es

VOD largo (casi 2 h) del canal presentando la nueva versión de **Gentle Shell**, su arnés de desarrollo asistido por IA, construido sobre **pi**. Recorre el conjunto de herramientas del ecosistema (Gentle Shell como agente, Gentle AI como instalador y capa de revisiones, Engram como memoria persistente — con cambio de nombre anunciado) y los benchmarks contra Codex vanilla.

## Conceptos clave

- **ODD (Organic Driving Development)**: el arnés crece en complejidad solo cuando la tarea lo exige; tareas chicas las hace el orquestador directo (equivalente a Codex vanilla pero con buenas prácticas); tareas grandes generan un documento de spec que los subagentes **leen directamente** (en vez de que el orquestador lo retransmita) — ahorra output tokens y evita pérdida de contexto por resúmenes.
- **Workflow**: explora antes de proponer, resuelve dudas, clasifica el tamaño del problema, documenta la petición (reemplazo del SDD «bien hecho»), implementa con seguimiento y cierra; un commit por unidad de trabajo con test y docs; pasado el umbral (~400 líneas), PRs encadenadas.
- **Subagentes en background**: solo tres roles (explorador, worker, verify — hasta 5 writers en paralelo, conversables y cancelables); jobs en background para monitoreo/CI; UI integrada (diffs de Git, paleta de comandos, modo yolo con consentimiento para commits/push/PR, temas, modo beam).
- **Benchmark contra Codex vanilla**: tarea grande baja de ~97 min y costo alto a **19–34 min**; Codex dejaba bugs como correctos (monto vacío), tocaba archivos que nadie pidió y no escribía test; el verify mejorado es solo lectura (darle herramientas duplicaba los falsos positivos) y el agente participa en la verificación.
- **Contra la receta «orquestador potente + worker barato»**: «corten esa idea» — según sus mediciones, delegar menos es mejor; con un solo modelo eficiente (B4 flash) el costo bajó a la mitad y los tiempos también. «Token barato no es trabajar barato».
- **Detalles varios**: regla de idioma (comunicación en argentino/neutro, código y docs en inglés), code graph, acceso web, perfiles de modelos (Anthropic/OpenAI/locales vía suscripción open source), instalador desde Gentle AI, ~711 issues abiertas en Gentle AI, soporte Windows artesanal. La segunda mitad del VOD son demos en vivo de Gentle Dots (asistente con permisos humanos) y Q&A con el chat.

## Relacionado

- Par con WL-1245 (mismo canal y día): la tesis del fin del código manual aplicada a su propio arnés.
- Línea agentes-de-codigo/ de la wiki (harnesses, orquestador/subagentes, ODD vs SDD).
- Cruza con WL-999 (stack de IA para programar): comparativa de harnesses desde el lado del usuario.
