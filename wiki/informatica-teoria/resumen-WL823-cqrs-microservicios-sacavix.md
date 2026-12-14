# WL-823 — El patrón CQRS en la arquitectura microservicios
![Thumbnail](https://i.ytimg.com/vi/Tx-x_xackwg/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica-teoria/2022-09-23-el-patron-cqrs-en-la-arquitectura-microservicios-cqrs-microservicios.md`
- **Video**: https://www.youtube.com/watch?v=Tx-x_xackwg
- **Canal**: SACAViX Tech (by Yoandy) (1.ª fuente del canal; backend/microservicios)
- **Publicado**: 2022-09-23 · **Duración**: 32:59 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica-teoria/ (arquitectura)

## Qué trata

Clase completa (33 min) sobre el patrón **CQRS** (Command Query Responsibility Segregation): qué es, por qué existe, variantes, el problema de consistencia con un ejemplo concreto y cuándo (no) usarlo.

## Contenido

- **La separación**: comandos (escrituras — acciones que cambian estado, «se envían para procesar y NO devuelven datos»: cambio de paradigma) vs consultas (lecturas que devuelven DTOs que no encapsulan conocimiento del dominio). Modelo de escritura general vs modelo de lectura desnormalizado.
- **Las motivaciones**: ratios asimétricos (un blog: pocas escrituras, muchas lecturas), contención en BD relacionales ante lectura+escritura concurrente sobre la misma tupla, límites de escalado horizontal (MySQL no soporta tolerancia a particiones — teorema CAP), capacidad de búsqueda y mantenibilidad — y la frase clave: «en muchos casos, para mejorar el rendimiento hay que servir datos desactualizados».
- **El patrón**: API de escritura (BD relacional normalizada) + API de lectura (BD desnormalizada — vistas materializadas en relacionales, BD NoSQL, o servicios cloud como AWS) con **sincronización** entre ambas (deltas/eventos); escalado independiente (2 instancias de escritura, 20 de lectura).
- **Variantes**: (1) una sola aplicación con capas bien separadas + réplicas de lectura; (2) dos aplicaciones separadas con BD por cada una; (3) a gran escala: sincronización por **event sourcing** — la BD de escritura emite una secuencia ordenada de eventos y la de lectura los consume reconstruyendo su estado. Matiz importante: **CQRS ≠ Event Sourcing** — son cosas diferentes que «muchas veces se complementan».
- **El problema de consistencia (lo mejor del video)**: ejemplo del crédito — el servicio valida en la BD de lectura («usuario apto»), pero al escribir en la BD de escritura el usuario ya está en la lista negra (la sincronización se demoró): inconsistencia clásica. La solución es **cambiar la mentalidad**: no prometer en el momento — «no se le puede decir sí aunque la validación dé sí»; el sistema otorga condicional y luego **envía un email** confirmando o rechazando (consistencia eventual asumida por diseño).
- **Cuándo usarlo (y cuándo no)**: entornos de altísima concurrencia con comandos granulares y necesidades de lectura masiva separable — y la advertencia explícita: «es un problema usarlo si no se utiliza adecuadamente; puede traer más problemas de los que soluciona». La consistencia eventual en sistemas distribuidos «es un problema» con estrategias de mitigación (tema para otro video).

## Notas críticas

- Clase estructurada con ejemplo de fallo real incluido (raro y valioso en este género); balance de pros/cons honesto. Sin patrocinios. Garbiñeos: «ser urs/squares/sqrs»=CQRS, «my seewell/mysy hueso»=MySQL, «dto», «bioelectura»=API de lectura, «la flaca»≈[ruido], «db1/db2».

## Cruces

- Cruza el hilo arquitectura (WL-726 aDevSays — crítica del SDD, hexagonal), el dominio `informatica-teoria`, y el hilo datos/pipelines del tramo (WL-805 Kafka como mecanismo natural de la sincronización por eventos del CQRS); par conceptual con WL-816 (inmutabilidad/eventos vs estado mutable) y [[resumen-WL824-microservicios-vs-monolito-modular-anndev]] (la misma decisión vista desde el patrón); hilo arquitectura (WL-726+823+824) cableado sin página nueva (criterio T32/T37).
