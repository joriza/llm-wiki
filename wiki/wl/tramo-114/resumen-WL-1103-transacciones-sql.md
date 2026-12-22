# WL-1103 — Lo que NUNCA te explicaron de las Transacciones en SQL (TheDebugDuck)
![Thumbnail](https://i.ytimg.com/vi/DBOuemO4q0k/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-10-lo-que-nunca-te-explicaron-de-las-transacciones-en-sql.md (YouTube DBOuemO4q0k, canal TheDebugDuck, 2026-10-10, es con subs automáticos, 16:01).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — fundamentos de bases de datos (aislamiento y concurrencia) desde la práctica backend.

## Qué es

Explicación de los **4 niveles de aislamiento** (read uncommitted, read committed, repeatable read, serializable) construida sobre casos reales de concurrencia: la tesis es que el nivel peligroso no es el más complejo, sino el que tu app ya usa por defecto sin que lo hayas revisado (`SHOW transaction isolation` en Postgres).

## Conceptos clave

- **Atomicidad ≠ aislamiento**: atomicidad es el todo-o-nada de una transacción (begin/commit/rollback); aislamiento es *qué ve mi transacción de lo que hacen las otras* al mismo tiempo. Dos transacciones perfectamente atómicas pueden chocar.
- **Read uncommitted / NOLOCK**: permite dirty reads — B lee stock=20 que A nunca confirmó y luego hace rollback. Postgres lo trata internamente como read committed (las lecturas sucias se consideran demasiado peligrosas). Tolerable en reportes, señal de alerta en pagos o cupos.
- **Read committed** (default de Postgres, Oracle y SQL Server): no lees cambios sin confirmar, pero el patrón clásico *select saldo → calcular en la app → update* falla igual: entre el select y el update otro commit cambió el saldo. La corrección no es cambiar el nivel sino mover el cálculo dentro de la operación: `UPDATE cuenta SET saldo = saldo - 80 ...`.
- **Repeatable read**: snapshot al inicio de la transacción; tus lecturas siguen viendo el estado inicial aunque otros hagan commit. Ojo: mismo nombre ≠ mismo mecanismo — MySQL/InnoDB añade next-key y gap locks (deadlocks que no verías en Postgres).
- **Serializable**: garantiza que el resultado equivale a algún orden secuencial; Postgres lo implementa con *serializable snapshot isolation* y al detectar conflicto lanza el error 40001 — no es un fallo, es el nivel funcionando; la app debe capturarlo y reintentar. Es un contrato: la BD garantiza consistencia, tú garantizas reintentos.
- **Write skew** (caso de los dos médicos de guardia): cada transacción lee correctamente la fila del otro, ambas hacen commit y la regla («siempre uno disponible») se rompe. Repeatable read no lo detecta; serializable sí. Otro caso: dos solicitudes de $300.000 sobre un cupo de $500.000 — ambas leen suma=0 y ambas insertan.
- **Soluciones quirúrgicas antes de subir el nivel global**: comprobar la condición en el propio UPDATE (`WHERE reservado + monto <= limite` y mirar filas afectadas) o bloquear primero una fila común (`SELECT ... FOR UPDATE`) para serializar solo esa cuenta, no toda la app.
- **Método de diagnóstico**: revisar el nivel real de la BD, mirar dónde está begin/select/cálculo/insert, verificar cuánto tiempo queda abierta la transacción (una llamada a API externa dentro de la transacción sostiene locks) y probar con requests concurrentes reales — secuencialmente el error nunca aparece.

## Relacionado

- Dominio informatica/ (fundamentos BD). Complementa el eje backend/SQL de la wiki.
