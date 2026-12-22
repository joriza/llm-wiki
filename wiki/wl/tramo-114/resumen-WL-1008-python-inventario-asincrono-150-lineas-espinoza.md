# WL-1008 — Gestor de inventario profesional en Python asíncrono en 150 líneas (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/XC97Ck0c0fs/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-03-crea-un-gestor-de-inventario-profesional-en-python-asincrono-en-150-lineas.md (YouTube XC97Ck0c0fs, canal Código Espinoza - Automatiza tu Vida, 2026-10-03, ES con subs automáticos, 10:02).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/** — asyncio aplicado a un caso real de inventario con SQLite.

## Qué es

Tutorial que construye un gestor de inventario asíncrono en ~150 líneas de Python puro (sin framework), pasando de 24 movimientos/segundo en la versión ingenua a ~100.000/segundo, con cuatro decisiones de diseño. El valor no está en el benchmark sino en la lección de ingeniería final: la prueba de carga pasó en verde con un bug de concurrencia dentro.

## Conceptos clave

- **La regla vive en el modelo (decisión 1)**: el "no vender stock negativo" se implementa dentro del propio `UPDATE` SQL (`SET stock = stock + x WHERE stock + x >= 0`), no con un `if` en Python — leer y escribir en un solo paso elimina la ventana de carrera entre tareas. Clase inmutable con `frozen` y `slots` para memoria. SQLite en modo **WAL** (los lectores no bloquean al escritor) y `aiosqlite` para liberar el event loop.
- **Productor-consumidor con cola y lotes (decisión 2)**: patrón restaurante — `asyncio.Queue` con tope de 10.000 (**backpressure**: frenar la entrada antes que reventar la memoria); un único escritor consume en lotes de 500 con `executemany` y un commit por lote (de 300 commits a 1 cada 500). `rowcount` identifica los rechazados sin `if` extra. Un solo escritor a la vez: en vez de pelear contra la limitación de SQLite, el diseño la respeta.
- **Webhook sin framework y apagado limpio**: `asyncio` puro lee cabeceras/JSON, valida todo antes de encolar y responde 202 antes de grabar; `shutdown()` de Python 3.13 para drenar la cola al apagar (sin centinelas ni trucos).
- **Protección de APIs externas (decisión 3)**: rate limiting con decorador que reparte turnos (200/s; sin candado porque en asyncio una tarea solo cede el control en un `await`), timeout de 500 ms, y reintentos con espera creciente (0,1→0,2→0,4 s) usando el `except` con dos excepciones sin paréntesis de Python 3.14. Los fallos definitivos van a una lista de fallidos: una llamada mala no tumba las otras 99.000. **Coalescing de avisos**: si un producto cambia 50 veces en un segundo, se avisa una sola vez con el stock final (300→95 llamadas).
- **El candado que la prueba en verde no detectó (decisión 4)**: dos avisos del mismo producto pueden llegar en desorden (llamada lenta vs. rápida) y la tienda se queda con el dato viejo — vende unidades inexistentes. Solo se dispara con una coincidencia de milisegundos; la prueba de carga no lo encontró. Solución: **un lock por producto** (avisos del mismo producto en fila, productos distintos en paralelo). Moraleja central: «una prueba en verde dice que no encontró el error, no que no exista; la concurrencia no se prueba solo ejecutando, se razona».
- **Adaptaciones y límites declarados**: e-commerce (sustituir la tienda simulada), logística (transferencia = dos movimientos atómicos, ejercicio propuesto), control de equipos (serie como producto, stock 0/1); PostgreSQL cambia `aiosqlite` por asyncpg manteniendo la regla del `UPDATE`. Límites honestos: la cola vive en memoria (muerte del proceso = pérdida) y el webhook es mínimo (necesita FastAPI + auth para internet).

## Relacionado

- Cruza con contenido previo de asyncio/SQLite y con la temática de diseño concurrente; el patrón productor-consumidor y backpressure son transversales con self-hosting/servicios.
- El pico de canal (caso real de freelance, "el código profesional es el que sabe qué hacer cuando algo falla") conecta con la línea de crítica tecnológica y desarrollo personal/emprendimiento.
