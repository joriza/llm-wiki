# WL-1127 — El AVE iba directo hacia un tren parado. Y en Atocha lo sabían (NOTYX)
![Thumbnail](https://i.ytimg.com/vi/qshiBxuVbg0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-28-el-ave-iba-directo-hacia-un-tren-parado-y-en-atocha-lo-sabian.md (YouTube qshiBxuVbg0, canal NOTYX, 2026-10-28, ES con subs automáticos, 21:05).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto critica-tecnologica/** — análisis de fallo sistémico: el sistema automático de seguridad funcionó y fue la decisión humana posterior la que falló.

## Qué es

Reconstrucción documentada del accidente ferroviario de **Urda (Toledo, 28 de octubre)**: un AVE Madrid-Sevilla con ~400 pasajeros impacta por detrás al Iryo 6076 detenido ante la señal de entrada de Urda, con **68 fallecidos** (24 en el AVE, 44 en el Iryo). El vídeo analiza las tres grabaciones publicadas por El País entre el centro de control de Adif en Atocha y los maquinistas, explicando la jerga ferroviaria necesaria para entenderlas.

## Conceptos clave

- **LZB**: el «vigilante invisible» de la línea Madrid-Sevilla desde 1992 — un cable en la vía que habla con cada tren, conoce posición y velocidad, y frena automáticamente si dos trenes se acercan demasiado.
- **Secuencia del fallo**: ~8:30, fallo de comunicación en tres ordenadores de la red deja sin LZB un tramo de 63 km; seis trenes se detienen automáticamente. Los trenes pasan a circular por **BSL** (señalización lateral de la vía, el plan B de décadas atrás).
- **El «meta»**: velocidad objetivo impuesta por el sistema. El Iryo tenía meta 40 (avanzar despacio hasta parar); el AVE tenía **meta cero** — obligación de detenerse, con circuito de vía ocupado por el Iryo y señal roja. Pese a ello, a las 8:36 Atocha ordena al AVE «desconecte y vuelva a conectar el LZB y reanude marcha al amparo del BSL **con marcha normal**».
- **Las cuatro alarmas en los audios**: el controlador confirma meta cero con el maquinista; alguien pide que «sean rápidos» (central de Urda caída); dudas visibles en la sala («estamos liando»); y la orden de marcha normal contraria a la norma. Nadie menciona en toda la conversación que hay un tren parado delante; cuando la maquinista del Iryo vuelve a llamar para decir que sigue parada, nadie avisa al AVE. Se oye además confusión con los números de tren (6071/2071 vs 6076/2080).
- **Cifras del impacto**: entre 8:36 y 8:53 el AVE recorre 25 km a una media de ~137 km/h (Renfe, vía El Español) — más del triple de lo que permite la norma en esa situación; hasta 200 km/h posibles en ese tramo. Accidente ferroviario más grave en España desde Angrois.
- **Contexto de repetición**: nueve meses antes, el mismo ministro (Óscar Puente) tras el descarrilamiento de Adamuz (18 de enero, 46 muertos, soldadura de vía) afirmó que «la probabilidad es bajísima»; el sistema de seguridad seguía siendo el de 1992. El ministro califica la decisión de «humana, errónea, inexplicable» con la persona identificada; sindicatos (UGT) señalan falta de personal y condiciones de los centros de control, y expertos: «si un error humano basta para provocar esto, el protocolo está mal hecho».
- **Consecuencias inmediatas**: alta velocidad Madrid-Andalucía cortada, Renfe deja de vender billetes hasta diciembre, paro de 24 h del Sindicato de Maquinistas, querella de Vox contra Adif por homicidio imprudente, concentraciones pidiendo dimisión.

## Relacionado

- Caso de estudio para el tema transversal **error humano vs diseño de sistemas**: la capa automática (LZB) contuvo el fallo de red; la capa de decisión humana lo convirtió en catástrofe — el patrón inverso al argumento habitual sobre automatizar para eliminar el error humano.
- Cruza con [[resumen-WL-1128-james-webb-pluton]] en nada temático, pero comparte releva (mismo día 2026-10-28) en tramo 114.
