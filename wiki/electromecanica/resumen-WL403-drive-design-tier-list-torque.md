# WL-403 — Drive Design Tier List Ranked by Testing
![Thumbnail](https://i.ytimg.com/vi/WiQiPFEy-b4/hqdefault.jpg)

- **Fuente**: `raw/electromecanica/2026-09-04-drive-design-tier-list-ranked-by-testing.md` (`WiQiPFEy-b4`, https://www.youtube.com/watch?v=WiQiPFEy-b4)
- **Canal**: Torque Test Channel (1.ª fuente WL)
- **Publicado**: 2026-09-04 · **Duración**: 19:16 · **Idioma**: es-US (subtítulos automáticos)
- **Dominio previsto**: electromecanica (herramientas/sujetadores — pruebas instrumentadas de 1.ª mano)
- **Tramo**: 66 (relevo 6 de 12 del pedido L34)

## Qué trata

Comparativa **instrumentada** de geometrías de cabeza de tornillo (mismo tamaño, material y dureza), midiendo libras-pulgada con banco propio (varillas de precisión + llave dinamométrica digital + peso calibrado) hasta romper la cabeza o barrer la punta:

- **Phillips (#6, PH2)**: cede a 18,2 lb-in y se autoexpulsa (cam-out) por diseño — nació para no romper herramientas en línea de montaje; con fuerza hacia abajo llega a 26,85.
- **Cabeza plana**: 29,63 en laboratorio (la matemática del cam-out favorece al plano sobre Phillips), pero pésimo en la práctica: exige perpendicularidad perfecta y pierde toda eficacia descentrado — «no volveremos a probarlo para no inflar su ego».
- **Robertson (cuadrado)**: 32,32 — ganador en tamaños pequeños por proporción punta/rosca; su asiento cónico le quita la ventaja al crecer el tamaño (de ahí que solo exista hasta el nº 3).
- **Tri-wing**: diseñador anti-apertura (Nintendo), que pedían a McMaster-Carr; fuerte cam-out incluso en tamaño grande (54,7-55) — peor que Phillips con presión; se asocia al debate right-to-repair.
- **Torx T15/T25**: 38,15 y 95,17 — sin cam-out, ideal a impacto (absorbe martilleo en las caras laterales); su talón de aquiles es automoción con óxido (destruye puntas).
- **Torx Plus**: 44,72 (pequeño) y 96,4 (límite del portabrocas) — lóbulos rectos con vector de fuerza a 90° vs 15° del Torx; menos concentración de presión, herramienta y sujetador duran más. Nota comercial: renovación de patente sobre diseño mejorado.
- **Tamaños #10**: hexágono interno (proporción 65 % del diámetro) 78,25; PoziDriv 69,87 (menos cam-out que Phillips, mejora notable); JIS 57,9 ≈ Phillips (ambos fusionados en ISO 8764 — intercambiables hoy); Robertson 78,02; Torx seguridad 59,86 (agujero antimanipulación reduce material).
- **Lección central**: no es solo «diseño bueno vs malo» — la proporción punta/tamaño de rosca manda (un PH2 único para #6 y #10 anula al Phillips por construcción). Ranking final (≤ M5/#10): Torx/Torx Plus > Robertson > hexágono interno > Pozi > Torx seguridad > JIS ≈ Phillips > Tri-wing > (plano, fuera). Aplica a apretar: extraer tornillos oxidados es otra historia.
- Pentalobe excluido: sin tamaños estructurales disponibles para probar.

## Señales de calidad

- Prueba empírica de 1.ª mano con método declarado (banco propio, puntas S2 nuevas por medición, valores por pantalla) — lo mejor del canal; muestra pequeña y una sola repetición, sin estadística — señalado.
- Traducción ASR es-US con artefactos menores; cifras tomadas de los valores hablados.
- Cierre con autopromoción de videos hermanos — excluido de la síntesis.

## Cruces (consolidación diferida, L12)

- Cluster FAV/herramientas: [[resumen-WL273-app-rebt-electricistas]], [[resumen-WL361-obsolescencia-programada-focos-led-el-angelito]]; reparación y oficios: [[resumen-WL207-recableado-depto-paso-a-paso]].
- Metodología de prueba instrumentada → contraste con benchmarks IA (WL-333/248): misma lección de «una corrida, sin estadística».
- Torque Test Channel: candidato a entidad de canal (1.ª fuente).

## Consolidación (relevo 2 del pedido L35, 2026-11-16)

Consolidado en `electromecanica/` (herramientas/sujetadores, prueba instrumentada). Canal a texto plano por umbral <2: Torque Test Channel.


## Ver también

- [[diseno-pcb-herramientas]]
- [[seguridad-fuera-del-modelo]]
