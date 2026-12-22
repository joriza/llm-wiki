# WL-1233 — La IA resuelve un problema del Milenio: OpenAI y Navier-Stokes (Dot CSV Lab)
![Thumbnail](https://i.ytimg.com/vi/VKp60PuOzvI/hqdefault.jpg)

- **Fuente original**: raw/frontera-industria-ia/2026-09-09-la-ia-resuelve-un-problema-del-milenio-openai-y-navier-stokes.md (YouTube VKp60PuOzvI, canal Dot CSV Lab, 2026-09-09, ES con subs automáticos, 27:42).
- **Dominio**: `frontera-industria-ia/` — primera resolución declarada de un problema del Milenio por IA, con la polémica competitiva incluida.

## Qué es

OpenAI declara haber resuelto el **problema de existencia y suavidad de Navier-Stokes**, uno de los 7 problemas del Milenio del Clay Mathematics Institute (1 millón de USD cada uno; solo Poincaré, resuelta por Perelman en 2002, estaba resuelta). La IA encontró una **estructura de vórtice que se "espaguetifica"** acelerando su giro hasta una **singularidad**: valores infinitos donde la continuidad se rompe — es decir, la respuesta al problema es que NO todo fluido suave permanece suave para siempre. No lo logró GPT-6 Astra sino un **modelo interno** aún no lanzado, con **10.000 agentes concurrentes durante 88 horas** de cómputo masivo.

## Conceptos clave

- **Navier-Stokes**: ecuaciones que modelan dinámica de fluidos (oleoductos, túneles de viento de F1, turbulencias, clima). El problema pregunta si un fluido que fluye suavemente puede en tiempo finito desarrollar velocidades sin límite que rompan la ecuación.
- **Salto de capacidades**: benchmark interno de problemas matemáticos abiertos (donde los humanos están en 0%): GPT-6 Astra llega a ~15% en escala de test-time compute; el modelo interno alcanza 25% y casi 50% con más cómputo. Noam Brown habla del «momento Lee Sedol» vivido por matemáticos y físicos internos.
- **Polémica de plagio**: los matemáticos Tristan Buckmaster y Levent Alpoge (este último empleado de **Anthropic**) llevaban un año en el problema apoyándose en trabajos previos de los españoles Diego Córdoba y Luis Martínez-Zoroa; rumores veraniegos de que Anthropic había resuelto el problema empujaron a OpenAI a atacar los 7 problemas desde el 1-sep. OpenAI propuso una publicación conjunta excluyendo al matemático de Anthropic; ambos acusaron posible inspiración vía conversaciones con Codex, aunque las soluciones finales resultaron distintas y OpenAI niega acceder a datos de usuarios.
- **Impacto práctico limitado a corto plazo**: seguirá usándose la herramienta igual (analogía: hallar el prompt que rompe un LLM no cambia su uso diario), pero abre investigación sobre singularidades más realistas.
- La «luna» detrás del «dedo»: lo histórico es el método — cómputo masivo + agentes en paralelo resolviendo problemas abiertos en días.

## Relacionado

- Par directo con WL-1232 (Math Rocks: Claude y Riemann, 2-sep) — la misma semana con dos titulares de IA en matemática profunda.
- El video menciona la apuesta de 12CV: más de un problema del Milenio resuelto por IA en menos de 3 años.

**Cruces (consolidación tramo 114, 2026-12-22)**: [[ia-matematica-hitos]].
