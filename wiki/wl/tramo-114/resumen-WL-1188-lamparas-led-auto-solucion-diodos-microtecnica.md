# WL-1188 — La solución de $0,50 para que duren 4 veces más (MICROTECNICA)
![Thumbnail](https://i.ytimg.com/vi/Hibdwr8SOLI/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-29-la-solucion-de-0-50-para-que-duren-4-veces-mas.md (YouTube Hibdwr8SOLI, canal MICROTECNICA, 2026-09-29, ES con subs automáticos, 21:38).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto electronica-practica/** — análisis instrumental de lámparas LED automotrices y reforma térmica de $0,50.

## Qué es

Análisis instrumental de las **lámparas LED "DOB" para auto** (par económico de ~10 USD, etiquetadas "36 W" y "22.000 lm"): medición de potencia real, corriente, temperatura del LED con cámara térmica, y una reforma de dos diodos 1N5408 en serie (~$0,50) que reduce la temperatura de trabajo y alarga la vida útil. Marco del canal: verificar si hay publicidad engañosa u obsolescencia programada.

## Conceptos clave

- **Potencia real vs marketing**: a 13,4 V (tensión de alternador en marcha, no 12 V) la lámpara consume ~875 mA → **~12,5 W reales por lámpara, 25 W el par**, no 36 W. El "36 W" suma la potencia nominal de ambos LED como si fuera por unidad. Los "22.000 lúmenes" también son imposibles: un emisor blanco rinde ~300 lm/W máximo, y con degradación térmica menos aún.
- **"DOB" es un juego de palabras**: el chip es un **COB** normal; "DOB" significa *Driver on Board* — la plaquita reguladora va dentro del casquillo de aluminio, sin la "cajita" driver externa. No es una tecnología nueva de LED.
- **Termografía**: LED a **145-150 °C** dentro de la óptica cerrada (límite del fabricante: ~150 °C en la juntura, régimen recomendado 120-130 °C); cuerpo metálico a 100-110 °C. A esa temperatura la degradación acelera y la lámpara muere en meses — de ahí la fama de que "se queman más que las de filamento". La carcasa hermética con goma (necesaria contra humedad) atrapa el calor.
- **Lo positivo encontrado**: al desarmar, sí había placa reguladora dentro, que estabiliza el LED ante variaciones de 10,5 a 16-17 V del alternador.
- **La reforma de $0,50**: dos **1N5408** (3 A) en serie en el positivo caen ~1,4 V → 10,5 V en la lámpara, corriente de 1 A a 850 mA, temperatura del LED de ~150 °C a **~120 °C** y del casquillo a ~70 °C, a cambio de perder algo de brillo (~2900 → ~2600 lux medidos). Con termocontraíble, anillos orientados hacia la lámpara. Matiz del autor: es un **paliativo**; en las lámparas que ya traen driver on board el diodo agrega poco, y es más efectivo en las versiones "truchas" sin placa interna. Falta resolver el capacitor electrolítico cocinándose a 100 °C dentro del bloque.

## Relacionado

- Tema de electronica-practica/ (mediciones con multímetro, cámara térmica, diodos) y leds-y-pantallas/ (térmica de LED, lúmenes vs watts).
- Cruza con estafas-y-consumidor/: especificaciones infladas de potencia/lúmenes como marketing.
- Contraste con obsolescencia programada discutida en otras fuentes del tramo.
