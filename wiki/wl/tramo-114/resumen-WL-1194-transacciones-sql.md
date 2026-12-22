# WL-1194 — Transacciones SQL desde cero: lo que necesitas para usarlas (Torti Code)
![Thumbnail](https://i.ytimg.com/vi/9N-ndDvIzWo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-11-transacciones-sql-desde-cero-lo-que-necesitas-para-usarlas.md (YouTube 9N-ndDvIzWo, canal Torti Code, 2026-10-11, ES con subs automáticos, 12:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** — fundamentos de bases de datos: transacciones, aislamiento y concurrencia.

## Qué es

Tutorial conceptual sobre **transacciones SQL** construido sobre un caso con heladera de por medio: dos compras concurrentes de la última unidad. Tesis central: envolver el código en `BEGIN`/`COMMIT` no basta — el **aislamiento y las operaciones elegidas** determinan si la decisión concurrente es correcta.

## Conceptos clave

- **Qué agrupa una transacción**: varias operaciones como unidad de trabajo — `commit` confirma todas, `rollback` deshace todas. Ejemplo: reducir stock + registrar pedido deben quedar juntos; si falla el insert, ninguna escritura queda confirmada. El límite de la unidad lo diseña quien programa: la base no adivina qué reglas de negocio considera inseparables.
- **La trampa de la lectura-escritura separada**: ambas compras leen stock=1, calculan 1−1 y escriben 0; dos pedidos para una unidad. Una restricción de «stock no negativo» no la detecta. El problema: tomar dos decisiones sobre una disponibilidad que cada solicitud creyó suya. La condición de compra quedó separada de la modificación que debía reservarla.
- **La solución idiomática**: un **UPDATE condicional** (`UPDATE ... SET stock = stock - 1 WHERE id = ? AND stock > 0`) que la base comprueba al escribir, más la revisión de filas afectadas que informa el driver: 1 fila → reservado, insertar pedido y commit; 0 filas → rollback y «sin stock». Nunca traer el valor a la aplicación para devolver un resultado calculado con una lectura vieja.
- **Demostración con SQLite**: un solo escritor a la vez — la segunda conexión espera; al reanudar, su update encuentra stock 0 y no afecta filas. En **Postgres** con `read committed`, un update que encuentra una fila en modificación espera y reevalúa la condición sobre la versión confirmada. Advertencia honesta del autor: el comportamiento exacto depende del motor y del nivel de aislamiento.
- **ACID sin folklore**: atomicidad (descuento y pedido juntos o nada), consistencia (las reglas comerciales no las inventa la base: una FK o un CHECK no bastan para toda la política de venta), aislamiento (qué efectos de unas transacciones observan otras — no es una pared mágica; `serializable` puede rechazar y obligar a reintentar), durabilidad (commit ≠ backup: no protege contra borrar una tabla).
- **Técnicas complementarias**: `SELECT FOR UPDATE` para decisiones complejas manteniendo el bloqueo; transacciones **cortas** (nunca retener un bloqueo mientras el usuario llena un formulario o un servicio remoto responde); orden coherente de recursos para evitar **interbloqueos** (deadlock), con reintento completo y acotado en la aplicación.
- **El límite del commit**: confirmar en la base no confirma efectos de otros sistemas — si cobras por la API de pagos y luego haces rollback, el dinero no vuelve. Una compra real necesita estados (reserva pendiente, pago confirmado, cancelación), identificadores de operación y un proceso de recuperación. No dibujar una caja llamada «transacción» alrededor de dos sistemas y atribuirle una garantía inexistente.

## Relacionado

- Conecta con los datos que la encuesta WL-1193 recoge: SQL y Postgres son lo segundo y primero que la IA sugiere — este es el fundamento que hay que saber para verificar esas salidas.
- Dominio informatica-teoria (fundamentos de BD); cruza con informatica (aplicaciones web con backend) y con el vídeo de concurrencia y paralelismo que el propio autor referencia.
