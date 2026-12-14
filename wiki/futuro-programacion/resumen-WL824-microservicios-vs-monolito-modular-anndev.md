# WL-824 — Microservicios vs Monolito Modular: el error que comete el 90% de los devs
![Thumbnail](https://i.ytimg.com/vi/zprRuN9cBMQ/hqdefault.jpg)

- **Fuente original (raw)**: `raw/futuro-programacion/2026-02-04-microservicios-vs-monolito-modular-el-error-que-comete-el-90-de-los-devs.md`
- **Video**: https://www.youtube.com/watch?v=zprRuN9cBMQ
- **Canal**: Anndev (1.ª fuente del canal)
- **Publicado**: 2026-02-04 · **Duración**: 06:21 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: futuro-programacion/ (arquitectura/carrera)

## Qué trata

Microlección (6 min) de decisión arquitectónica con analogías: monolito, microservicios y monolito modular — cuándo cada uno y el error de moda.

## Contenido

- **Monolito = apartamento estudio** (cocina, cama y baño juntos): una sola unidad desplegable. Ventajas: simple, arranque rápido, sin infra compleja, «si falla algo sabés dónde mirar». Ideal para proyectos chicos, ideas nuevas y startups. El problema al crecer: escalas todo o nada, un cambio mínimo rompe el despliegue — «el monolito no es malo; el problema es crecer sin orden».
- **Microservicios = «el que todos quieren usar pero casi nadie necesita»**: servicios separados (usuarios, pagos, notificaciones) que corren por separado — si pago se cae, usuarios sigue vivo. Ventajas: escalado por partes, fallos aislados. «La parte que nadie te vende»: complejidad brutal — orquestación, networking, service discovery, observabilidad, logs distribuidos; «antes debuggeabas con un breakpoint, ahora [necesitas tracing distribuido]». Diagnóstico: **«los microservicios no arreglan mal diseño, solo lo distribuyen»**; «tres usuarios, 10 microservicios y cero clientes» como el anti-patrón típico.
- **Monolito modular = «no es una bola de espagueti, es una lasaña»**: una sola aplicación, un solo despliegue y proceso, pero con módulos internos claros e independientes — cada módulo con su contexto y reglas que impiden dependencias incorrectas. Crece sin romper y sin infra compleja; «aprendes a diseñar»; cuando un módulo crece demasiado, **se extrae y se convierte en microservicio** («esto no es plug and play, se diseña y hay que pensar»). Síntesis: «la mayoría de los sistemas no necesitan microservicios, necesitan orden y menos ego».
- **Las tres líneas finales**: monolito — «empieza rápido, sufre después»; microservicios — «mudarte solo a los 18: libertad, independencia y facturas que no sabías que existían» — «sufres ahora y tal vez ganas después»; monolito modular — «pensás un poco y luego vivís mejor». La arquitectura correcta «no es la de moda, es la que paga las cuentas».

## Notas críticas

- Microlección con analogías memorables y mensaje anti-hype; el título porcentual («90 %») es gancho, señalado. Sin patrocinios. Sin garbiñeos relevantes (subtítulos limpios).

## Cruces

- **Par directo con WL-823** (CQRS en microservicios — la misma decisión vista desde el patrón) — hilo arquitectura ×2 del relevo; cruza el hilo «ya no escribo código»/orden-sobre-hype (WL-739/740) y [[paradoja-jevons-software]] tangencial. Hilo arquitectura (WL-726+823+824) cableado sin página nueva (criterio T32/T37).
