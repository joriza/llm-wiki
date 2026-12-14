# WL-859 — Cómo transformar Excel en una App para tu móvil, sin código (AppSheet)
![Thumbnail](https://i.ytimg.com/vi/aPnABXEtOlY/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2021-03-05-como-transformar-excel-en-una-app-para-tu-movil-sin-codigo-appsheet.md`
- **Video**: https://www.youtube.com/watch?v=aPnABXEtOlY
- **Canal**: Excel y Finanzas (1.ª fuente del canal; microlección de 2021 — la más vieja del cache)
- **Publicado**: 2021-03-05 · **Duración**: 17:36 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí — «apps it/app sí»=AppSheet, «dawar/dato»=dashboard)
- **Dominio**: `informatica/`

## Qué trata

Tutorial no-code: convertir una hoja de Excel (Google Sheets/OneDrive) en una app móvil con **AppSheet** (Google) — introducir datos desde el teléfono y analizarlos en la hoja con tablas dinámicas, gráficos y segmentaciones. Caso: control de finanzas personales.

## Contenido

- **La hoja de origen**: estructura simple (fecha corta, concepto con lista de validación, desglose, importe en moneda, forma de pago tarjeta/banco/efectivo); formato de tabla y guardado en OneDrive.
- **AppSheet**: desde el navegador, «nueva app con tus propios datos» → origen OneDrive → detecta la tabla y los tipos de campo automáticamente en segundos; la clave única (row number automático) para permitir fechas repetidas; vista previa móvil en el navegador; app nativa de AppSheet (App Store) para entrar con la misma cuenta; sincronización: los datos del móvil llegan a la hoja (hay que cerrar el fichero para refrescar).
- **El dashboard**: tablas dinámicas por concepto y por forma de pago (gastos en negativo vs ingresos positivos — o todo en positivo con SUMAR.SI.CONJUNTO), formato condicional con barras de datos para desviaciones, gráficos de columnas y circular, **escala de tiempo** como segmentación conectada a ambas tablas para filtrar por meses.
- **El pitch honesto**: útil para cualquier negocio pequeño (peluquería, panadería) que necesite un TPV virtual o captura móvil de datos «al alcance de cualquiera a cero euros» — todo demostrado en la cuenta gratuita.

## Notas críticas

- Microlección correcta y completa para su nivel (básico declarado): flujo real de AppSheet que sigue siendo el estándar no-code de Google (hoja→app→dashboard). Dato de fecha: video de **2021** — la parte gratuita de AppSheet ha cambiado desde (AppSheet ya no es tan free; hoy exigiría verificación) — usar como documento histórico del flujo, no como guía vigente; señalado. ASR denso de garbiñeos («apps it», «armar»=AppSheet, «dawar»=dashboard). Sin patrocinios; CTA de comentarios.

## Cruces

- **Hilo Excel-ecosistema** +WL-859 (con WL-729 Excel-infraestructura-crítica, WL-793 Python+Excel, WL-799 funciones CUBO — eje ×5 ya robusto). Hilo **no-code/captura-móvil** ×1 (converge con WL-724 Garbini/Coolify — otro «app sin saber programar», aquí sin promesa de dinero). Previsto informatica/.
