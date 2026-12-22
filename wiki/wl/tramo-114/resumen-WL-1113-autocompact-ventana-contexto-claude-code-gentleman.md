# WL-1113 — Inteligencia artificial: la verdad sobre el autocompact (y tips) (Gentleman Programming)
![Thumbnail](https://i.ytimg.com/vi/KeMRKkhLvEw/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-14-inteligencia-artificial-la-verdad-sobre-el-autocompact-y-tips.md (YouTube KeMRKkhLvEw, canal Gentleman Programming, 2026-10-14, ES con subs automáticos, 14:50).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — gestión de la ventana de contexto en Claude Code.

## Qué es

Explicación técnica de por qué la ventana de **un millón de tokens** de Claude Code no conviene usarla entera: el **context rot** (contexto que se «pudre») y el costo de reenviar toda la conversación en cada request. Recomienda configurar el autocompact en torno a **400K tokens** en lugar del ~967K por defecto, y explica cómo funciona la compactación por dentro.

## Conceptos clave

- **El modelo no tiene memoria**: cada turno reenvía system prompt, herramientas, CLAUDE.md, archivos leídos, outputs y mensajes. La ventana no es solo un límite de capacidad: es un **costo que se paga en cada mensaje**. El prompt caching abarata lo repetido, pero el caché vence (~1 hora en suscripción) y el primer mensaje tras una pausa reprocesa todo sin caché.
- **Context rot**: con 800K–1M de tokens acumulados el modelo relee archivos ya leídos, olvida decisiones iniciales y mezcla bugs; los propios equipos lo confirman — Anthropic (equipo Claude Code) sitúa el degradado entre 300–400K en el modelo de 1M; OpenAI limita Codex por defecto a 272K, justo **antes del escalón de precio** que duplica la entrada sobre 272K de prompt (y GPT-5.6 soporta >1M por API).
- **Autocompact por dentro**: buffer de reserva (~133K) → cuando la conversación llega a «ventana − buffer» dispara una request aparte que resume la historia (con caché caliente cuesta una fracción) → reemplaza el historial por un resumen estructurado (tareas, conceptos, archivos tocados, errores y fixes, pendientes; pierde el texto literal y outputs completos) → **reinyecta desde disco**: CLAUDE.md, memoria, plan, hasta 5 archivos releídos (máx. 25K tokens), reglas con path, y avisa a los subagentes en background para no duplicarlos.
- **La trampa de compactar poco**: cada compactación es una request que lee toda la conversación y pierde detalle fino. Caso documentado (Haiku 4.5, ventana 130K): una sesión bajó de $0,51 a $0,15 (−71%), pero una sola lectura grande que saltó de 9K a 126K terminó costando **3× más**. La ventana debe ser mayor que la tarea típica.
- **Hábitos recomendados**: `/context` para medir; fijar ventana según la tarea (400K como punto de partida para modelos de 1M); lo crítico en CLAUDE.md (<200 líneas), lo específico en skills; compactar a mano en pausas naturales con `/compact focus on ...`; `/clear` al cambiar de tema y `/rewind` para descartar un mal camino; investigación pesada en subagentes (sus archivos quedan en su ventana, a la principal vuelve solo el resumen); revisar `/usage` semanalmente.

## Relacionado

- Par con la línea de agentes de código de la wiki (Claude Code, subagentes, gestión de contexto).
- Cruza con el concepto transversal de ventanas de contexto y costos por token (consolidación aplazada).
