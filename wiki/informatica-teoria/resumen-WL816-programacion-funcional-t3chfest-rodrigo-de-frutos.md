# WL-816 — ¿Qué demonios es la programación funcional? (Rodrigo de Frutos | T3chFest 2018)
![Thumbnail](https://i.ytimg.com/vi/hzy4_K25h3U/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica-teoria/2018-03-09-que-demonios-es-la-programacion-funcional-rodrigo-de-frutos-t3chfest-2018.md`
- **Video**: https://www.youtube.com/watch?v=hzy4_K25h3U
- **Canal**: T3chFest (1.ª fuente del canal; charla de la universidad UC3M; ponente: Rodrigo de Frutos, full stack developer, podcast de programación funcional)
- **Publicado**: 2018-03-09 · **Duración**: 44:33 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica-teoria/ (paradigmas)

## Qué trata

Charla divulgativa que desarma los tópicos de la programación funcional (FP) sin caer en la teoría de categorías: qué es, sus conceptos nucleares, por qué está «de moda» y cuándo usarla.

## Contenido

- **Definición operativa**: estilo que evalúa funciones altamente componibles **evitando estados y datos mutables** — y la promesa: los patrones se apoyan en matemáticas, «lo único fiable en esta vida».
- **Conceptos nucleares**: funciones como elementos de primera clase (pasables/retornables como variables) y **determinismo** («una función fija nunca te va a devolver algo diferente»); **lambdas** (funciones anónimas, el filter clásico); **closures** (función dentro de otra con acceso a su contexto, no desde fuera); **tipos** con dominios restringidos (notas 0-10: el tipo elimina comprobaciones), **type inference**, tipos suma/formas (círculo/rectángulo/hexágono → pattern matching exhaustivo: el compilador te avisa si falta un caso), **constructores de tipos** (Option/Promise como tipos paramétricos), y **typeclasses** (como interfaces que definen APIs genéricas — el ejemplo de la BD con dos comportamientos).
- **La ventaja central — inmutabilidad**: al eliminar el estado compartido desaparece la necesidad de semáforos/bloqueos para threads (anécdota del «tu hijo será programador funcional — no permite sobrescribir una función»); **transparencia referencial**: una función pura siempre puede reemplazarse por su resultado → testing trivial, paralelización libre («me da igual el orden porque son independientes»).
- **Técnicas prácticas**: **currificación** («purificar» funciones: elevar a exponente → generar familias de funciones parcialmente aplicadas; la BD inyectada por un lado y la consulta por otro); **recursión en tail call** (el compilador convierte el bucle — «no lo usarás en tu vida escribiendo a mano, pero pensar recursivo te hace pensar mejor»); composición como «código que es más fácil de mantener».
- **El «por qué ahora»**: la ley de Moore se acabó — los procesadores ganan núcleos, no GHz; el estado compartido es el enemigo del paralelismo y la FP lo elimina por construcción.
- **Honestidad sobre las monadas**: la teoría de categorías «es muy complicada» y el autor confiesa no haberla entendido a fondo; la versión práctica — `map` no es solo para listas: es un mecanismo genérico para aplicar una función «por dentro» de cualquier contexto (lista vacía no hace nada; Option sin valor devuelve vacío en vez de null — «para mí el que no tenga valor es equivalente a un error»).
- **Aplicación pragmática** (pregunta final del público): los frameworks front modernos (el ejemplo de React/Redux) ya trabajan con estado inmutable por debajo — hacer una copia del estado por ciclo y aislar la lógica de negocio de la vista: FP sin llamarla FP.

## Notas críticas

- Charla sólida y honesta (admite los límites de la teoría y los faltantes del ASR); audio 2018 con garbiñeos sistemáticos («la aprobación/población funcional»=la programación funcional, «landas/holanda»=lambdas, «pater machine»=pattern matching, «seis clases»=typeclasses, «extra de velo»=full stack developer, «Stein»≈Scala/F#?). Sin patrocinios (evento universitario).

## Cruces

- Cruza el dominio `informatica-teoria` (paradigmas), el hilo TypeScript/tipos (WL-789 tangencial), y el hilo FP/jq del tramo (WL-802 — jq como «SED+GREP+AWK funcional para JSON»); la inmutabilidad como fundamento del paralelismo cruza con el hilo data pipelines (WL-805). Candidata para consolidación: «FP pragmática: inmutabilidad y transparencia referencial» (×1).
