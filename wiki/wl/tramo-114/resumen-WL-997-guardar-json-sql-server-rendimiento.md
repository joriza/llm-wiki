# WL-997 — Guardar JSON en SQL Server sin romper el rendimiento (Maxi Accotto | SQL Server · Fabric · Power BI)
![Thumbnail](https://i.ytimg.com/vi/66MMxku2D9Y/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-23-guardar-json-en-sql-server-sin-romper-el-rendimiento.md (YouTube 66MMxku2D9Y, canal Maxi Accotto | SQL Server · Fabric · Power BI, 2026-09-23, ES con subs manuales, 15:35).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — diseño de bases de datos relacionales (SQL Server), con decisiones medibles de rendimiento.

## Qué es

Guía práctica de un consultor de bases de datos sobre **cómo almacenar JSON en SQL Server sin degradar el rendimiento**: qué hacer, qué evitar y por qué. La tesis central es que JSON **no viene a reemplazar el motor transaccional** — es para persistir respuestas de API u otros datos semiestructurados, no para sustituir procedimientos almacenados o tablas relacionales.

## Conceptos clave

- **Separar los datos pesados de los transaccionales**: nunca mezclar JSON (ni imágenes) en la misma tabla que los datos de negocio. La tabla grande con `NVARCHAR(MAX)` empeora cada operación aunque la consulta no lea la columna JSON.
- **Por qué pesa aunque no se lea**: en un *scan*, el plan de ejecución arrastra todas las páginas. En su demo, la misma consulta sobre la tabla con JSON cuesta ~1.0085 frente a ~25 de la tabla separada — sin leer el JSON en ninguno de los dos casos.
- **Filegroup dedicado**: guardar la tabla anexa de JSON en un filegroup distinto permite backups/restores parciales (restaurar lo transaccional sin arrastrar gigas de JSON), porque SQL Server respalda por filegroup.
- **Mantenimiento**: el *rebuild* de índice de la tabla con JSON tarda ~25 s; el de la tabla separada, ~2 s. El clustered index también se hincha.
- **Tipo JSON nativo (SQL Server 2025 / Azure SQL)**: define la columna como `JSON` en vez de `VARCHAR(MAX)`. Ventajas: validación del documento, menos espacio (comparó 5 millones de registros) y mejores planes. En SQL Server on-premise sigue en *preview* — no apto para producción aún.
- **No abuses**: ni del JSON como sustituto del modelo relacional, ni de `OPENJSON`, ni de buscar dentro del JSON (con `VARCHAR(MAX)` exige columnas calculadas; con el tipo nativo permite índice, pero seguirá consumiendo CPU). Consultar dentro del JSON no es el caso de uso pensado — en la nube, esa CPU acaba en la factura.

## Relacionado

- Complementa la visión de arquitectura serverless de [[resumen-WL-1000-serverless-cuando-conviene]]: en ambos casos el mensaje es «la elasticidad o la comodidad tienen un coste que hay que medir».
- Mismo espíritu pragmático de rendimiento que la historiografía técnica del dominio historia-informatica (Maxtor, WL-998): la ingeniería gana al marketing cuando hay cifras.
