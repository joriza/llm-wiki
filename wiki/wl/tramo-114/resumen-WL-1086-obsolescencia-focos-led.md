# WL-1086 — Truco para eliminar la obsolescencia programada en focos (EL ANGELITO)
![Thumbnail](https://i.ytimg.com/vi/RSR-JaOYROo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-18-truco-para-eliminar-la-obsolescencia-programada-en-focos.md (YouTube RSR-JaOYROo, canal EL ANGELITO, 2026-09-18, ES con subs automáticos, 10:53).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto leds-y-pantallas/** — modificación práctica de focos LED (regulación por resistencia) contra el calor que mata los LED; alternativa a electronica-y-energia/.

## Qué es

Tutorial práctico del canal EL ANGELITO: **modificar la resistencia del regulador interno** de un foco LED para bajarle tensión, reduciendo consumo y calor (causa principal de su muerte prematura) con pérdida de luminosidad imperceptible. El canal lo enmarca en la obsolescencia programada: al fabricante no le conviene un foco eterno.

## Conceptos clave

- **La modificación**: los LED van en serie alimentados por un regulador que fija la tensión (≈3 V por LED) mediante resistencias de precisión (en el foco probado: 2 en paralelo sumando ~22 Ω, o una única RS1 de ~22,3 Ω). Se sustituye esa resistencia por una de mayor valor (~27–30 Ω; el autor suelda 3 de 81 Ω en paralelo = 27,4 Ω) para caer el voltaje que llega a los LED.
- **Resultados medidos** (3 focos iguales de 9 W, vatímetro, termómetro, luxómetro):
  - Consumo: 8,4 W → **6,9 W** (~20% menos; 60 mA → 50 mA).
  - Temperatura tras 10 min: ~96 °C → **81,8 °C** (~14 °C menos).
  - Luminosidad: 330 → **312 lúmenes** (~5%), no perceptible a la vista.
- **Tesis técnica**: los LED no mueren «solo», mueren de **temperatura**; bajar ~20% la excitación alarga mucho su vida sin notar la luz. No es un dimmer (la mayoría de focos LED no son dimerizables): es una corrección fija del regulador, al alcance de una soldadura.
- **Metodología didáctica**: el canal muestra las mediciones antes de enseñar el truco y repite las pruebas en focos con distinta configuración interna (una o dos resistencias).

## Relacionado

- Par con leds-y-pantallas/ y electronica-practica/ de la wiki: misma lógica de gestión térmica de LED.
- Cruza con críticas de obsolescencia programada y reparación (estafas-y-consumidor/) y con la línea de ahorro energético doméstico (casa-calefaccion/).
