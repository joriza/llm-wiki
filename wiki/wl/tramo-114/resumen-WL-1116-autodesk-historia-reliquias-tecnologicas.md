# WL-1116 — La Historia de Autodesk — La Empresa Que Llevó el Diseño de Ingeniería al PC (Reliquias Tecnológicas)
![Thumbnail](https://i.ytimg.com/vi/bTCw5Dd6UMU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-16-la-historia-de-autodesk-la-empresa-que-llevo-el-dieno-de-ingenieria-al-pc.md (YouTube bTCw5Dd6UMU, canal Reliquias Tecnológicas, 2026-10-16, ES con subs automáticos, 42:54).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — historia de AutoCAD, Autodesk y el CAD en el PC.

## Qué es

Documental histórico sobre **AutoCAD y Autodesk**, construido a partir de fuentes primarias (las cartas de John Walker a sus socios reunidas en su libro gratuito, actas, diario de desarrollo, estados contables). Une tres hilos: cómo se metió el trabajo de una sala de delineantes en un PC de 128 KB, quién escribió de verdad el programa (y quién quedó fuera de la foto), y cómo la apertura formativa y el DWG se volvieron estándar de facto.

## Conceptos clave

- **El mundo previo**: el delineante dibujaba de pie sobre mesa inclinada con tinta, plantillas y brazo mecánico; cada hoja era un dibujo suelto y un cambio en una medida podía viajara a la obra convertido en hormigón. El CAD previo (Sketchpad de Ivan Sutherland, MIT 1963; Hanratty y Pronto 1957; sistemas llave en mano de Computer Vision/Intergraph) costaba ~US$250.000 por puesto (>US$800.000 de hoy).
- **La idea disruptiva de 1982**: dejar de vender la máquina de un cuarto de millón con el programa dentro y vender **solo el programa** (US$1.000) para el PC que la gente ya tenía. Marin Chip Systems (Walker y Drake) tenía cinco proyectos simultáneos; sobrevivió el que nadie había elegido como favorito: adaptar **Interact** de Mike Riddle al IBM PC. «Dirección por falta de alternativas», en palabras de Walker. De 13 a 17 fundadores según qué documento se lea.
- **Cómo cabía en 128 KB**: AutoCAD guardaba cada línea como **números en medidas reales** (punto inicial y final; círculo = centro + radio), no como tinta. Se dibujaba a escala 1:1 y la escala se elegía al imprimir en el trazador; mover una ventana era cambiar dos números. El zócalo vacío del IBM PC para el coprocesador **Intel 8087** (detectado por Greg Lutz, primer empleado asalariado) hacía «volar» el programa; desde la versión 9 (1987) era requisito.
- **La disputa fundacional**: Walker: de ~12.000 líneas de la 1.0, Riddle escribió menos de 1.200 (<10%). Riddle: Interact fue «la base de la arquitectura» de las primeras versiones. Ambas frases pueden ser ciertas (líneas vs. estructura de datos). Riddle cobró 10% de facturación (millones al año a fines de los 80), compitió con EasyCAD/FastCAD, y en 1992 aceptó **US$11,875M** para retirar su demanda y renunciar al porcentaje.
- **Las decisiones que lo cambiaron todo**: DXF (1983, formato de texto legible), menús programables y **AutoLISP** (v2.1, mediados de los 80) — «la decisión estratégica más importante del producto» (David Kalish); 400+ aplicaciones de terceros en 2 años. AutoCAD en 31 modelos de PC (1985), ~150.000 copias a 1987, >US$100M facturados en FY1989, ~80% de cuota a 1992. Contrapesos: la llave física de la v2.5 (1986, retirada por la polémica), la carta de 44 páginas de Walker a la empresa (1991) y la llegada de Carol Bartz (1992), que empujó el salto a Windows y creó AutoCAD LT.
- **El epílogo económico**: de perder US$9.465 el primer año a **US$7.200M+ anuales**; en enero de 2016 desapareció la licencia perpetua — hoy AutoCAD se alquila (FY2026: 9 de cada 10 dólares son suscripciones). El formato **DWG** es estándar de hecho sin decreto alguno. Walker murió en 2024; Sutherland recibió el premio Turing (1988).

## Relacionado

- Dominio historia-informatica: nace junto a las historias de software de los 80 de la wiki (era Comdex/Lotus 1-2-3).
- Cruza con frontera-industria-ia en el patrón repetido: plataforma abierta + ecosistema de terceros como estrategia de dominio, y el modelo suscripción vs. licencia perpetua.
- Tema para consolidación: página de concepto «historia del CAD» o entidad Autodesk si aparecen más fuentes.
