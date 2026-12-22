# WL-799 — ¿Por qué nadie te contó esto? Funciones CUBO en Excel
![Thumbnail](https://i.ytimg.com/vi/eT7JrNfE5vw/hqdefault.jpg)

- **Fuente original (raw)**: `raw/general/2025-12-29-por-que-nadie-te-conto-esto-funciones-cubo-en-excel.md`
- **Video**: https://www.youtube.com/watch?v=eT7JrNfE5vw
- **Canal**: Influexcel (1.ª fuente del canal)
- **Publicado**: 2025-12-29 · **Duración**: 30:21 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: general/ (ofimática técnica)

## Qué trata

Microlección larga (30 min) sobre las funciones CUBO de Excel: cómo consultar el modelo de datos de Power Pivot con total flexibilidad de presentación, donde las tablas dinámicas «se quedan cortas».

## Contenido

- **Requisito previo**: un modelo de datos en Power Pivot (tablas de dimensión + tabla de hechos con relaciones); la conexión con las funciones CUBO es siempre «ThisWorkbookDataModel». Las expresiones internas son MDX escritas como texto entre comillas.
- **Conjunto CUBO (CUBESET)**: define un conjunto de valores de una dimensión (p. ej. usuarios); la expresión `.children` trae todos los niveles; el segundo argumento permite ordenar por una medida del modelo (grupo «measures»). **Cuentaconjunto (CUBESETCOUNT)** devuelve el número de elementos (15 usuarios en la demo).
- **Miembro CUBO (CUBEMEMBER)** + SECUENCIA: se puede pedir el elemento n-ésimo; combinando SECUENCIA (1..15) con Miembro CUBO se genera el listado completo dinámico en celdas — sin la estructura rígida de la tabla dinámica.
- **Rankings con MDX**: TOPCOUNT / BOTTOMCOUNT dentro del conjunto — top 5 por medida, ajustable a top 3 cambiando un número; filtros por elementos concretos.
- **Valor CUBO (CUBEVALUE)**: contextos (filas/columnas) + medida → cruces a medida; demo de reporte con periodos (año-mes) en columnas vía Miembro Rango CUBO (CUBEMEMBERPROPERTY para etiquetas) y las horas por persona rellenando la matriz.
- **Integración con segmentadores (slicers)**: los elementos seleccionados en un segmentador se pueden capturar como conjunto CUBO y reutilizar en fórmulas que no son funciones CUBO — incluidas las líneas de tiempo (timeline por fechas; matiz técnico: filtrar por mes implica los días de la tabla de hechos, no «un» elemento por mes).

## Notas críticas

- Microlección correcta y demostrada en vivo (con un error de sintaxis corregido al aire); título inflado leve («¿por qué nadie te contó esto?»), señalado. Fichero de práctica descargable en su web (mención, no venta dura). Garbiñeos: «BM rango cubo»≈Miembro Rango CUBO, «meures/measures»=Measures, «tabla de o»=tabla dinámica.

## Cruces

- Par técnico directo con WL-729 (Excel como infraestructura crítica oculta) y WL-793 (Python+Excel): aquí la versión «modelo de datos interno» de Excel. Umbral Excel ×3 cerrado en relevo 3: página nueva [[excel-infraestructura-critica]] (WL-729/793/799).
