# WL-1006 — Capacitores: el robo de la fórmula que nadie pudo probar (ARCHIVO DEL FUTURO)
![Thumbnail](https://i.ytimg.com/vi/rDw8rz60U1w/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-28-capacitores-el-robo-de-la-formula-que-nadie-pudo-probar.md (YouTube rDw8rz60U1w, canal ARCHIVO DEL FUTURO, 2026-09-28, ES con subs automáticos, 25:31).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto electronica-practica/** — falla masiva de componentes electrónicos (capacitores electrolíticos), diagnóstico físico y su historia de industria.

## Qué es

Historia de la "plaga de capacitores" (≈1999–2005): cilindros electrolíticos con tapa inflada y costra marrón que reiniciaban PCs y televisores, y del relato del **robo de la fórmula del electrolito** en Japón — versión célebre que el video examina con escepticismo, separando lo documentado de lo legendario.

## Conceptos clave

- **Función y falla**: el capacitor actúa como tanque de reserva para los picos de corriente del procesador. El electrolito mantiene sana la capa de óxido que aísla las láminas de aluminio; si el líquido falla, la capa se disuelve, se libera **hidrógeno**, la presión abomba la tapa (marcada con cruz como punto de ruptura) y el equipo se reinicia o no arranca.
- **Diagnóstico que sigue vigente**: tapa plana = sano; cúpula aunque no haya líquido = fallando; costra marrón/naranja = electrolito escapado; cilindro levantado o torcido (falla del tapón de goma). El "recapping" (reemplazar todos los capacitores de una placa) fue la solución artesanal de técnicos y foros.
- **El relato del robo** (Passive Component Industry, 2002; IEEE Spectrum, feb. 2003): un científico roba la fórmula a su empleador japonés, pasa por China y acaba en Taiwán (Liyang Jing, acusada, lo negó) — pero **incompleta, sin los aditivos**. El video subraya: todo el relato se apoya en fuentes anónimas; ningún documento nombra al científico ni a la empresa japonesa.
- **Lo medible (Univ. de Maryland, 2004 — Hillman y Helmond)**: el gas era hidrógeno; el electrolito defectuoso carecía de **fosfato** (protege el óxido), era apenas alcalino (vs ácido) y con aluminio disuelto; además la lámina tenía 97.5% de pureza, bajo el mínimo del 98% que recomendaba una patente de Philips (la japonesa: 99.1%). El estudio confirma el ingrediente faltante, **no confirma robo alguno** — una receta incompleta también puede venir de copia descuidada o recorte de costos.
- **Dell, el caso más caro**: entre 2003–2005 envió 11.8M Optiplex en riesgo (8M "de alto riesgo"; pronóstico interno de falla subido del 12% al 45–97%), con prácticas de ocultamiento documentadas. Cargo de $300M (2005), placas madre cambiadas al 22% de 21M equipos vendidos; demanda de Advanced Internet Technologies por $40M, resuelta por acuerdo en 2010. Los capacitores eran de **Nichicon, japonesa** — dato que desarma la versión "solo Taiwán".
- **Otros afectados**: IBM y Abit (única que admitió el problema en público; cerró placas madre en 2008 por otras causas según las notas), HP y Apple (programa de reparación de iMac G5 sin mencionar causas), Samsung (acuerdo de 2012 por millones de televisores, ~1% de fallas admitidas, hasta $300 por TV ya descartado).
- **Cierre irónico**: en 2007 Gigabyte vendía "capacitores sólidos japoneses" como argumento de calidad — el sello del país de la supuesta receta robada convertido en marketing. Lección: la calidad depende del lote y del fabricante, no del país; y las cifras globales de "millones de equipos muertos" son apuestas, no datos (nadie contó todo).

## Relacionado

- Cruza con electronica-practica/ (componentes pasivos, diagnóstico de hardware) e historia-informatica/ (industria de los 2000).
- Mismo estilo de "expediente" que WL-1003 (Token Ring): historia industrial con datos, patentes y lección de mercado.
