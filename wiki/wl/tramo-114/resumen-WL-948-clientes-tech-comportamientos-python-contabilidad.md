# WL-948 — Clientes Tech: 5 comportamientos extraños que no sabías cómo detectar (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/bD1TtmelIws/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-28-clientes-tech-5-comportamientos-extranos-que-no-sabias-como-detectar.md (YouTube bD1TtmelIws, canal Código Espinoza - Automatiza tu Vida, 2026-08-27, es con subs automáticos, 06:59).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — caso de automatización con Python (pandas) aplicado a un nicho profesional; el título es un señuelo, el contenido real es un caso de scripting con criterio.

## Qué es

Iván presenta un caso real de Python generando ingresos en un nicho que «nadie en programación está nombrando»: la contabilidad. Concreta en el **cierre de mes de una contadora** que administra 9 clientes pequeños: 3 días hábiles por cliente y mes (36 días al año por cliente) en un proceso de 4 pasos — consolidar ventas (Excel), conciliar contra movimientos bancarios, cuadrar facturas de proveedores y reportar el estado por cuenta contable — hecho a mano sobre 4 archivos que no se hablan.

## Conceptos clave

- **El cuello de botella no es el código**: el script completo cabe en menos de 40 líneas. Lo difícil son los formatos que no coinciden entre fuentes, los casos raros y decidir qué hacer cuando algo no cuadra en vez de fingir que sí.
- **Normalización antes de cruzar**: cada fuente escribe los datos distinto (fechas día-primero, montos como texto con coma decimal, referencias con espacios). Sin normalizar, la conciliación **falla en silencio**.
- **`merge(..., indicator=True)` de pandas**: el parámetro que casi nadie usa y donde «el video da la vuelta». Sirve en dos direcciones: para confirmar lo que sí concilió y, al revés, para **exponer lo que no cuadra** — la fila sin par en la otra fuente no se descarta ni se rellena a mano en silencio, se reporta con monto y fecha para que decida el criterio profesional, no el script.
- **Realidad de los datos**: sobre ~300 transacciones mensuales es normal que 5–10 queden sueltas (pagos con diferencia de días, un centavo de descuadre, nombres distintos). Un script mal escrito las oculta y entrega un reporte «perfecto» con un hueco escondido — peor que no automatizar.
- **Trazabilidad como producto**: en software el registro de cómo se llegó al resultado suele ser opcional; en contabilidad el registro ES el producto. El script genera además el informe de auditoría (qué se concilió, qué no, con qué criterio y cuándo), lo que cubre a la contadora ante cliente o fisco.
- **Cómo venderlo**: no como «automatización» (no dice nada o asusta), sino reencuadrado — de 3 días por cliente al mes a 20 minutos; los 2,5 días liberados son capacidad para tomar otro cliente sin contratar. El precio se ancla contra el costo de seguir haciéndolo a mano, no contra el costo de programarlo.
- **Moral**: nada de esto necesitó IA — bastó mirar un proceso aburrido con atención suficiente (se repite, tiene fecha límite y el error sale caro).

## Relacionado

- Dominio informatica/ de la wiki: scripting aplicado, calidad de datos y trazabilidad.
- Contraste con fuentes de IA práctica: caso de automatización clásica sin LLM.
