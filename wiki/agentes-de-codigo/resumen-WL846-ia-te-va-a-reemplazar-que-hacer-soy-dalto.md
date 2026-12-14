# WL-846 — La IA te va a reemplazar pero aún podés hacer ESTO
![Thumbnail](https://i.ytimg.com/vi/kCGV1yt-54o/hqdefault.jpg)

- **Fuente original (raw)**: `raw/agentes-de-codigo/2026-12-03-la-ia-te-va-a-reemplazar-pero-aun-podes-hacer-esto.md`
- **Video**: https://www.youtube.com/watch?v=kCGV1yt-54o
- **Canal**: Soy Dalto (2.ª fuente — WL-694 DonWeb Cloud/Dalto; Dalto, divulgador argentino de programación)
- **Publicado**: 2026-12-03 · **Duración**: 14:35 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio**: `agentes-de-codigo/`

## Qué trata

Continuación directa de su video anterior (construyó un MVP de Trello con IA en 20 minutos — «el trabajo de mes y medio de tres programadores»): si la IA te va a reemplazar, así es como programarías con IA si arrancaras hoy. Receta completa: fundamentos primero, y luego el stack «3 agentes + 1 fuente de la verdad + repo privado».

## Contenido

- **Fundamentos primero (el consejo que duele)**: no hace falta ser senior, pero sin saber programar la IA «toma decisiones por vos que no sabés que estás tomando»; sus cursos gratuitos (Python 8 h, HTML/CSS 24 h, SQL, Docker) y la promesa de fundamentos en ~3 meses con práctica. Checklist: etiquetas HTML, CSS, JS, Node, deploy, VPS vs hosting compartido vs dedicado, SSH.
- **La fuente de la verdad (wiki como activo)**: toda la lógica de negocio escrita a mano — qué hace cada página, roles y permisos, reglas del negocio — en un **index.md gigante** que enruta a cada archivo; inmutable, es «las reglas de cómo funciona tu empresa». Motivo explícito: **ahorro de tokens** — aunque la ventana crezca a 1M o 10M, seguirá siendo cara; la wiki evita cargar todo el contexto cada vez.
- **Los 3 agentes**:
  1. **Agente programador**: lee código, sabe qué tocar y qué no, con la wiki como contexto (puede reemplazarse por humano con el mismo contexto).
  2. **Centinela**: corre 24/7 buscando errores/bugs, propone cambios que se propagan al código, la wiki y el **repo privado de GitHub** (backup).
  3. **Verificador**: recibe lo del centinela y lo del programador, contrasta contra la wiki antes de cualquier deploy — aprueba o devuelve con correcciones («capa más de seguridad, un filtro»).
- **Advertencia de seguridad**: el código hecho con IA es estadísticamente más inseguro que el hecho a mano — y la IA también facilita el ataque; mismo arma, doble filo.
- **Límite ético**: sin lógica de negocio y especialistas, no meterse en dominios sensibles (salud: «no podés crear una solución para pacientes sin juntarte con médicos») — «el criterio humano todavía cuenta; en 2028 nos reemplazan a todos, por ahora no».
- **Diagnóstico del ecosistema**: los «titanes» trabajan así; la gente que programa a diario «entra a Claude, escribe un par de boludeces y no hace más nada» — «práctica horrible».

## Notas críticas

- El patrón wiki-fuente-de-verdad + tres agentes es esencialmente el patrón LLM Wiki aplicado a desarrollo con agentes — el autor lo describe de forma independiente y operativa (index.md inmutable, enrutamiento por archivo, ahorro de tokens, agente verificador contra la wiki). La fecha (dic 2026) y la atribución «me junté con un tipo que fue al evento de Anthropic» lo presentan como práctica emergente de los grandes. Speculaciones sin base señaladas («en 2028 cagamos todos» es chiste recurrente del canal, no dato). Patrocinio CodeRabbit Secure (seguridad IA) incluido en el video y excluido del conocimiento — aunque su pitch coincide con el patrón centinela (nota de transparencia).

## Cruces

- **Núcleo [[agentes-de-codigo]]**: articulación completa del patrón multiagente programador/centinela/verificador — espejo de WL-710 (topologías multiagente) y WL-726 (SDD crítico, revisión por alineamiento); el «agente verificador contra la wiki» es exactamente el patrón LLM Wiki (cableado a la página del patrón). El argumento tokens-coste cruza [[paradoja-jevons-software]] (WL-722/732: «casino de tokens»). «Código IA más inseguro» ×1 (hilo seguridad-código-IA). Previsto agentes-de-codigo/.

## Cableado

Incluido en [[llm-wiki]] (sede canónica del patrón — la wiki como fuente de verdad del agente) y [[chris-tech]]-adyacente ([[agentes-de-codigo]] actualizado).
