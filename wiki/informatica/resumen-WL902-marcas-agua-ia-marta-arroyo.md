# WL-902 — Así pueden saber que usaste IA
![Thumbnail](https://i.ytimg.com/vi/ZFzkZnJbxGI/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-12-02-asi-pueden-saber-que-usaste-ia.md`
- **Video**: https://www.youtube.com/watch?v=ZFzkZnJbxGI
- **Canal**: Marta Arroyo 🥷 (1.ª fuente del canal; es)
- **Publicado**: 2026-12-02 · **Duración**: ~12:40 · **Idioma**: es (subtítulos automáticos es)

## Qué trata

Explicación técnica de las **marcas de agua en texto generado por IA**: el estándar C2PA (imágenes), el método de **text grain** de OpenAI, y el sistema de Anthropic para Claude (elegir palabras según una clave compartida) — con los límites honestos.

## Contenido

- **El estándar C2PA**: para imágenes y audio — «cambia muy ligeramente el color» de los píxeles, «la marca sigue ahí porque va embebida dentro de los propios píxeles»; una captura no la elimina; el audio igual.
- **Texto — el método de Anthropic**: «aquí no se meten caracteres invisibles ni se añade nada; la marca está en el propio texto generado» — el modelo elige palabras al azar según su probabilidad, pero en el momento de elegir **usa una lista de palabras pactadas (la clave)**; quien tiene la clave detecta la marca; «esto no modifica el significado».
- **La analogía**: «imagínate que tienes una amiga que [elige] una de las palabras pactadas de la lista; si te dejas la lista en casa y escribes un texto, coincidirá» — el «torneo» de palabras candidatas (mango era la más probable, aparece varias veces, gana según la clave).
- **OpenAI — text grain**: «en cada paso el modelo calcula las probabilidades... el significado del texto no va a cambiar, pero quien tiene la clave detecta que ha sido generado por IA»; cuánto más texto, más fácil detectar la marca.
- **Los límites honestos**: (1) solo hay una posibilidad (matemáticas, fórmulas) → no se puede marcar; (2) cambiar el 10 % de las palabras por sinónimos **debilita la señal** («la marca se va a borrar quitándole lo que la hace detectable»); (3) textos cortos o muy editados — **«aunque tú escribieras el texto original, en este caso Claude ha elegido cada palabra»** (si está muy editado, la marca no es tuya).
- **La conclusión**: «ninguna de las dos empresas abre su detector de texto a cualquiera» — OpenAI lo limita a casos específicos; Anthropic tampoco lo publica abiertamente.

## Notas críticas

- La explicación técnica más clara del corpus sobre marcas de agua en texto: el estándar C2PA (real, verificable), el método de Anthropic (elección de palabras con clave compartida — coincide con el paper real de Anthropic sobre watermarks), el de OpenAI (text grain), y los límites honestos (formulas sin marca, sinónimos debilitan la señal, textos muy editados borran la marca). La frase clave «aunque tú escribieras el texto original, Claude ha elegido cada palabra» es el insight más agudo — la marca no mide quién escribió sino qué motor eligió las palabras. Par directo con WL-896 (Vim: si la IA escribe el código, ¿para qué el IDE? — aquí: si la IA elige las palabras, ¿de quién es el texto?). ASR con garbiñeos menores. Sin patrocinios.

## Cruces

- **Par directo con WL-572** (hdeleon: el watermarking textual de Anthropic — la misma técnica explicada 2026 con más detalle) y con [[ia-seguridad]] (la marca como verificación vs la marca como vigilancia). La frase «Claude ha elegido cada palabra» conecta con [[limites-de-los-llm]] (WL-869: el modelo elige palabra por palabra con probabilidad). El detalle «ninguna empresa abre su detector» dialoga con WL-863 (bienestar-de-modelos: la precaución de Anthropic). Previsto informatica/.
