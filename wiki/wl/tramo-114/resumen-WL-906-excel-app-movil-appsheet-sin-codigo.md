# WL-906 — Cómo transformar Excel en una App para tu móvil sin código (Excel y Finanzas)
![Thumbnail](https://i.ytimg.com/vi/aPnABXEtOlY/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2021-03-05-como-transformar-excel-en-una-app-para-tu-movil-sin-codigo-appsheet.md (YouTube aPnABXEtOlY, canal Excel y Finanzas, 2021-03-05, ES con subs automáticos, 17:36).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — no-code y bases de datos personales.

## Qué es

Tutorial práctico de **AppSheet** (plataforma no-code de Google) para convertir una hoja de cálculo de Excel/OneDrive en una **aplicación móvil sin escribir código**: captura de datos desde el móvil/tablet, sincronización bidireccional con la hoja y visualización analítica (tablas dinámicas, gráficos, segmentaciones) alimentada por lo capturado en la app.

## Conceptos clave

- **Hoja de cálculo como base de datos**: el flujo completo gira en torno a una tabla Excel bien estructurada (fecha, concepto con lista de validación, desglose, importe en moneda, forma de pago) que AppSheet detecta e infiere automáticamente tipos por columna.
- **Configuración mínima en AppSheet**: nueva app desde «nuestros propios datos», conexión a OneDrive, y un único ajuste crítico: designar una **columna llave** única (aquí `RowNumber`, generada automáticamente, transparente para el usuario) para permitir registros repetidos como la misma fecha con varios gastos.
- **Aplicación web y móvil**: AppSheet ofrece vista previa web, pero el uso real pasa por instalar la app móvil e iniciar sesión con la misma cuenta; los datos se sincronizan con la hoja (hay que cerrar el fichero abierto y refrescar para ver los cambios en Excel).
- **Caso de uso**: control de finanzas personales, pero extensible a cualquier negocio pequeño (TPV virtual para peluquería, panadería…) que necesite introducir datos en campo «al alcance de cualquiera a cero euros».
- **Capa de análisis**: tablas dinámicas (gasto por concepto, importe por forma de pago), formato condicional con barras de datos, gráfico de columnas y circular, y **escala de tiempo** como segmentación conectada a otra tabla dinámica para filtrar por mes.

## Relacionado

- Triada clásica de automatización personal: hoja de cálculo → base de datos → app. Conecta con la línea no-code/low-code de la wiki.
- Cruza con contenido de productividad y con plataformas de captura de datos móviles; tema habitual de canales de Excel (aquí, Excel y Finanzas).
