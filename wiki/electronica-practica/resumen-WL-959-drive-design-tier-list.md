# WL-959 — Drive Design Tier List Ranked by Testing (Torque Test Channel)
![Thumbnail](https://i.ytimg.com/vi/WiQiPFEy-b4/hqdefault.jpg)

- **Fuente original**: raw/electronica-practica/2026-09-04-drive-design-tier-list-ranked-by-testing.md (YouTube WiQiPFEy-b4, canal Torque Test Channel, 2026-09-04, es-US con subs automáticos, 19:16).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto electronica-practica/**.

## Qué es

Comparativa **medida, no opinada** de cabezas de tornillo (Phillips, plano, Robertson, hexagonal interna, Torx, Torx Plus, PoziDriv, JIS, tri-wing, Torx de seguridad) con un banco de prueba propio: varillas rectificadas de precisión sobre aluminio 6061, llave dinamométrica digital en **libras-pulgada** y peso fijado para la fuerza descendente. Tornillos del mismo tamaño, material y dureza; se mide la geometría de la cabeza, no la resistencia del tornillo.

## Conceptos clave

- **Cam-out (expulsión de la punta)**: el factor central. El Phillips fue diseñado para salirse (limitar el par en líneas de montaje) y se expulsa a **18.2 lb·in** incluso con presión; con la cabeza asegurada llega a 26.85. El plano rinde peor en la práctica: exige perpendicularidad perfecta y pierde eficacia a cero con mínima desalineación, aunque en el banco marcó 29.63.
- **Torx y Torx Plus dominan**: Torx T15 rompe la cabeza a **38.15** (la punta no se barre); Torx Plus, con lóbulos cónicos sustituidos por superficies rectas y vector de fuerza a 90° (vs 15° de Torx), llega a **44.72**. En tornillos #10, Torx T25 alcanza **95.17** y Torx Plus **96.4** — límite del portabrocas, no del diseño. Torx también absorbe mejor los golpes de impacto, pero en automoción con sujetadores oxidados destruye herramientas.
- **La proporción importa tanto como el diseño**: el hexagonal interna falló en #6 no por geometría sino porque la punta era el 55% del diámetro de rosca; al 65% (tamaño apropiado) rompe cabeza sin drama a **78.25**. Robertson gana abajo de #10/M5 (78.02 en #10) pero su asiento cónico le quita la ventaja arriba; por eso no existe más allá del #3 y el hexagonal sí llega a tamaños enormes.
- **PoziDriv supera a Phillips**: menos cam-out, rompe a **69.87**; JIS (identificable por el punto en la cabeza) 57.90 — hoy JIS y Phillips comparten el estándar **ISO 8764** y son prácticamente intercambiables. Tri-wing (sujetadores de seguridad de Nintendo) es pésimo incluso con presión: se crea su propia rampa de salida (54.95 en #10).
- **Clasificación final** (tornillos ≤ M5/#10): 1º Torx, 2º Torx Plus, 3º Robertson, 4º hexagonal interna; luego PoziDriv > Torx de seguridad > JIS ≈ Phillips > tri-wing; el plano queda fuera por inservible.

## Notas

- Válidos principalmente para **apretar**; extraer sujetadores oxidados es otra historia. El pentalobe no se probó (solo existe en tamaños de dispositivo pequeño). Menciona la tendencia anti-derecho-a-reparar de diseños propietarios (pernos «BMW»).
- Método replicable y honesto: declara las muestras pequeñas y dónde la fórmula 2D no captura el comportamiento real.

## Relacionado

- Herramientas y taller — línea de electronica-practica (medición de componentes, herramientas baratas vs de calidad).
