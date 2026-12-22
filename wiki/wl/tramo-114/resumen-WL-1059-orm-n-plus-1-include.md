# WL-1059 — Tu ORM no es lento, lo estás usando mal (TheDebugDuck)
![Thumbnail](https://i.ytimg.com/vi/sOsCAIbhxOY/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-23-tu-orm-no-es-lento-lo-estas-usando-mal.md (YouTube sOsCAIbhxOY, canal TheDebugDuck, 2026-08-23, es con subs automáticos, 15:51).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — uso correcto de ORMs, N+1 y proyecciones.

## Qué es

Explicación con un caso concreto (un worker de emails que en producción se desmorona mientras en local «funciona al instante») de **por qué los ORMs generan consultas sobrantes** y cómo diagnosticarlas y corregirlas. Tesis: el ORM no es el enemigo ni es lento; el problema es usar la herramienta de **escritura** (sesiones, tracking) para **lecturas simples** sin mirar el SQL que genera.

## Conceptos clave

- **Lo que el ORM hace realmente**: no traduce «pedidos y usuarios» a un SQL justo; abre una **sesión** (persistence context en Hibernate, change tracker en Entity Framework) — una mesa de trabajo en RAM que dura lo que dura el request/job. Cada fila tocada se convierte en un objeto con **todas las columnas**, guardado en un **mapa por ID** (pedir el mismo usuario dos veces no golpea la BD) y sujeto a **dirty checking** (compara estado al cargar vs. al guardar para decidir el UPDATE). Metafóra central: el ORM no trae la lámpara que pediste, trae «la mudanza del hogar» que definió el contrato de relaciones del modelo (User→orders→items→product→images).
- **Include masivo**: reusar el `find` con includes que ya existía en el proyecto trae pedidos viejos, productos y comentarios que el template no necesita; en producción (clientes con años de historial) eso escala. En local pasa inadvertido porque solo hay un registro de prueba.
- **N+1 (lazy loading)**: 50 envíos pendientes en una query se ven bien, pero tocar `shipment.items` o `shipment.customer` dentro del bucle dispara un SELECT por fila → 1 + 50 viajes extra, cada uno ocupando una conexión del pool y sumando latencia. **El diagnóstico es mirar los logs de SQL** (todos los ORMs lo permiten): un SELECT inicial seguido de select…where id=N una y otra vez es N+1. Con datos de prueba son 3 selects; con la cola llena, miles.
- **El otro extremo también es malo**: sustituir lazy loading por un include/join gigante genera **producto cartesiano** (1 pedido + 10 ítems + 5 imágenes = 50 filas) que el ORM debe parsear en memoria; si las imágenes están en la BD, además viajan por red. (Prisma `include`, EF `thenInclude`, Hibernate `join fetch` — mismo resultado.)
- **Casos reales**: **GitLab 2021** — un endpoint de runners ejecutaba >20.000 queries por petición (Active Record hidratando todo en bucle); la solución fue quitar la hidratación innecesaria: de 20.000 a <100, sin dejar Rails. **Stack Overflow 2011** — en las lecturas pesadas escribieron SQL parametrizado a mano y nació **Dapper** (página de 200 ms a 50 ms); donde había transacciones complejas mantuvieron el ORM.
- **Criterio final**: ¿el bloque de código **modifica** un registro complejo o solo **lee**? Escribir → ORM con sesión y transacción (ideal: cabecera + líneas + rollback en un solo viaje). Leer para un email/listado/reporte → **proyección ligera sin tracking** (`asNoTracking` en EF, `select` explícito en Prisma, DTO o consulta nativa en Hibernate). El SQL manual, siempre parametrizado y aislado en la capa de datos — nunca strings concatenados.
- **Code review en doble vía**: pedir ajustar includes descontrolados a proyecciones, pero auditar el SQL a mano (parametrización, seguridad). Y advertencia sobre la IA: si no le das especificaciones claras, genera el `find` con includes gigantes copiado de los ejemplos de internet — tipado, limpio y verde en tests locales, y explota en producción.

## Relacionado

- Par con fuentes de BD en la wiki: índices, transacciones SQL, SQLite.
- Cruza con la temática de agentes de código: los LLM replican los antipatrones de los ejemplos públicos si no se les da contexto del esquema real.
