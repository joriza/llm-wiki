# WL-884 — Probé Qwen 4 en un procesador de 16 $ (sin gráfica)
![Thumbnail](https://i.ytimg.com/vi/CoTI6x9UHqw/hqdefault.jpg)

- **Fuente original (raw)**: `raw/ia-local/2026-12-11-probe-qwen-4-en-un-procesador-de-16-sin-grafica.md`
- **Video**: https://www.youtube.com/watch?v=CoTI6x9UHqw
- **Canal**: Teo Tokens (2.ª fuente — WL-843; «Lo midié Junk GPU Lab, un canal pequeño, y los números no son míos»)
- **Publicado**: 2026-12-11 · **Duración**: ~28 min · **Idioma**: es (ASR; garbiñeos señalados: «IK»=ik_llama.cpp fork, «Qen»=Qwen, «Gemen»=Gemini)

## Qué trata

La continuación natural de WL-843: si el argumento era «guardá pesos y comprá 3090 usada», este video muestra la otra salida — **un Xeon E5-2690 v4 de segunda mano por ~16 $ mueve Qwen 4 (A3B, MoE) sin gráfica a ritmo de lectura en voz alta** (~14 tok/s). Tesis del giro: **«la gráfica de 8.000 € pierde contra la memoria; buscamos potencia cuando lo que hace falta es sitio»**.

## Contenido

- **El Xeon de 16 $**: chip retirado de servidores que renuevan cada pocos años (mercado de segunda); Qwen 4 A3B = MoE de Alibaba con **256 especialistas** de los que solo se activan ~8 + 1 fijo por token («un recepcionista que llama a 9 personas; las otras 240 se quedan quietas»), 40 capas; por eso un CPU viejo lo mueve — **solo se leen de memoria los especialistas elegidos**.
- **La pieza que lo hace posible**: el fork **ik_llama.cpp** (Ivan Kaurakov) — soporte completo solo CPU y CUDA, afinado para procesador; el 7 de diciembre le actualizaron la pieza para Xeon. La advertencia honesta: es un fork casero, no llama.cpp oficial.
- **Los números medidos** (por Junk GPU Lab, no por él): ~14 tok/s con DDR4 4 canales (ritmo de dictado lento); llama.cpp oficial: >100 prometidos → bajó a ~75 «solo cambiando software»; la prueba real manda sobre la teoría.
- **La lección estructural**: **ancho de banda de memoria > potencia de cómputo** para inferencia CPU de MoE — «media afición lleva meses pagando potencia cuando lo que le faltaba era memoria» (DDR3 vieja: «el coche que dicta despacio»); la analogía de la cocina (el cocinero corta en 1 s, pero si los ingredientes están lejos, la puerta de la cocina limita).
- **La comparativa de máquinas**: PC moderno 32 GB (2 canales, pierde contra 4 canales DDR4 viejo — «el chip moderno pierde contra el viejo y no por potencia»), el «chollo del año» que no carga el modelo (36 GB se le quedan grandes), Mac Mini M4 Pro 48 GB (memoria unificada; ~2.264 € reacondicionado — funciona muy bien), mini PC Ryzen DDR5 (caudal parecido con DDR5), y el ganador: **el mismo kit X99 chino con 64 GB** — «lo caro es la memoria porque lo que importa es la memoria; no hay máquina que dé tanto por lo que cuesta» + el dato macro: las fábricas van a la memoria para servidores de IA y esta generación vieja se produce cada vez menos.
- **El límite que el 19 no te cuenta**: para un informe largo el chip de 2016 sin AVX-512 se queda corto (>5 min por vuelta y cae); los agentes de programación («leer mucho, escribir poco» es al revés) van a 2 h por tarea en una pareja de tarjetas de servidor usadas. La prueba sin cartera: una semana de tus tareas reales.
- **La recomendación final**: el kit X99 64 GB para quien empieza (inferencia local baratísima, datos que no salen, consumo de luz bajísimo — «el PC tarda años en igualar la cuenta»); para agentes, hardware moderno; y la advertencia práctica de compatibilidad (configurar los canales de memoria correctos).
- **El eco de WL-843**: «hice la cuenta en voz alta en la cocina» — el mismo recurso narrativo del kit que no se compró.

## Notas críticas

- El mejor video técnico-práctico del corpus sobre inferencia CPU local: los números son de un tercero (Junk GPU Lab) citado con transparencia («los números no son míos»), la física del MoE explicada con la analogía del recepcionista/especialistas (coherente con WL-877), la comparativa honesta (incluyendo el fork casero y su advertencia), y la tesis «buscamos potencia cuando falta sitio» como contrapunto directo del «comprá la 3090 usada» de WL-843 — del mismo canal, evolución honesta de su propio consejo. Garbiñeos ASR señalados (IK, Qen). Sin patrocinios.

## Cruces

- **Par directo con WL-843** (mismo canal: del «comprá 3090 usada» al «Xeon de 16 $» — el canal evoluciona con honestidad) y con [[inferencia-local]]/[[jorge-marfil]] (el banco de pruebas de IA local medida contra el marketing — AirLLM de WL-781 es el mismo método «física + números contra el titular»). El MoE-recepcionista dialoga con WL-869 (MoE/parámetros activos) y [[llm-wiki]] (la wiki como ahorro de contexto = la misma tesis «lo que importa es la memoria/sitio»). Previsto ia-local/.
