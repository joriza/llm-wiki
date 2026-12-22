# WL-1187 — Este ERROR con fechas está matando tus consultas (hdeleon.net)
![Thumbnail](https://i.ytimg.com/vi/LoCT067AuLc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-28-este-error-con-fechas-esta-matando-tus-consultas.md (YouTube LoCT067AuLc, canal hdeleon.net, 2026-09-28, ES con subs automáticos, 09:24).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — optimización de consultas SQL con índices sobre columnas de fecha.

## Qué es

Lección de rendimiento de base de datos, deliberadamente **fuera del tema IA**: el patrón casi universal de tener un campo `created_at` (datetime) en cada tabla y filtrar por rangos de fechas se vuelve un problema serio cuando la tabla crece a millones de registros. Demostración sobre una tabla de prueba con 5 millones de filas.

## Conceptos clave

- **El problema**: consulta por rango de un día (`BETWEEN` 1º de junio 2025, inicio y fin del día) sobre la tabla sin índice: ~3 segundos por ejecución. Con pocos usuarios pasa desapercibido; el sistema "empieza a colapsar" y nunca se sospecha de la fecha.
- **La solución base**: índice **B-tree** sobre la columna de fecha. B-tree y no hash porque el hash no sirve para comparaciones de orden (`<`, `>`, `BETWEEN`) mientras que B-tree mantiene secuencia. La consulta baja de 3 s a ~1 s.
- **Por qué es seguro indexar fechas de creación**: son **inmutables** (se escriben una vez) y **secuenciales** (cada insert va "al final"), así que la recalibración del índice en cada inserción/modificación es mínima. Si la columna no se va a buscar, no poner índice.
- **"El asesino de los índices"**: envolver la columna en funciones — `DAY()`, `MONTH()`, `YEAR()` — para filtrar "los cumpleaños de junio", por ejemplo. Al aplicar una función sobre la columna, **el optimizador ignora el índice** y la consulta empeora incluso frente a no tenerlo (3,7 s vs 1 s). La regla: siempre rango (`BETWEEN` con los límites computados fuera de la consulta).
- **Alta concurrencia de inserción**: si la tabla recibe inserciones masivas, el índice de fecha puede ser contraproducente por el costo de recalibración. Alternativa: **índice compuesto** fecha + otro campo que siempre acompañe la búsqueda (id de usuario, categoría, tenant/cliente) — mayor velocidad cuando el diseño detecta que las búsquedas siempre van en conjunto.

## Relacionado

- Concepto transversal con informatica/ (diseño de BD, índices) y con cualquier dominio con backend.
- Contraste de tono: el autor critica explícitamente la saturación de contenido IA ("diabetes por IA") — par con las piezas de critica-tecnologica/ sobre fatiga de contenido.
