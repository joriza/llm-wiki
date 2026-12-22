# WL-1144 — Así se fabrican las bicicletas eléctricas y por qué son tan baratas (Earth Tech +)
![Thumbnail](https://i.ytimg.com/vi/dd4IXNn00Uc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-17-asi-se-fabrican-las-bicicletas-electricas-por-que-son-tan-baratas.md (YouTube dd4IXNn00Uc, canal Earth Tech +, 2026-11-17, ES con subtítulos automáticos, 15:30).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto electronica-y-energia/** — baterías de litio, motores e industria; toca también consumo/seguridad (cruce con estafas-y-consumidor).

## Qué es

Recorrido por la cadena de fabricación china de las bicicletas eléctricas baratas — desde el tubo de aluminio hasta el contenedor — para explicar por qué cuestan ~$350 en Mercado Libre cuando la fábrica las vende a $210–250 con batería. La tesis: el precio bajo tiene **dos caras** — una escala industrial real (imanes, pilas y proveedores en el mismo país, millones de unidades amortizando moldes) y otra de recortes invisibles (pilas de segunda, baterías sin separación, certificación UL no pagada).

## Conceptos clave

- **Industria concentrada**: el distrito de Shishan (Wuxi) fabrica 1/3 de las e-bikes chinas; la mayor marca (Yadea) produce >16 M de vehículos/año, uno cada 25–30 s. Exportación: ~5 M de unidades/año a ~$450 de media.
- **Cuadro**: aluminio 6061 soldado a mano en plantilla; la soldadura pierde casi la mitad de la resistencia (código AWS solo exige ~50 %+ del metal nuevo) — la pieza rompe junto a la costura. Pintura en polvo electrostática + horno a 200 °C; un cuadro completo ≈ 2 h (Giant).
- **Motor de buje**: bobinas de cobre fijas + anillo de imanes de neodimio giratorio, con engranes de nailon (~3 kg, la mitad que sin engranes). China fabrica **~95 % de los imanes permanentes del mundo** (AIE); Ananda hizo 6,5 M de motores en un año. Cada motor pasa por dinamómetro con láser de serie.
- **Batería**: 40 pilas cilíndricas de litio en 4 filas × 10 (36 V, 3,5 V/pila). En serie manda la pila más débil — Battery University recomienda ≤2,5 % de dispersión de capacidad; por eso robots las **emparejan por resistencia interna** y se unen por soldadura por puntos de níquel. El BMS corta sobrecarga y sobre-descarga (causas típicas de incendio). Grado de pilas como granja de huevos: las de segunda acaban en productos de consumo.
- **Controlador**: el cerebro que lee el sensor de pedal (cadencia en las baratas — ayuda como interruptor; sensor de par en las caras) y manda corriente al motor. Lishui dice estar en 1 de cada 3 e-bikes europeas; tarjetas ahogadas en resina, 76 pruebas.
- **Seguridad y regulación**: sello UL ≈ $42.000 por modelo — muchas marcas lo omiten. Nueva York: 18 muertos por incendios de baterías en 2023; tras exigir UL desde sept. 2023, bajaron a 6 (2024) y 1 (2025), con rebrote en 2025 (9 a octubre). China endurece su norma (sept. 2025: plástico ≤5,5 % del peso, 25 km/h, cargador pareado, controlador no liberable). CDMX desde julio: >25 km/h o >250 W exige placa, licencia y casco, vencida el 20 de noviembre.
- **Cómo comprar**: mirar en la ficha si la batería tiene sello de seguridad, si es litio o plomo (Walmart: $550 con plomo) y a qué velocidad llega.

## Relacionado

- Par con fuentes de baterías de litio y seguridad térmica de la wiki (electronica-practica, electronica-y-energia) — consolidación pendiente.
- Eje consumidor (certificación UL omitida, pilas falsas «Samsung» encontradas por Electrical Safety First) cruza con estafas-y-consumidor.
