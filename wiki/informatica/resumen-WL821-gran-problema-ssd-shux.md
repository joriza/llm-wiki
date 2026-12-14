# WL-821 — El GRAN PROBLEMA de LOS SSD
![Thumbnail](https://i.ytimg.com/vi/LovGnSKMPhI/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2025-10-26-el-gran-problema-de-los-ssd.md`
- **Video**: https://www.youtube.com/watch?v=LovGnSKMPhI
- **Canal**: SHUX (1.ª fuente del canal; continuación de su análisis «SSD vs HDD»)
- **Publicado**: 2025-10-26 · **Duración**: 13:46 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica/ (hardware/almacenamiento)

## Qué trata

Contraparte del análisis previo del canal (SSD «mejor opción»): cuánto fallan los SSD, por qué y qué se puede recuperar cuando fallan — con datos de Backblaze y del mundo de la recuperación forense.

## Contenido

- **Cómo falla cada uno**: HDD — desgaste mecánico gradual y lineal (golpes, cortes de energía: cabezal descolocado + datos a medio escribir), con reorganización automática de sectores dañados. SSD — desgaste **exponencial por escritura**: las celdas flash («cubetera de hielo» con rejillas aisladas) se degradan cada vez que escribir rompe la aislación; leer casi no desgasta.
- **La retención en reposo (el «gran problema»)**: un SSD desconectado entra en «periodo de riesgo» — la carga de la celda se fuga según el desgaste de la capa aislante; un SSD muy reescrito puede pasar de retener datos 2 años a 1 año. Conclusión: **el SSD no es para archivo a largo plazo desconectado; para eso los HDD** (par directo con WL-777).
- **Cortes de energía**: desconectar a mitad de funcionamiento puede corromper el **FTL** (Flash Translation Layer — «mini computadora adentro»: tiene CPU, firmware y controlador propios; si el mapeo se corrompe, los datos se vuelven ilegibles aunque estén). Avance: **PLP (Power Loss Protection)** — hardware con condensadores que da 75 ms para descargar datos antes del modo de protección contra escritura (vs 2 ms sin PLP); aún mayormente enterprise, aunque el PLP por firmware se va extendiendo.
- **Datos Backblaze** (informe de 4-5 años): tasas de falla anual bajas y comparables — la conclusión citada: «las SSD fallan a un ritmo parecido al de los HDD» (contraste con los HDD «de tu trabajo» con 1,64 %).
- **Recuperación de datos**: HDD — casi siempre salvable si los platos están enteros (falla la electrónica/motor/cabezales, no los datos): clonado forense, trasplante de PCB/chip/cabezales en cámara limpia; rangos de precios de un laboratorio argentino citado (~300 $ fallo lógico, ~380 $ físico, cámara limpia aún más). SSD — mucho más difícil y caro: el método «chip-off» (extraer los chips y reordenar) choca con que el FTL puede haber reordenado los datos de forma prácticamente aleatoria; centros especializados, improbable y carísimo.
- **El truco casero para SSD moribundos**: 30 min encendido → 30 s de apagado → repetir (30-60 min de pausas), para que el SSD entre en fase **idle** y el controlador ejecute su mantenimiento (garbage collection); «si oye ruidos raros de chispas, dejá todo por ahí» — advertencia incluida.
- **Veredicto**: ninguna opción es infalible — «hacé backups, no seas infeliz»; para PC gamer, SSD de marca buena + HDD externo para backups + estabilizador de tensión/UPS.

## Notas críticas

- Continuación bien documentada (cita Backblaze con fuente explícita, previo del canal como parte 1); el «truco del idle» es folklore de taller presentado como tal, señalado. Sin patrocinios. Garbiñeos: «SC/SCD/SCS/SD»=SSD, «HD»=HDD, «Backblace»=Backblaze, «FlashN»=Flash NAND, «legislación/rejillas»=celdas, «Talfín»≈uso intensivo, «chip o»=chip-off, «hayaado»=hay hecho.

## Cruces

- Par directo con WL-777 (HDD: clic de la muerte, curva de bañera de Backblaze — misma fuente citada) — hilo cerrado en la consolidación T50 relevo 2 con página nueva [[almacenamiento]] (WL-777+821+822, ×3); cruza [[self-hosting]]/[[docker-homelab]] (estrategia 3-2-1 de WL-734) y WL-787 tangencial (remedios caseros).
