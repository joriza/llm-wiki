# Consolidación del tramo 114 (post-ingesta backlog WL-906..WL-1279)

Consolidación aplazada por diseño en el cierre del tramo (log 2026-12-19): páginas de concepto/entidad, cruces, duplicados, overview y síntesis.

## Specs
- S1: "consolidación ... revisar los resúmenes acumulados pendientes; crear/actualizar páginas de concepto y entidad; fusionar conceptos duplicados en páginas únicas; construir referencias cruzadas; señalar contradicciones entre fuentes; actualizar overview.md y sintesis.md" (AGENTS.md, operación 3).
- S2: resolver los pares duplicados detectados por el lint 2026-12-22 (log.md): WL-155/WL-1203, WL-217/WL-1250, WL-216/WL-1253, WL-475/WL-1228, WL-407/WL-1234, WL-869/WL-1214, WL-877/WL-1275, WL-467/WL-1172, WL-748 vs WL-1172.
- S3: páginas de concepto ÚNICAS para temas transversales (nunca duplicar contenido; enlazar con [[...]] desde cada dominio).
- S4: registrar todo en log.md; commit por unidad.
- S5: propuestas de división de dominios SOLO como propuesta al usuario, sin ejecutar.

## Tasks
- T1 (S2) ✅ commit 122f627a6: revisar los 9 pares duplicados; decidir mismo-video vs videos-distintos; fusionar/cruzar según evidencia; registrar en log.md.
- T2 (S3) ✅ commit 3fbbf08a3: páginas de concepto transversales emergentes del tramo 114 (temas repetidos en ≥3 fuentes de dominios distintos).
- T3 (S3) ✅ commit 3fbbf08a3: entidades de entidad para canales/personas con ≥3 fuentes nuevas del tramo sin página.
- T4 (S1) ✅ commit 0acdc2fb2: cruces [[...]] desde resúmenes del tramo hacia las páginas nuevas.
- T5 (S1) ✅ commit 7ce199361: actualizar overview.md y sintesis.md.
- T6 (S5) ✅ commit anterior: propuesta de división de dominios para el usuario.

## Log
- L1: "realice el lint" → lint ejecutado (log.md 2026-12-22, commit 975711555); usuario aprobó consolidación con "si".
- L2: T1 completo (worker mxytjdyl-1-2df0 + integración): 9 pares = mismo video; WL-748/WL-1172 distintos. 9 descartados retirados (git rm), filas de index limpias, log.md registrado. Commit 122f627a6.
- L3: T2-T5 integrados por el orquestador (workers mxytjqe3-2-enmv): 10 páginas nuevas, 10 cruces núcleo, overview/sintesis/log actualizados. Commits 3fbbf08a3, 0acdc2fb2, 7ce199361. Restante: T6 (propuesta de división de dominios) — presentada al usuario en la conversación; requiere decisión humana.
- L4: T6 ejecutado con aprobación del usuario («Dividir solo general/»): 55 migraciones git mv, index/dominios/log actualizados. Feature completa.
