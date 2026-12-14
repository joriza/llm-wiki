# WL-802 — You've been parsing JSON Wrong
![Thumbnail](https://i.ytimg.com/vi/YrVR09v78Dc/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2025-10-10-you-ve-been-parsing-json-wrong.md`
- **Video**: https://www.youtube.com/watch?v=YrVR09v78Dc
- **Canal**: DevOps Toolbox (1.ª fuente del canal)
- **Publicado**: 2025-10-10 · **Duración**: 13:27 · **Idioma**: en (subtítulos MANUALES)
- **Dominio destino previsto**: informatica/ (CLI/datos)

## Qué trata

Introducción al ecosistema de herramientas para tratar JSON desde la línea de comandos, con **jq** como protagonista («SED + GREP + AWK para JSON») y un recorrido por sus alternativas.

## Contenido

- **El problema**: archivos de log con miles de líneas de JSON anidado — «buscar una aguja en un pajar»; dato citado: la memoria de trabajo retiene ~4 elementos a la vez. La salida coloreada de `jq . archivo` ya ayuda, pero jq es un lenguaje completo: filtrado, manipulación, transformación.
- **Fundamentos demostrados**: el punto (`.`) = objeto entero; acceso por índice y por clave; el iterador (`.[]`) para extraer campos de cada objeto de un array; `-r` (raw, sin comillas) y `-c` (compacto); rangos de arrays; operadores de comparación para filtros; `del()` para limpiar campos del resultado; `keys`; construcción de objetos con pipes; selección condicional (miembros con cierta skill).
- **Caso real — logs**: sobre un log de 858 líneas, contar elementos correcto con `length` tras envolver en `[ ]` (66 objetos), filtrar por log level, regex y operadores matemáticos; jq en scripts, servidores de automatización y pipelines CI como «daily driver» del autor.
- **Ecosistema**: **gojq** — implementación en Go con mensajes de error amables (jq no lo es) y salida YAML opcional; **jaq** — port en Rust (más rápido, sintaxis igual); **yq** — la misma sintaxis para YAML; **gron** — aplana el JSON en líneas «grepables» («poor man's jq», ideal para explorar); **nushell** — el salto final: shell con datos estructurados nativos, filtrado tipo tabla (`where salary > ...`) y conversión JSON↔YAML↔formatos; recomendación: si usás jq a diario, mirar nushell.
- Consejos prácticos: siempre validar/estructurar la salida de `curl` con jq (ejemplo con la API de commits de GitHub).

## Notas críticas

- Patrocinio central de plataforma de IA empresarial («Area» — ASR sin confirmar) EXCLUIDO de la síntesis; el contenido técnico es ajeno al patrocinio. Subtítulos manuales en inglés; sin garbiñeos relevantes («Krabland Jack»≈creado en Rust, «Jake»=jq, «JQJQ/jq-power-of-three»≈jq 1.8).

## Cruces

- Cruza [[agentes-de-codigo]]/hilo DevOps (jq como tool clásica de pipelines junto al IaC de WL-800/801) y [[resumen-tutorial-duckdb-la-bbdd-rapida-y-ligera-ideal-para-analitica-etl-scripting-micro]] (herramientas CLI de datos); nushell afín al hilo shell/terminal. Candidata para consolidación: «herramientas CLI de datos» (jq/yq/gron vs DuckDB).
