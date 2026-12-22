# WL-993 — A mi amigo le pagaron $2,500 por arreglar en 20 minutos lo que otro hizo en 3 meses (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/x9Du54J0EaE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-22-a-mi-amigo-le-pagaron-2-500-por-arreglar-en-20-minutos-lo-que-otro-hizo-en-3-mes.md (YouTube x9Du54J0EaE, canal Código Espinoza - Automatiza tu Vida, 2026-09-22, es con subs automáticos es, 07:32).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/** — caso práctico de diagnóstico y optimización de código heredado en Python (N+1, medición) + cómo cobrar por problema resuelto.

## Qué es

Caso real de optimización de un sistema heredado: «Martín», automatizador en Python, cobra **2.500 USD por 20 minutos de trabajo** al diagnosticar por qué el cierre mensual de una distribuidora tardaba 40 minutos. Acuerdo: pago por diagnóstico aparte; 2.500 solo si lo arreglaba en una semana, nada si no. Tesis: se cobra por **problema resuelto**, no por horas.

## Conceptos clave

- **El problema no era estético sino de volumen**: el código «se veía bien» (carpetas ordenadas, funciones cortas) pero hacía 90.000 veces lo que bastaba hacer una vez: el archivo de productos se abría **3.000 veces** (una por factura), la base recibía **90.000 consultas** (una por línea) y se descargaban **90.000 imágenes** para un reporte que solo se imprimía 1 de cada 10 veces. Milisegundos × 90.000 = 40 minutos.
- **Error N+1 clásico** (mismo patrón que el caso «Joaquín» del canal, visto desde el lado de quien cobra por encontrarlo), con bucles anidados con `open` y consultas dentro.
- **Tres cambios, sin reescribir**: 1) cargar el archivo una vez fuera del bucle; 2) una sola consulta con `JOIN` en lugar de 90.000; 3) mover la descarga de imágenes fuera del cierre (solo si se imprime). Resultado real: **40 min → 1 min 50**; la réplica del autor con datos sintéticos (3.000 facturas × 30 líneas) bajó a 0,07 s (~46× más rápido) sin tocar lógica de negocio.
- **Método de 3 pasos para diagnosticar**: observar **en producción** delante del usuario (no en tu máquina), **medir por bloques** con un cronómetro (context manager de ~20 líneas que suma tiempo por etiqueta) y **preguntar el contexto de negocio** (que solo 1 de cada 10 reportes se imprime — sin ese dato, la optimización de imágenes no habría surgido).
- **Cómo se justifica el precio**: el cliente pagó «3 meses de dolor + 20 minutos de claridad»; se presenta en el idioma del negocio (antes perdías un día por cierre; ahora lo haces en un café — 4 días de sueldo de la contadora al mes recuperados contra 2.500 una vez). Reglas: cobrar el diagnóstico aparte (100–200 USD), poner precio al dolor preguntando «¿cuánto pierdes al mes?», y entregar prueba en video de antes/después corriendo en la máquina del cliente.
- **Guion notable**: Martín estuvo a punto de devolver 500 USD por vergüenza («20 minutos no valen eso»); el dueño: «No me cobraste por 20 minutos, me ahorraste otros tres meses más».

## Relacionado

- Par con las fuentes de freelance/cobro del canal Código Espinoza ya en la wiki (el caso del código «perfecto» que tumbó la tienda en Black Friday — lado opuesto del mismo patrón N+1).
- Cruza con frontera-industria-ia/ si en consolidación se agrupan fuentes de «cómo ganar dinero con código más allá del empleo tradicional».
