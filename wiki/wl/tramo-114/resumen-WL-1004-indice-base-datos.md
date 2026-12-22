# WL-1004 — Cómo funciona un índice en una base de datos (explicado fácil) (Torti Code)
![Thumbnail](https://i.ytimg.com/vi/ya_eWbTfHXE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-25-como-funciona-un-indice-en-una-base-de-datos-explicado-facil.md (YouTube ya_eWbTfHXE, canal Torti Code, 2026-09-24, ES con subs automáticos, 13:33).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — fundamentos de bases de datos relacionales (B-trees, planificador, índices compuestos).

## Qué es

Explicación visual del **índice de base de datos** con la analogía del archivo de un colegio: cajas sin orden (páginas de 8 KB), fichero alfabético (índice) y cajones con pestañas (niveles del árbol). Cifras reales medidas en PostgreSQL 18 con 10 millones de filas: búsqueda sin índice = 105 ms y 140,000 páginas leídas; con índice = 40 µs y 5 páginas.

## Conceptos clave

- **Sin índice**: lectura secuencial — el motor abre todas las páginas y compara cada fila; paralelismo (3 procesos) baja el tiempo pero no las páginas leídas.
- **Árbol B**: raíz → páginas intermedias → hojas ordenadas con (valor, ubicación de la fila). Con 10M correos: raíz + 2 niveles intermedios + hojas; cada página apunta a más de 100 inferiores, así que la altura crece logarítmicamente. Las hojas enlazadas en orden permiten búsquedas por rango (clientes de marzo). MySQL, SQL Server y SQLite usan variantes de la misma familia.
- **Costo**: cada índice se paga en cada INSERT (1M filas: 2 s con 1 índice vs ~8 s con 4) y en disco (el índice de correo ocupa 547 MB, la mitad de la tabla). Por eso no se indexa todo.
- **Planificador**: estima con estadísticas de muestra cuántas filas traerá la consulta y elige el camino más barato. Si la condición abarca una fracción grande (3 de cada 10 clientes), leer toda la tabla es más rápido que usar el índice; con pocas filas (5,000 clientes de Puntarenas) usa el índice (5 ms vs 160 ms). Se inspecciona con `EXPLAIN`.
- **Cuándo el índice no sirve**: comodín inicial (contiene "texto") — el orden no ayuda; funciones en la condición (`lower(correo)`) — exige un índice de expresión sobre ese mismo cálculo; índice compuesto (apellido, nombre) — acelera si la consulta fija las primeras columnas pero no si solo pide la segunda.
- **Caso real**: GitJob (marzo 2021) cambió el orden de un índice para acelerar una consulta y otra que dependía de él pasó a recorrer la tabla completa — 1 h 10 min de incidente.
- Menciona el problema **N+1** como secuela (consulta por fila en pantalla con 100 pedidos).

## Relacionado

- Base conceptual para cualquier página de informatica/ sobre PostgreSQL, rendimiento y modelos de datos.
- Cruza con self-hosting/ si hay páginas que usan bases de datos en servicios propios.
