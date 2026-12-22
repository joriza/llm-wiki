# WL-1003 — Token Ring: por qué Ethernet le ganó a la red de IBM (ARCHIVO DEL FUTURO)
![Thumbnail](https://i.ytimg.com/vi/FhckjDk-WNU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-24-token-ring-por-que-ethernet-le-gano-a-la-red-de-ibm.md (YouTube FhckjDk-WNU, canal ARCHIVO DEL FUTURO, 2026-09-23, ES con subs automáticos, 25:16).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — historia de redes LAN de los 80–90: estándares, patentes y guerra comercial IBM vs Ethernet.

## Qué es

Cronología completa de **Token Ring** (IEEE 802.5), la red de anillo con "testigo" que IBM lanzó en 1986 y perdió frente al cable compartido de Ethernet (802.3 / 10BASE-T). La pregunta que guía el relato: ¿alcanza con ser el mejor?

## Conceptos clave

- **Testigo (token)**: mensaje diminuto que circula por el anillo; solo habla quien lo posee — las colisiones no se gestionan, desaparecen. Ventaja contractual: el tiempo máximo de espera es calculable y "entra en un contrato", cosa que el CSMA/CD del cable compartido no garantizaba.
- **Retrasos fatales**: IBM anuncia intención con Texas Instruments en 1982, producto en octubre de 1985, oficinas en 1986; los chips de TI llegaron un año tarde y la norma 802.5 se aprobó en 1984, un año después de la 802.3.
- **Costos**: cable blindado tipo 1 propietario, conector "hermafrodita", caja 8228 con relés (8 estaciones por caja), ~$700/puesto según el caso de Carnegie Mellon (1985) frente a placas rivales a ~$600 y bajando.
- **Patente Soderblom**: lazo en serie patentado en 1974 (prioridad 1967), concedido 1981; regalías del 2–3% a cada fabricante del anillo, ~$20M recaudados hasta 1990. Invalidada en Reino Unido (junio 1990, pleito de Madge Networks) pero siguió cobrando en EE.UU. hasta su vencimiento en 1998.
- **Ápice y caída**: en 1990 IBM controlaba el 57.7% del mercado de placas de 4 Mbit y el 92.6% del de 16; en septiembre de 1990 sale **10BASE-T** (par trenzado del teléfono, conector RJ45 barato). En 1991: 1.4M placas Token Ring vs 2.2M Ethernet; en 1995: 3.8M vs 23.7M. Madge creció hasta $482M (1996) y quebró en abril de 2003. Cisco abandonó el Token Ring de 100 Mbit en 1998 por falta de demanda.
- **Tesis**: el anillo no perdió por funcionar mal (funcionó perfecto hasta el final), sino porque era caro de equivocarse con él: exigía compromiso total (cable, conector, licencia) mientras el rival permitía aprender con errores baratos. Lección vigente sobre plataformas cerradas y completas vs piezas desechables.

## Relacionado

- Cruza con historia de redes y hardware de la wiki (placas NE2000, Nobel Network si existen páginas previas).
- Concepto transversal: "ganar siendo peor pero más barato de abandonar" — mismo eje que otras historias de estándares (Betamax/VHS, etc.).
