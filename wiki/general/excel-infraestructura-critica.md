# Excel como infraestructura crítica

- **Tipo**: página de concepto (hilo transversal, umbral ×3 — WL-729/793/799; cerrado en relevo 3 del tramo 111).
- **Dominio sede**: `general/` (fuentes residentes en historia-informatica/, futuro-programacion/ y general/).
- **Creada**: 2026-11-29 (consolidación T50 relevo 3 — micro-hilo registrado desde WL-729/793 y cerrado con WL-799).
- **Fuentes que la tratan**: [[resumen-WL729-excel-habilidad-blanda-platzi]] (Excel como infraestructura crítica oculta: NHS ~16.000 casos COVID perdidos por límite de filas, Williams F1 con 20.000 repuestos, VisiCalc→Lotus→Excel→Sheets) · [[resumen-WL793-python-excel-consultoria-codigo-espinoza]] (los desastres reales como nicho de consultoría: London Whale, NHS, Reinhart-Rogoff; kit pandas/openpyxl) · [[resumen-WL799-funciones-cubo-excel-influexcel]] (la versión «modelo de datos interno»: funciones CUBO sobre Power Pivot + MDX).

## El concepto

**Excel sostiene infraestructura crítica real — y eso es a la vez su valor y su riesgo**: no es una planilla doméstica sino el sistema de registro de hospitales, equipos de carrera y finanzas.

- **La tesis** (WL-729): lo crítico es aburrido y está hecho con la herramienta que había a mano; la historia del software muestra cómo Excel ganó por integración, y su límite estructural (filas/estado sin transacciones) es invisible hasta que falla.
- **El riesgo monetizado** (WL-793): los desastres documentados (NHS, London Whale, Reinhart-Rogoff — el error de Excel en la tabla de deuda pública) no matan la herramienta: crean un nicho de consultoría que la rodea con Python (pandas/openpyxl) en vez de reemplazarla.
- **La extensión** (WL-799): el propio Excel absorbe la crítica — Power Pivot + funciones CUBO (MDX) lo convierten en front-end de un modelo de datos real, con TOPCOUNT y segmentadores como consultas.

## Criterio compartido

Las tres fuentes desmienten la lectura «Excel = juguete»: la competencia no es Excel-vs-Python sino planilla-sin-modelo vs planilla-con-modelo — Python entra alrededor de Excel (importar, limpiar, auditar) y el propio Excel incorpora el modelo (CUBO/Power Pivot). Coincide con [[platzi]] (WL-729, «habilidad blanda» por definición de Singapur) y con la nota transversal de WL-729: la divulgación de WL-799/793 también vive del ecosistema Excel.

**Ver también**: [[historia-de-la-tecnologia]] · [[codigo-espinoza]] (WL-793) · [[platzi]] (WL-729).

## WL-859 (tramo 112, 2026-12-05): la cuarta voz — Excel como origen de la app

WL-859 ([[resumen-WL859-excel-a-app-appsheet-excel-y-finanzas]], informatica/ — Excel y Finanzas ×1, de 2021, documento histórico del flujo): AppSheet (Google) convierte la hoja con validación de datos en una app móvil en segundos (clave única para fechas repetidas), con sincronización de vuelta a la planilla y dashboard de tablas dinámicas + escala de tiempo — «TPV virtual a cero euros para negocios pequeños». No rompe el criterio compartido (la hoja sigue siendo el modelo: la app es solo la capa de captura), pero extiende la tesis al extremo móvil: Excel como infraestructura crítica también en el bolsillo. Nota: el flujo gratuito de AppSheet cambió desde 2021 — documento histórico, no guía vigente.
