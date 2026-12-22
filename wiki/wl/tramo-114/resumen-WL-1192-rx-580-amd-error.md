# WL-1192 — RX 580: Por Qué AMD NUNCA Volverá a Repetir Ese Error (FRANK SIERRA)
![Thumbnail](https://i.ytimg.com/vi/tdLRNfeTow8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-11-rx-580-por-que-amd-nunca-volvera-a-repetir-ese-error.md (YouTube tdLRNfeTow8, canal FRANK SIERRA, 2026-10-11, ES con subs automáticos, 15:47).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — historia del hardware: el accidente irrepetible de la Radeon RX 580.

## Qué es

Relato histórico-corporativo de cómo la **RX 580** (2016) pasó de bendición para millones de jugadores a «peor pesadilla» de AMD: una tarjeta tan generosa que sabotearon sus propias ventas durante años y costó el puesto a su arquitecto, **Raja Koduri**.

## Conceptos clave

- **Contexto de empresa al borde de la quiebra** (2015): Lisa Su crea el Radeon Technologies Group y entrega la división a Koduri; cada centavo iba a salvar Ryzen. La acción de AMD cotizaba a 1,61 USD, la deuda superaba los 2.200 millones y Wall Street apostaba a la quiebra. Nvidia (Maxwell) dominaba ~80% del mercado.
- **Restricción tecnológica**: cuatro años de estancamiento en los 28 nm (la serie R9 300, «estufas»). Nvidia saltó a FinFET de 16 nm con TSMC (~2.000 MHz, 120 W); AMD estaba obligada por acuerdos a **GlobalFoundries 14 nm**, un nodo licenciado de Samsung diseñado para móviles. El chip no subía de frecuencia: ganar con elegancia era físicamente imposible.
- **Ganar con fuerza bruta**: sobrevoltaje hasta 1.340–1.400 MHz y ~185 W, placas con circuitos de energía reforzados y disipadores gigantes. Golpe maestro frente a la GTX 1060 (192 bits, 6 GB): **bus de 256 bits y 8 GB de GDDR5**, 256 GB/s de ancho de banda por 229 USD con margen casi nulo.
- **Rendimiento**: empatada con la GTX 1060 golpe por golpe (ventaja AMD en DX12/Vulkan vía cómputo asíncrono: Doom, Battlefield 1), pero consumiendo ~60% más (185 W, >200 W en modelos personalizados).
- **La bomba de tiempo: Ethereum** (junio 2017, ETH a 393 USD). El algoritmo de minado dependía de la memoria, no del cómputo: el bus de 256 bits + 8 GB hicieron de la RX 580 la reina del minado. Además AMD permitía **modificar la BIOS** (Nvidia la bloqueaba): undervolt + timings ajustados bajaban de 185 W a ~100 W con ~30 MHash/s. Una tarjeta de 229 USD generaba >1.800 USD limpios al año: se pagaba sola en dos meses.
- **La pesadilla**: granjas comprando cargamentos de 50–500 placas; la tarjeta de 229 USD se revendía a >600 USD; los mismos jugadores a los que quería salvar acusaron a Koduri de traidor. AMD creyó la demanda infinita, fabricó a máxima capacidad, las ventas oficiales se congelaron y Koduri renunció. La cúpula juró no volver a diseñar una tarjeta barata con tanta memoria.
- **Segunda vida y tragedia poética**: desde 2018, montañas de placas rescatadas de granjas reacondicionadas en China se venden por 60–70 USD (aún hoy, ~60 USD en caja nueva), salvavidas de millones de jugadores durante la escasez y la pandemia — cuando su creación triunfó, su arquitecto ya se había ido.
- **Moraleja corporativa**: «entregar un componente inmortal al usuario es el peor pecado que una corporación puede cometer» — el planificado ciclo de obsolescencia como lección aprendida a costa de una década de vida útil.

## Relacionado

- Par con otras historias de hardware del canal y del dominio historia-informatica; contraste con la era actual de GPU orientadas a IA (frontera-industria-ia).
- Cruza con electronica-practica / electronica-y-energia por el ángulo de consumo eléctrico y minería (las RX 580 modificadas a ~100 W).
