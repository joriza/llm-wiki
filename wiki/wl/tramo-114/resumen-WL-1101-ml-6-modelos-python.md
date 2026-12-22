# WL-1101 — Todo el machine learning en un solo video: los 6 modelos que usa tu empresa, escritos en Python (Código Espinoza - IA y Machine Learning)
![Thumbnail](https://i.ytimg.com/vi/n_lfGiKs3qQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-07-todo-el-machine-learning-en-un-solo-video-los-6-modelos-que-usa-tu-empresa-escri.md (YouTube n_lfGiKs3qQ, canal Código Espinoza - IA y Machine Learning, 2026-10-07, ES con subs automáticos, 16:47).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/** — 6 scripts de ML clásico con pandas/scikit-learn/statsmodels; candidata alternativa informatica/.

## Qué es

Video-enseñanza que reduce el ML clásico «de tablas» de una empresa a **seis scripts de 17–28 líneas** (pandas + scikit-learn; statsmodels solo para el sexto), uno por pregunta de negocio: predecir un número (regresión), clasificar (¿quién se va?), agrupar (clustering), detectar lo raro (anomalías), recomendar y pronosticar (series de tiempo). Los datos son sintéticos con semilla fija (declarado explícitamente); las métricas citadas salen de correr cada archivo. La tesis fuerte: **el modelo nunca fue la parte difícil** — lo difícil está antes (qué error se permite) y después (quién revisa que el resultado no mienta).

## Conceptos clave

- **Regresión lineal**: el modelo «más aburrido» es el más usado (encuesta Kaggle 2020). Recupera los coeficientes reales (40 ventas por unidad de publicidad, 0,49 por visita; R² 0,97). Entregable de oficina: «cada punto más de publicidad trae ~40 ventas» + simulación gratis de escritorio — válida solo dentro del rango visto.
- **Clasificación (random forest, 200 árboles que votan)**: la **trampa nº 1** — una exactitud del 82% suena bien hasta ver la línea base: con 41% de churn, un modelo tonto acierta ~60%. Lo que manda es **recall** (75%) vs **precisión** (80%), según el coste de cada error (regalar un descuento cuesta poco; perder un cliente, mucho). Las importancias de variables (uso mensual 40%, reclamos 36%, antigüedad 24%) son el output que entiende un gerente.
- **Clustering (K-means)**: sin etiquetas, con **StandardScaler** obligatorio (si no, el gasto aplasta a las compras — error común de una línea). El fallo más traicionero: con k=2 el silhouette (0,82) supera al de k=3 (0,74) aunque el autor *sabe* que hay tres grupos — «el modelo siempre devuelve el número de grupos que pediste; que existan en tu negocio lo dice alguien que conoce a los clientes».
- **Anomalías (Isolation Forest)**: un punto raro queda aislado en pocos cortes aleatorios. Atrapó 5/5 facturas falsas con 6 falsas alarmas; el parámetro `contamination=0.01` significa que **tú decides cuántas alertas recibir**, no el fraude.
- **Recomendación**: sin scikit-learn — similitud por co-compra («quienes compraron esto también compraron») en ~6 líneas. **Arranque en frío**: sin historial no hay nada que sumar; respaldo poco glamuroso: recomendar lo más vendido hasta el segundo pedido. Confesión metodológica: la primera versión evaluaba con la compra escondida incluida (espiar la respuesta, 87%); recalculando sin ella, 82%.
- **Series de tiempo (statsmodels, Holt-Winters multiplicativa)**: corte **por fecha** (3 años entrenan, el cuarto se esconde) — mezclar al azar haría que el modelo espíe el futuro, error clásico. Error medio 1,7%; diciembre real 2.353 vs pronóstico 2.382. Un pronóstico vale por la fecha en que llega (decide el stock de septiembre), y el 1,7% es bueno porque la serie era limpia.
- **Árbol de decisión en 4 preguntas**: ¿hay respuesta en el pasado? → supervisado (regresión si es número, clasificación si es etiqueta) / no supervisado (clustering, anomalías). ¿Hay calendario? → series de tiempo, nunca mezclar. ¿Es sugerir? → recomendación. Y la **pregunta cero**: ¿alguien hará algo distinto con la respuesta? — «la mayoría de los proyectos de ML fracasan porque nadie decidió qué hacer con el resultado».
- **Cuándo NO usar ML**: cuando un `if` lo resuelve (regla monto>1500 atrapó las 5 facturas raras con 0 falsas alarmas, aunque escrita sabiendo la respuesta), con ~40 filas (el modelo memoriza), o con texto libre (eso es un LLM, no uno de los seis).
- **Las 3 pruebas anti-mentira**: (1) ¿contra qué me comparo? — siempre existir una línea base tonta (el recomendador gana 82 vs 39 del top-3; series 1,7 vs 9,3 de repetir el mes anterior; pero el `if` le ganó al bosque 0 vs 6 falsas alarmas); (2) evaluar con datos que el modelo no vio; (3) ¿cuánto cuesta el error y en qué dirección? — se decide con quien vive el problema.

## Relacionado

- **Par con** la línea de ML/IA práctica de la wiki (pandas, scikit-learn, evaluación de modelos); su discurso crítico contra métricas sin línea base conecta con critica-tecnologica.
- Cruza con [[resumen-WL-1100-odoo-ia-claude-mcp]] en el uso empresarial de la IA: datos en tabla → los seis modelos; texto libre → LLM.
