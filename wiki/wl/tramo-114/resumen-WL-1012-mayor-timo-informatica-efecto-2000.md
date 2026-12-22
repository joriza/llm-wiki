# WL-1012 — ¿El mayor TIMO de la informática? El efecto 2000 (LinuxChad)
![Thumbnail](https://i.ytimg.com/vi/KfC_gkjZewM/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-11-el-mayor-timo-de-la-informatica.md (YouTube KfC_gkjZewM, canal LinuxChad, 2026-10-11, ES con subs automáticos, 31:01).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — crónica técnica del efecto Y2K: origen, remediation, fallos reales y herederos (Y2.038K).

## Qué es

Documental narrado sobre el **efecto 2000 (Y2K)**: si fue un timo o la mayor operación silenciosa de salvamento informático de la historia. Recorre el origen técnico del problema, los avisos ignorados, el pánico social, la remediación multimillonaria y los fallos que aun así ocurrieron, cerrando con los herederos modernos del mismo patrón de error.

## Conceptos clave

- **Origen económico del bug**: en los años 60 la memoria era carísima (cada byte costaba ~$1 en un IBM 7094); guardar el año con 2 dígitos era un ahorro racional. Incluso sumando el coste de arreglarlo, un estudio de 1996 concluyó que el truco había sido rentable. Alan Greenspan confesó ante el Senado (1998) haber escrito esos programas sin imaginar que durarían décadas, además mal documentados.
- **Mecánica del fallo**: restar fechas con años de 2 dígitos da resultados absurdos al cruzar el 2000 (00−55 = −55 años de edad); hay que revisar intereses, pensiones, vencimientos. Problema añadido: 2000 era bisiesto (regla del siglo divisible entre 400) y muchos programas se la saltaban.
- **Los avisadores**: **Bob Bemer** (coautor de ASCII y del escape, participó en COBOL) avisó desde 1971 y en 1979 («no quiten los dos primeros dígitos»); fue ignorado y burlado. Irónicamente el RFC 822 (1982) citaba su artículo y definió el año de los correos con 2 dígitos, corregido en 1989. **Peter de Jager** publicó «Doomsday 2000» (Computerworld, 1993), el artículo que encendió la alarma; David Eddy acuñó «Y2K» en 1995.
- **Pánico vs gestión**: profetas tipo Gary North («armas, oro y grano»), generadores vendidos 5 al día, la Fed imprimiendo 267.000 millones de dólares de reserva. En paralelo, gestión estatal seria: consejo de John Koskinen en EE. UU. (mayor desafío de gestión desde la Segunda Guerra Mundial), comisión de Álvarez Cascos en España (~29.000 millones de pesetas solo en la Administración General del Estado), y el centro conjunto Colorado donde 19 oficiales rusos vigilaron la noche del cambio junto a militares de EE. UU. por el miedo a que el sistema de alerta temprana ruso se quedara ciego.
- **Remediación**: dos caminos — ampliar a 4 dígitos (definitivo, caro) o la **ventana (windowing)**: un año pivote (ej. 50) decide el siglo de cada año de 2 dígitos; barato pero solo aplaza el problema. Hubo hasta el truco de restar 28 años a todas las fechas para conservar los días de la semana. Se recontrató programadores COBOL jubilados y el trabajo cruzó el océano (los proyectos Y2K llegaron a ser ~1/4 de los ingresos de Infosys en 1998 — empujón de la industria india). Coste: ~100.000 millones de dólares en EE. UU. ($365/habitante), 200.000–600.000 millones globales.
- **Fallos reales**: sistemas de seguridad de una fábrica Chrysler bloqueados en una prueba; Visa/Mastercard rechazando tarjetas con caducidad 00; el sistema de imágenes satelitales del Pentágono ciego ~3 horas por un fallo del **propio parche** Y2K; tragaperras de Delaware; la web del Observatorio Naval mostrando 19100; el caso grave de **Sheffield**: un sistema hospitalario de riesgo de síndrome de Down malcalculó la edad materna — 154 mujeres con resultados erróneos, dos embarazos interrumpidos y cuatro bebés con síndrome de Down (el código tiene consecuencias reales). Fallos visibles también el 29/02/2000 (bisiesto) cuando bajó la guardia.
- **¿Timo? Tesis del video**: el apocalipsis nunca estuvo sobre la mesa (Italia gastó poco y no pasó nada grave), hubo exageración y quien hizo caja con el miedo, pero el fallo era real y allí donde no se arregló, se rompió. «Los programadores no salvaron al mundo del fin del mundo, sino de miles de fallos pequeños a la vez — y precisamente porque lo consiguieron, nadie lo vio.»
- **La historia no terminó**: las ventanas de 2 dígitos cerraron en 2020 (los 14.000 parquímetros de Nueva York fallaron el 2 de enero, el «Y2K2x»). Y viene el **Y2.038K**: el contador de segundos de Unix/Linux en 32 bits con signo se desborda el 19-01-2038 03:14:07 y da la vuelta a 1901. El kernel Linux está preparado desde 2020 y Debian pasó sus arquitecturas a fechas de 64 bits en 2025, pero quedan máquinas embebidas que nunca se actualizan. Repetición del patrón: durante la pandemia, estados de EE. UU. volvieron a buscar programadores COBOL jubilados para los sistemas de desempleo.

## Relacionado

- Tema transversal con [[ia-uso-practico]] no aplicable; enlaza con la línea de historia de la informática de la wiki (COBOL, sistemas legacy, deuda técnica).
- Posible concepto transversal futuro: «deuda técnica y sistemas legacy» (Y2K + Y2.038K + COBOL en pandemia).
- Par con la tendencia del tramo a fuentes de historia informática narrativa.
