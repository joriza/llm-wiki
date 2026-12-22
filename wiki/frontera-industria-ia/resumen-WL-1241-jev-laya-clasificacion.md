# WL-1241 — ¿Qué es JEV? Y por qué fue destronado por LAYA (Tobias Simonetti | IA y Tecnología)
![Thumbnail](https://i.ytimg.com/vi/WKsRwtR1D3I/hqdefault.jpg)

- **Fuente original**: raw/frontera-industria-ia/2026-09-22-que-es-jev-y-porque-fue-destronado-por-laya.md (YouTube WKsRwtR1D3I, canal Tobias Simonetti | IA y Tecnología, 2026-09-22, es/subs automáticos es, 07:06).
- **Dominio**: `frontera-industria-ia/` — lanzamiento rival de dos modelos de clasificación (servicio cloud vs open source local) y su economía.
- **NOTA ASR**: los subtítulos automáticos mutilan los nombres (JEV ≈ "Shep", LAYA ≈ "LLaMA"/"Haya"); se normalizan según el título del video, no según el ASR.

## Qué es

Video de 7 minutos sobre una nueva categoría de modelo de IA: los que **no escriben texto, deciden**. Se les da un texto y un conjunto cerrado de opciones y devuelven la elegida con un nivel de confianza — nada de párrafos. Compara el servicio comercial **JEV** con el open source **LAYA**, que lo destronó en las tablas tres días después de su lanzamiento.

## Conceptos clave

- **Por qué son distintos**: al definir las opciones de antemano, el modelo **no puede alucinar** ni inventar; y al no generar texto, responde en **milisegundos** y cuesta casi nada. Caso de uso típico: clasificar 100 mensajes de WhatsApp diarios en pedido/consulta/reclamo sin querer una explicación en prosa.
- **JEV**: servicio en la nube de "Tape Safe AI" (fundador ex-OpenAI, 40 M USD levantados), lanzado el 15 de septiembre con lista de espera; se paga **por pregunta, no por palabra** (~42 USD por millón de palabras de entrada; dicen hasta 400x más barato que un LLM equivalente). La demanda explotó hasta tener que cerrar el registro («no tenemos plazas disponibles»).
- **LAYA**: publicado 3 días después por otra empresa. Gratis y open source (licencia Apache 2.0), corre **en tu computadora** — los datos de los clientes no salen de la máquina — y es chico: **322 millones de parámetros**, por eso anda en hardware común. Distinción central del video: **JEV es un servicio (te lo pueden pausar, encarecer o cerrar — ya pasó) y LAYA es un archivo que ya bajaste y es tuyo**.
- **Números (tablas del propio fabricante de LAYA)**: velocidad 32 ms vs 250 ms (~8x); en clasificación de noticias, emociones y tareas "normales" gana LAYA; confiabilidad x3 — **pero** de fábrica viene ~6x peor y ese margen es tras **recalibración manual**; y sin afinar para la tarea, la versión base acierta casi al azar (0,36 vs azar 0,31) — el 77% de la tabla es de una versión afinada con el propio examen. Conclusión honesta: «depende» — pocas opciones + datos propios → LAYA; muchas categorías + cero entrenamiento hoy → JEV.
- **Casos reales**: clasificar 100.000 filas en 40 s y 0,50 USD (con LLM: 32 min y 37 USD); filtrar 100 correos legítimos/fraudulentos en 1,5 s; clasificar 1.018 trabajos de investigación por 0,08 USD; revisión de código a 0,0071 USD por ítem, ~200x más barato que con un LLM grande. Patrón: no reemplazan personas, **mueven volumen** para que lo importante llegue rápido y barato a un humano.
- **Contraejemplo**: un bot de trading sin entrenar que operaba según las decisiones del modelo **perdió más de 30.000 USD**. El modelo no falló (rápido, barato, con su confianza declarada): falló usarlo sin entrenar y sin supervisión en decisiones donde el error cuesta dinero.

## Relacionado

- Cruza con las fuentes de costos de inferencia y modelos locales del tramo: misma tesis "lo barato/específico gana al generalista cuando la tarea es estrecha".
- Consolidación aplazada: concepto "modelos de clasificación vs generativos", entidad del sector (nombres a verificar por el garbiñeo del ASR).

**Cruces (consolidación tramo 114, 2026-12-22)**: [[modelos-de-decision-system-1]].
