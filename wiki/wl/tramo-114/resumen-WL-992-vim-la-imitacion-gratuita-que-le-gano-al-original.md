# WL-992 — Vim: la imitación gratuita que le ganó al original (ARCHIVO DEL FUTURO)
![Thumbnail](https://i.ytimg.com/vi/kMn9gZFeuS0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-21-vim-la-imitacion-gratuita-que-le-gano-al-original.md (YouTube kMn9gZFeuS0, canal ARCHIVO DEL FUTURO, 2026-09-21, es con subs automáticos es, 25:22).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — historia del editor vi/Vim desde Ed (1969) hasta la muerte de Bram Moolenaar (2023).

## Qué es

Historia documental del editor **vi/Vim**: cómo una herramienta nacida de limitaciones físicas de 1977 (teletipos, modems de 300 baudios, teclado ADM-3A sin flechas) llegó a estar instalada en la mayoría de los servidores de internet, y cómo una **imitación legal** terminó reemplazando al original. El relato va de Ken Thompson (Ed, 1969) → George Coulouris (em, "editor para mortales") → Bill Joy (ex/vi, Berkeley, 1977) → Bram Moolenaar (Vim, 1991).

## Conceptos clave

- **Diseño como cicatriz de limitaciones**: el modo de dos órdenes (texto vs. comandos), las teclas `hjkl` (etiquetas del ADM-3A), Escape a la izquierda del meñique, y los comandos de una sola letra responden al modem de 300 baudios (~30 caracteres/segundo): cada carácter costaba tiempo de línea telefónica. Joy: «vi fue escrito para un mundo que ya no existe».
- **Por qué nadie sabe salir**: el editor arranca en modo órdenes, sin menús ni ratón; salir exige `Esc` + `:q`. La «pregunta más abierta por hora» en Stack Overflow (~80/hora en horas pico).
- **Guerra vi vs. Emacs desmitificada**: no fue religión sino **dos facturas distintas** — Emacs nació en el MIT con enlaces rápidos a la computadora central; vi, en la casa de Joy sobre un modem. Las bromas (San Ignucius de Stallman, «editor de la bestia» 666) taparon esa explicación económica.
- **El candado legal y las reescrituras**: vi derivaba de código de AT&T; durante ~20 años mejorarla exigía licencia de Unix. Resultado: reescrituras desde cero en paralelo (Elvis 1990, nvi — irónicamente encargado por la propia Berkeley —, Vim). Lección: **tener el derecho no sirve si llegas tarde**; la licencia se liberó en 2002, cuando la copia ya había ganado.
- **Vim**: Moolenaar, ingeniero de una fábrica de fotocopiadoras en Países Bajos, completó sobre Stevie (reescritura libre) para su Amiga; «Vi IMitation» pasó a «Vi IMproved». Licencia **charityware** desde 1995: gratis, sugiere donar al centro de niños de Kibale (Uganda), donde fue voluntario un año; ~90.000 €/año en donaciones al año de su muerte. Google le pagó por mantener Vim (2006–2021) con ~16.500 contribuciones (cargaba parches ajenos bajo su nombre).
- **Punto único de rotura**: al morir Moolenaar (3 ago 2023, 62 años), el proyecto quedó literalmente cerrado — dominios, correos oficiales y propiedad de la organización dependían de su persona. Christian Brabant asumió y se armó un equipo de 7–8 mantenedores, rechazando el modelo de «dictador benevolente».
- **Vigencia**: ~24% de uso entre programadores (encuesta 2025, 49.000+ respuestas) más 14% de Neovim (fork de 2014 tras el rechazo de un parche profundo). Su longevidad se explica porque pasado el umbral deja de ser editor y se vuelve un **idioma** (verbos + complementos combinables); sobrevive por estar ya instalado en los servidores, no por imposición del estándar POSIX (donde es condicional/opcional).

## Relacionado

- Complementa el eje historia-informatica del canal ARCHIVO DEL FUTURO (Clipper, dBase, Access mencionados como saga previa).
- Toca conceptos de software libre (Stallman, licencias, reescrituras limarias) — candidato a cruzar con páginas de concepto sobre licencias durante la consolidación.
