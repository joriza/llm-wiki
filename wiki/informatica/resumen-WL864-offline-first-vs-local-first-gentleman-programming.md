# WL-864 — Offline-first vs local-first: dónde vive el dato y por qué importa
![Thumbnail](https://i.ytimg.com/vi/KevETd53nmc/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-11-23-offline-first-vs-local-first-donde-vive-el-dato-y-por-que-importa.md`
- **Video**: https://www.youtube.com/watch?v=KevETd53nmc
- **Canal**: Gentleman Programming (2.ª fuente según censo — WL-813/812 precedentes; Alan, divulgación frontend con humor rioplatense; subtítulos MANUALES es-419)
- **Publicado**: 2026-11-23 · **Duración**: 09:26 · **Idioma**: es (subtítulos manuales)
- **Dominio**: `informatica/`

## Qué trata

Microlección técnica sobre dónde debe vivir el dato en una app: online-first (UI optimista + rollback) vs **local-first** (la base local en el centro), con demo RxDB en Angular, sync con checkpoints, resolución de conflictos como decision de negocio, límites honestos (CRDT no resuelve todo; el navegador puede borrar tu base local) y migraciones.

## Contenido

- **El problema con la analogía del restaurante**: online-first = mozo «chapelotis» que va a la cocina por cada pedido (round trip, latencia 100-200 ms; «la fibra es una bandeja más grande — no corta el pasillo hasta la cocina»); UI optimista = el mozo dice «sale la milanesa» y hace rollback si no hay («era la última cabrita, mil disculpas»); pero persistencia offline + cola de pendientes + reintentos + recuperación es otro nivel de complejidad — «ya no estás cambiando la UI, estás resolviendo persistencia y sincronización».
- **Offline-first vs local-first**: se superponen, no son opuestos — el primero foco en funcionar sin internet; el segundo pone la copia local en el centro; el servidor pasa a papel de intercambio y coordinación de reglas que no se resuelven solas en cada dispositivo.
- **El protocolo (dos ideas)**: **checkpoint** («pasame qué cambió desde la comanda 42» — no toda la historia) y **conflicto por estado esperado** (mando mi cambio junto con lo que creía que había; si coincide se acepta, si no, merge tipo Git).
- **La demo RxDB** (integración paga declarada y separada — «lo que opino es mío»): BD NoSQL de documentos JSON dentro del navegador, motor de sync que conserva el avance/reintenta/detecta conflictos; demo: apagar el servidor → sigue cargando pedidos, recarga y persisten, prende → aparecen en la otra tablet; backend propio sin ser RxDB (protocolo: traer cambios, mandar cambios, avisar novedades); «las reglas de negocio y la persistencia del servidor siguen siendo tuyas».
- **Romper la demo a propósito**: dos tablets tocan la misma mesa offline (agregar «sin sal» / pedir la cuenta) → el **Conflict Handler por defecto** conserva la versión del servidor y una edición se pierde; no es bug — la decisión de merge es del negocio («comparar con el estado anterior compartido» conserva ambas); **los CRDT** (Conflict-free Replicated Data Type) combinan operaciones con reglas definidas pero «no resuelven automáticamente todos los conflictos del negocio».
- **El límite conceptual (lo mejor)**: merge no crea otra mesa — «última mesa libre del sábado» con dos mozos reservando offline = dos familias para una mesa; **separa lo que podés anotar de lo que tenés que garantizar** (la reserva offline se prepara, no se promete confirmada; lo mismo stock y pagos; overbooking de aerolíneas como el mismo patrón); la confirmación necesita coordinación (operación atómica en el servidor).
- **Dos cosas que nadie cuenta**: (1) **el navegador puede borrar datos locales** — persistir en el dispositivo ≠ backup garantizado; lo no sincronizado queda expuesto; (2) **migraciones por dispositivo** — cambió el esquema, cada base actualiza aparte y conviven versiones de la app (RxDB da herramientas, las reglas de transformación son tuyas).
- **Cierre**: «la próxima vez que veas un spinner, preguntate: ¿esto tiene que esperar al servidor realmente?»

## Notas críticas

- Microlección técnicamente impecable para su formato: distinción conceptual correcta (offline-first ⊂ superposición con local-first), el mejor tratamiento de conflictos/sincronización eventual para audiencia general en español del corpus (checkpoint + expected-state + CRDT + «lo anotable vs lo garantizable» es exactamente la distinción que la literatura local-first hace), límites honestos (eviction del navegador, migraciones) y transparencia de patrocinio (RxDB integración paga declarada al inicio, demo separada de la opinión). La demo rompida a propósito es el mejor recurso didáctico. Sin garbiñeos relevantes (subtítulos manuales). Repo público prometido.

## Cruces

- **Núcleo [[gentleman-programming]]** (entidad ×2 a actualizar) — par directo con WL-806 (Proxx: otra lección técnica frontend de élite) y con WL-813 (Angular del mismo canal según censo). Hilo **local-first/dato-en-el-dispositivo** ×1: converge con la soberanía computacional del tramo (WL-843/847 — «dónde vive el dato» es la versión técnica de «quién controla tu máquina») y con [[self-hosting]]. La advertencia de eviction cruza [[almacenamiento]] (WL-777/821/822). Previsto informatica/.
