# WL-1183 — Google Sheets como base de datos: el momento exacto en que revienta (Código Espinoza)
![Thumbnail](https://i.ytimg.com/vi/QKq3pffWbVA/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-19-google-sheets-como-base-de-datos-el-momento-exacto-en-que-revienta.md (YouTube QKq3pffWbVA, canal Código Espinoza - Automatiza tu Vida, 2026-09-19, ES con subs automáticos, 05:33).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — límites prácticos de usar una hoja de cálculo como base de datos en automatizaciones con Python.

## Qué es

Video corto y muy concreto sobre cuándo una **hoja de Google como base de datos** deja de funcionar, con los límites reales de Google en 2026 y código Python (`gspread` + cuenta de servicio). Tesis central: no revienta por tamaño, sino por **concurrencia y consistencia** — cosas que una hoja de cálculo, por diseño, no puede dar.

## Conceptos clave

- **Por qué se usa igual**: es gratis, está en el celular, la contadora ya sabe usarla, se comparte con un clic y guarda historial; desde Python se lee en cuatro líneas. La mayoría de los bots y automatizaciones que se venden en Latam empiezan así. La pregunta correcta no es «¿está mal?», sino «¿hasta cuándo?».
- **Límites reales (2026)**: 20 millones de celdas por archivo (antes 10M) — pero con 20 columnas y fórmulas/formatos ya se arrastra desde ~100.000 filas; 18.272 columnas; 100 editores simultáneos. El límite que «sí te pega»: **300 lecturas y 300 escrituras por minuto por proyecto, 60 por minuto por usuario** — un script que escribe venta por venta, con ~70 ventas en un minuto, recibe **error 429** y deja de guardar.
- **Lo que la hoja no tiene**: tipos de datos por columna (una celda puede ser número, luego texto, luego fecha), **transacciones** (no existe todo-o-nada), llaves (dos productos pueden tener el mismo código), permisos por fila, ni bloqueo — dos procesos pueden escribir la misma celda a la vez.
- **Ejemplo de la carrera (race condition)**: stock de 10 unidades; la cajera vende 3 (lee 10, escribe 7) y en el mismo segundo el script vende 4 (lee 10, escribe 6). Deberían quedar 3; quedan 6 o 7 según quién escribió último. Una base de datos lo resuelve con transacciones; la hoja no, «no es un bug de Google: estás usando una hoja de cálculo como si fuera un banco».
- **Dos reventones más**: alguien **inserta una columna** y el script/fórmulas quedan apuntando a la columna equivocada; alguien **ordena la hoja** y el script sigue escribiendo en la fila 40 lo que ahora es otra fila.
- **Mitigación básica**: `append_row` → **`append_rows`**: acumular las ventas del minuto y mandarlas en una sola llamada batch (100 filas, 1 request, 0 errores). Regla número uno si se usa Sheets como base.
- **Cuándo migrar — 4 preguntas**: (1) ¿escribe más de una persona o proceso a la vez?, (2) ¿hay dinero o stock que debe cuadrar al peso?, (3) ¿más de 50.000 filas o 70 escrituras/minuto?, (4) ¿alguien puede ordenar/insertar/borrar columnas sin avisar? Cualquier «sí» = cruzaste la línea.
- **Migración indolora**: SQLite (transcrito «kulite») ya viene con Python; importar la hoja en ~10 líneas y **dejar la hoja como vista de solo lectura** para el dueño, actualizada por el script — la base guarda, la hoja muestra.

## Relacionado

- Dominio informatica (bases de datos, automatización con Python); útil como contraste con fuentes de self-hosting para el caso de negocios pequeños en Latam.
