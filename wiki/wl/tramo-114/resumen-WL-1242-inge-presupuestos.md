# WL-1242 — Adiós a las licencias caras: herramienta Open Source para ingenieros (Manuel Cabrera Caballero)
![Thumbnail](https://i.ytimg.com/vi/rZZJTF9IRjA/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-23-adios-a-las-licencias-caras-herramienta-open-source-para-ingenieros.md (YouTube rZZJTF9IRjA, canal Manuel Cabrera Caballero, 2026-09-23, es/subs automáticos es, 23:32).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto construccion-y-vivienda/** — software libre para presupuestos de obra (análisis de costos unitarios, metrados, expediente técnico), temática construcción.

## Qué es

Revisión a fondo de **Inge Presupuestos**, software libre multiplataforma y offline para elaborar **presupuestos de obra** de principio a fin: análisis de costos unitarios, insumos, metrados, especificaciones, memoria descriptiva, resumen ejecutivo y plantillas reutilizables, sin saltar entre programas. Es del ingeniero peruano Marco (también autor de Ingetrazo), y compite con las privativas del sector **S10, Delfin y Power Cost**, con compatibilidad declarada con esos formatos.

## Conceptos clave

- **Estado del proyecto**: versión 3.0.14 (16 de septiembre de 2026). Disponible para **Windows** (instalador y Microsoft Store) y **GNU/Linux** (AppImage, Flatpak); macOS pendiente — el autor quiere probarlo antes de publicarlo y no tiene equipo Apple. Código público en GitHub; bugs y sugerencias se canalizan por *issues*, y el proyecto se sostiene con donaciones (Yape, PayPal, LibrePay).
- **IA integrada opcional**: tejida en el flujo (sugerencia de estructura de partidas) pero no obligatoria; compatible con Anthropic, OpenAI, Gemini, Groq, OpenRouter y **Ollama** para modelos locales con la propia API key. La key se muestra enmascarada al configurar (útil en público). El demostrador conecta vía OpenRouter (457 modelos, 24 gratuitos en su cuenta) y usa la plantilla local "vivienda unifamiliar", que importa **53 partidas** de golpe.
- **Interfaz y flujo**: pantalla de inicio con proyectos de ejemplo y filtros por portafolio temático (educación, salud, saneamiento…) y estado (en elaboración, en revisión, aprobado, en ejecución); vistas mosaico/lista con colores por total, partida y fecha. Creación de proyecto con datos de empresa (nombre, RUC, logo), país, moneda y jornada (8 h).
- **Detalles prácticos**: **backups automáticos** al iniciar (diarios), al cerrar y manuales, con ruta configurable; carpeta de exportación para reportes en **PDF, Excel y Word**; asistente "Tucia" (pingüino con consejos IA); escalas de interfaz para monitores 4K; español e inglés; multiusuario; feedback directo al autor desde la app.
- **El enfoque del revisor**: no instala nada a ciegas — gestiona la AppImage con AppImage Manager/Gear Lever (formato portable centralizado ante cambios de distro), recorre configuración completa antes de crear un presupuesto real y remite a los issues de GitHub como vía cortés de contribuir, valorando tener alternativas que compitan con las licencias caras del rubro.

## Relacionado

- Par temático con Ingetrazo (mismo autor, reseñado antes por el mismo canal).
- Cruza con las fuentes de software libre/self-hosting de la wiki (OpenProject mencionado en el raw como alternativa similar del mismo canal).
- Consolidación aplazada: entidad Inge Presupuestos / Marco (desarrollador peruano), concepto "alternativas open source a software de ingeniería privativo".
