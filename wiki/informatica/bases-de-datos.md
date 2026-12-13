# Bases de datos (clúster T4)

- **Tipo**: página de concepto.
- **Dominio**: `informatica`.
- **Creada**: 2026-11-15 (consolidación de la ventana Vs + Docencia T4 — umbral ≥2 verificado por conteo real; el clúster estaba deferido en los resúmenes).
- **Fuentes**: [[resumen-FAV-452-sql-server-historia-sybase-archivo-del-futuro]] (historia cliente/servidor: Sybase → SQL Server) · [[resumen-FAV-463-anecdota-bd-sin-relaciones-sin-pk-tocode]] (anti-patrones: BD «relacional» sin PK/relaciones/tipos) · [[resumen-FAV-465-pool-conexiones-bd-escalar-usuarios-thedebugduck]] (connection pool: la fórmula real) · [[resumen-FAV-466-error-uuids-rendimiento-bd-thedebugduck]] (elección de PK: serial vs UUID).
- **Ver también**: [[bases-de-datos-especializadas]] (dominio python-practico — nicho analítico DuckDB).
- **Ver también**: [[informatica]] (página-hub del dominio).

## El concepto

Cuatro fuentes que cubren **todo el ciclo de una base de datos**: la historia (por qué es cliente/servidor), el anti-patrón (qué pasa sin diseño), la operación (cuántas conexiones soporta realmente) y el diseño fino (qué clave primaria elegir).

1. **Historia** (FAV-452): las bases de archivos no escalaban a usuarios concurrentes → arquitectura cliente/servidor (1984-1989): el motor centralizado lee tablas, aplica permisos y coordina transacciones. Sybase creó el núcleo; Microsoft lo llevó a Windows NT y ganó por efecto de plataforma, no por calidad de motor (detalle en [[historia-software-corporativa]]).
2. **El anti-patrón** (FAV-463): BD sin PK ni foreign keys, columnas dinámicas (`telefono_1..9` — violación de 1FN), todo `varchar` NULL y SQL injection en el login. Sin claves no hay normalización posible; sin integridad no hay reportes ni escalabilidad. Deuda técnica incobrable documentada con capturas.
3. **Operación** (FAV-465): el pool de conexiones es un **cuello de botella a propósito** para proteger al motor — `conexiones = cores × 2 + discos efectivos` (HikariCP/PostgreSQL): un servidor de 8 cores ≈ 17 conexiones, no 1000. Síntoma clásico: 504 con la BD al 2 % de CPU. Anti-patrones: pool leak (liberar solo en el camino feliz) y mantener una transacción abierta durante una llamada HTTP.
4. **Diseño de PK** (FAV-466): UUID v4 aleatorio rompe el B-tree (tormenta de I/O; en MySQL/InnoDB además reordena la tabla físicamente — precedente Instagram); el serial expuesto abre IDOR y filtra métricas; Snowflake (64 bits tiempo+shard) supera `MAX_SAFE_INTEGER` de JS (`id_str`); en BD distribuidas por rangos el problema se invierte y UUID v4 esparce carga (CockroachDB).

## La tesis transversal

Las decisiones «de infraestructura» (motor, pool, tipo de ID) son decisiones de **arquitectura de software** con consecuencias de producción verificables — y la intuición («más conexiones = más servicio», «UUID se ve más seguro») es sistemáticamente el error.

## Notas

- FAV-452 pertenece también al clúster [[historia-software-corporativa]] — página puente entre ambos conceptos.
- Ampliada en T48 (2026-11-16) con dos fuentes del backlog WL: [[resumen-WL261-transacciones-sql-aislamiento-thedebugduck]] (WL-261, informatica-teoria/ — niveles de aislamiento: la regla vive en una fila o en varias; update atómico vs `FOR UPDATE`; right skew) y [[resumen-WL280-error-fechas-consultas-hdeleon]] (WL-280, informatica-teoria/ — índice B-tree en fechas y el «asesino de índices»: funciones DAY/MONTH/YEAR que lo ignoran). Completan la capa de operación y diseño con transacciones y optimización de consultas.
- Ampliada en T49 (2026-11-16) con dos fuentes más del backlog WL: [[resumen-WL285-json-sql-server-rendimiento-maxi-accotto]] (WL-285, informatica-teoria/ — JSON en SQL Server: anti-patrón NVARCHAR(MAX) en la tabla transaccional, tabla anexa en filegroup separado, tipo JSON nativo 2025 en preview) y [[resumen-WL287-indice-base-de-datos-torti-code]] (WL-287, informatica-teoria/ — anatomía del índice B-tree, el planificador y sus casos trampa sobre PostgreSQL 18). La capa de rendimiento del clúster queda cubierta por tres voces (Accotto, Torti Code, hdeleon.net — este último texto plano por umbral).

## Actualización 2026-11-16 (consolidación T61)

Cruces nuevos del lote: WL-348 ([[resumen-WL348-google-sheets-base-datos-codigo-espinoza]], general/ — Sheets como BD y su límite real: la carrera de stock sin transacciones; migración a SQLite con la hoja como vista de solo lectura), WL-356/358 ([[archivo-del-futuro]], general/ — historia MySQL/MariaDB y Access) y WL-344 (método medir-primero sobre SQL heredado con N+1 masivo). Cluster SQL+historia consolidado.

**Actualización 2026-11-16 (consolidación relevo 1 del pedido L34)**: tres cruces nuevos — [[resumen-WL384-dbase-ashton-tate-xbase]] (WL-384: historia dBASE/Ashton-Tate/Xbase; el formato DBF abierto como origen de un ecosistema y de su caída por litigios), [[resumen-WL386-guias-despacho-sii-python]] (WL-386: validación de datos antes del sistema certificado — dígito verificador/patente como control de entrada) y [[resumen-WL394-revocacion-jwt-hdeleon]] (WL-394: sesiones como registros — revocación de JWT mediante identificador por sesión en BD).

**Actualización 2026-11-16 (consolidación relevo 2 del pedido L35)**: [[resumen-WL405-sqlite-archivo-del-futuro]] (WL-405, `informatica-teoria/`) añade la capa de historia+arquitectura de SQLite: motor embebido sin servidor (transacciones como «una sola decisión», WAL, amalgamación en C, VFS), dominio público con consorcio que cobra soporte (TH3 financia la biblioteca), disciplina de pruebas desproporcionada y lectura crítica de la cifra «motor más desplegado del mundo» (extrapolación de la propia fuente, no conteo). Límite operativo recordado: un solo escritor a la vez — no poner la base en una carpeta sincronizada como si fuera servicio remoto (contrapunto directo de WL-348/Sheets).

**Actualización 2026-11-16 (T76)**: +1 fuente — WL-424: durabilidad en SQLite embebida (rollback journal vs WAL, `.recover`, ruta de datos separada, respaldos con rotación y prueba de corte simulada). Primer caso de la página sobre bases embebidas de escritorio.
