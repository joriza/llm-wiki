# WL-805 — Creación de una Data Pipeline con KPIs paso a paso (Fluent Bit, Kafka, Python y Postgres)
![Thumbnail](https://i.ytimg.com/vi/3efyJxUG2Y0/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2023-06-01-creacion-de-una-data-pipeline-con-kpis-paso-a-paso-con-fluentbit-kafka-python-y-.md`
- **Video**: https://www.youtube.com/watch?v=3efyJxUG2Y0
- **Canal**: NullSafe Architect (1.ª fuente del canal; «videoblog de la informática corporativa»)
- **Publicado**: 2023-06-01 · **Duración**: 38:46 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica/ (datos/pipelines)

## Qué trata

Laboratorio completo de una data pipeline: extraer logs de nginx → encolar en Kafka → procesar con Python → guardar KPIs en PostgreSQL → consultar con Cloud DBeaver.

## Contenido

- **Arquitectura por piezas intercambiables**: Fluent Bit (extrae y parsea el log de nginx), Kafka (cola que actúa de **buffer** ante picos y ayuda a escalar el procesado), un script Python como procesador (con la advertencia de que podría ser Spark/Flink — el canal tiene vídeos de ambos — o cualquier otra tecnología), PostgreSQL como destino (con alternativas time-series posibles) y Cloud DBeaver (editor web para consultar BD; alternativa: Jupyter notebooks).
- **Infra**: todo levantado con Docker Compose (network + Postgres user/pass + DBeaver en 8080); conexión a Postgres configurada desde DBeaver (5432) y tabla de KPIs con tres campos: `kpi` (nombre: peticiones/segundo/minuto/día/año), `value` y la parte temporal (`minute_part` etc. — «la clave» de cada granularidad).
- **Fluent Bit**: instalación trivial (binario sin dependencias; el «otro» Fluentd, basado en Ruby, sí las tiene — funcionalmente equivalentes); dos ficheros: **parser** (cómo entender el formato del log nginx: regex + time_key/time_format — «en Internet hay YAMLs ya hechos» para cada servidor: nginx ≠ Tomcat ≠ Apache) y **input/output** (`Tail` sobre la ruta del log, `read_from_head true` para logs históricos, output a Kafka con `match *`).
- **Python**: dependencias kafka-python y psycopg2; consumidor con **group_id** (matiz Kafka: 4 clientes del mismo grupo se reparten las particiones); lectura con logging en vez de print; inserción del KPI con timestamp en milisegundos convertido a fecha y `minute_part` extraída por split de «:».
- **El truquillo central (y la moraleja)**: escribir los KPIs pre-agregados por unidad de tiempo en el insert (rápido y fácil) en lugar de recalcular sobre millones de filas crudas («tremendamente lento» — lo que Apache Flink intenta acelerar). Cita final: «los malos técnicos encuentran soluciones difíciles a problemas fáciles; los buenos, soluciones fáciles a problemas difíciles». Resultado verificado en DBeaver: `SELECT * FROM test.kpis` — «el 03-04-2023 a las 10 h tuve 136 peticiones»; filtros por día/KPI con WHERE.

## Notas críticas

- Laboratorio didáctico completo y verificable punta a punta; sin patrocinios (mención propia de su Reddit y de vídeos previos del canal — contexto, no venta). Garbiñeos normalizados solo aquí: «postres/posgrasd»=Postgres/PostgreSQL, «deviver/DBeaver», «fluen/fluentbit»=Fluent Bit, «súpiter notebook»=Jupyter Notebook, «Psycho G2»=psycopg2, «caza consume»=Kafka consumer.

## Cruces

- Cruza [[self-hosting]]/[[docker-homelab]] (laboratorio Docker Compose), [[pi-hole]] tangencial (logs de nginx), y el hilo datos/CLI del tramo (WL-802 jq — otro tramo del mismo dominio de tratamiento de logs). Candidata para consolidación: «pre-agregación de KPIs en el pipeline» (×1) y par con DuckDB (analítica local).
