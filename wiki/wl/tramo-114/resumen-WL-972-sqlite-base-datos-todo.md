# WL-972 — La Base de Datos que Está Dentro de Casi Todo: SQLite (ARCHIVO DEL FUTURO)
![Thumbnail](https://i.ytimg.com/vi/oUPpYo0thFg/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-11-la-base-de-datos-que-esta-dentro-de-casi-todo-sqlite.md (YouTube oUPpYo0thFg, canal ARCHIVO DEL FUTURO, 2026-09-11, ES con subs automáticos, 25:50).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** — historia y arquitectura de SQLite, el motor relacional embebido más desplegado del mundo.

## Qué es

Documental narrativo sobre **SQLite**: la biblioteca de base de datos relacional embebida que vive dentro de teléfonos, navegadores y aplicaciones sin que el usuario lo sepa. Recorre su origen (2000), su arquitectura sin servidor, su modelo legal (dominio público) y las razones técnicas y de negocio de su adopción masiva.

## Conceptos clave

- **Base embebida ≠ base cliente-servidor**: SQLite no es un proceso servidor esperando conexiones; la aplicación incorpora la biblioteca, que lee y escribe directamente **un único archivo** en disco. La comparación honesta no es con Oracle/PostgreSQL sino con «abrir un archivo».
- **Origen**: ~2000, Richard Hipp trabajando para un buque de la Marina de EE. UU. con Informix; el servidor era un punto de fallo constante durante el desarrollo. Un colega le respondió «entonces escríbela». Proyecto iniciado el 9 de mayo de 2000.
- **Transacciones y durabilidad**: si un programa actualiza tres partes y se corta la energía en la segunda, el resultado no puede quedar a medias — la versión anterior o la nueva completa, nunca un estado intermedio. El modo WAL (registro de escritura anticipada) usa archivos auxiliares temporales para proteger la base principal.
- **SQLite 3 (junio 2004)**: formato estable con promesa de compatibilidad hacia atrás — una versión actual puede leer archivos creados en 2004. La Biblioteca del Congreso de EE. UU. lo recomienda como formato de archivo para datasets y el proyecto se compromete a mantenerlo hasta al menos 2050.
- **Pruebas desproporcionadas**: para una versión documentada del núcleo, el código y scripts de prueba sumaban ~590× más líneas que el propio motor. Cuatro infraestructuras de prueba independientes (batería histórica, TH3 para embebidos — propietaria y financiadora del proyecto, SQL Logic Test con millones de consultas comparativas, y fuzzing).
- **Dominio público, no licencia**: el código es de dominio público (con declaraciones firmadas archivadas incluso en caja resistente al fuego). No acepta parches de cualquiera — evitar contaminación de derechos — y la empresa Hwaci emplea al equipo, vende soporte, extensiones y garantías jurídicas. Desde 2007 un consorcio financia el mantenimiento sin comprar el control.
- **Modelo de negocio invertido**: las bases comerciales cobraban por servidor/usuario; SQLite regaló el componente y cobra por soporte y garantías. La ausencia de regalías facilitó su entrada en productos comerciales, y esa difusión creó demanda permanente de mantenimiento.
- **Despliegue masivo pero invisible**: Android (con Room por debajo), Firefox (Places guarda historial y marcadores en places.sqlite), iPhone, Chrome, Safari, Windows, Mac. La cifra de «más de un billón de bases en uso» (y ~4.000 millones de teléfonos) es una **extrapolación razonada, no un censo** — sin registro, nadie puede medirlo con exactitud.
- **Límite real**: un solo escritor a la vez por archivo. Ideal para el teléfono donde la única que escribe es la propia app; una pared para servicios con cientos de escritores concurrentes. Y colocar la base en una carpeta sincronizada en nube rompe las garantías de bloqueo del sistema de archivos.

## Relacionado

- Cruza con historia-informatica (génesis de infraestructura invisible desde un caso práctico de la Marina).
- Concepto transversal candidato: «bases de datos embebidas vs. cliente-servidor» junto a futuras fuentes de self-hosting.
