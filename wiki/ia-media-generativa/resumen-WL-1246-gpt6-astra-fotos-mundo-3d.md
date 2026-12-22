# WL-1246 — GPT-6 Astra convierte fotos en un mundo 3D que puedes recorrer (Fazt)
![Thumbnail](https://i.ytimg.com/vi/9a5eJ3nkB54/hqdefault.jpg)

- **Fuente original**: raw/ia-media-generativa/2026-10-08-gpt-6-astra-convierte-fotos-en-un-mundo-3d-que-puedes-recorrer.md (YouTube 9a5eJ3nkB54, canal Fazt, 2026-10-08, ES con subs automáticos, 12:13).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-media-generativa/**

## Qué es

Demostración de **GPT-6 Astra**, un modelo generativo orientado a contenido **3D**: a partir de fotos o screenshots genera escenas navegables que corren en el navegador (o se exportan a Blender). Todas las demos se hacen vía **Abacus AI**, plataforma multip modelo (suscripción desde 10 USD) que despliega las aplicaciones generadas y ofrece una máquina propia («Supercomputer») para desplegarlas y conectarlas con herramientas propias. (Aviso de afiliado en la descripción excluido del contenido.)

## Conceptos clave

- **Foto → mundo 3D navegable**: ejemplo principal con Zillow — pega la dirección y un prompt («crear modelo 3D de esta casa basado en las fotos, explorable, con modo tour»); el agente planifica tareas, descarga las imágenes de referencia, genera imágenes adicionales para lo que falta y produce un sitio con la casa recorrible room por room.
- **Iteración con más referencias**: la primera pasada tiene errores de escala (puertas, dimensiones); subiendo más fotos manualmente — porque el sitio bloquea el scraping directo — la segunda iteración mejora sustancialmente. Lección: la calidad depende de la cantidad/calidad de referencias.
- **Videojuegos en un prompt**: un juego de carreras 3D en los Alpes sale jugable tras ~20 minutos de generación, a la primera (antes requería varias iteraciones de prompt); un **MOBA 3D** (estilo LoL/Dota) con torres, bots, assets, música y minimapa sale de un solo prompt — no es un juego terminado, pero sirve como base editable.
- **Educación 3D**: demo de **PC desmontable** (seleccionar y separar componentes con explicaciones) y **cuerpo humano** interactivo (capas de piel/músculos/órganos, índice por sistema, aislar el bíceps braquial) — útil para aprender visualmente sin depender de texto e imágenes 2D.
- **Corrección de prompts**: un RPG pedido sin especificar «3D» sale en 2D; hay que ser explícito, y cambiar de perspectiva puede requerir ajustar la jugabilidad.

## Relacionado

- Línea ia-media-generativa/ de la wiki (modelos generativos multimodales).
- Cruza con futuro-programacion/: la generación «a la primera» de juegos completos ejemplifica el cambio de oficio del programador.
- Complementa WL-999 (stack de IA para programar): mismo patrón de plataforma-suscripción multip modelo.
