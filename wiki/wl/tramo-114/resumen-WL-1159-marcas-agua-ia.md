# WL-1159 — Así pueden saber que usaste IA: marcas de agua invisibles (Marta Arroyo)

![Thumbnail](https://i.ytimg.com/vi/ZFzkZnJbxGI/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-02-asi-pueden-saber-que-usaste-ia.md (YouTube ZFzkZnJbxGI, canal Marta Arroyo 🥷, 2026-12-02, es con subs automáticos, 13:59).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-media-generativa/** — marcas de agua y trazabilidad de contenido generado por IA (texto, imagen, audio, vídeo).

## Qué es

Explicación técnica de **cómo marcan su contenido los modelos de IA generativa** (ChatGPT, Claude, Gemini): metadatos C2PA, marcas perceptualmente invisibles en píxeles/espectrogramas (SynthID) y **marcas de agua estadísticas en la elección de tokens** del texto, más los métodos para debilitar la señal.

## Conceptos clave

- **Marcado de archivos**: estándar **C2PA** — una ficha en los metadatos (MP4, JPEG) que dice qué modelo generó el contenido. Débil: una captura de pantalla produce un archivo nuevo sin la ficha. Por eso Google DeepMind creó **SynthID** (también usado por OpenAI en imágenes): modifica sutilmente el color de muchos píxeles para formar una firma que sobrevive a compresión, recorte y capturas; se entrenan **dos redes a la vez** (una mete la señal, otra la detecta). En audio, la marca se incrusta en el espectrograma; los vídeos van doblemente marcados (imagen + audio, más metadatos).
- **Marcas de agua en texto**: no hay caracteres invisibles — la marca está en **qué palabras se eligen**. El LLM genera token a token eligiendo entre candidatas probables; en ese punto el modelo impone una **clave secreta** que sesga la elección (eliminatorias entre candidatos, como en el paper de Google: «mi fruta tropical favorita es…» con mango/lichi/papaya/durian). El significado no cambia porque solo se elige entre palabras que el modelo ya preseleccionó. Sinónimo didáctico: el «código secreto de palabras» entre dos amigos.
- **Métodos por empresa**: Google usa **SynthID Text** (paper 2024; validado con ~20 M de respuestas de Gemini sin diferencia perceptible); Anthropic una versión propia del mismo enfoque; OpenAI usa **Text Grain** (varias versiones de la distribución de probabilidades inclinadas según una clave secreta, tipo «calendario azul/rojo»). La detección exige poseer la clave: texto humano ≈ moneda justa (media ~0,5), texto marcado ≈ moneda trucada.
- **Tamaño del texto importa**: detección ~22% con 50 tokens, ~50% con 100 y ~87% con 400 (paper de Google).
- **Cómo debilitar la señal**: textos cortos; contenido determinista (matemáticas, código, donde el siguiente token es fijo); **editar** el texto (cambiar 10% de palabras por sinónimos baja la detección de ~92% a 66%; 25% la deja en 17%); o pasar el texto por **otro modelo** (reescribir/traducir borra la marca original).
- **Advertencias**: la marca prueba que *un modelo eligió las palabras*, no quién tuvo la idea (traducir tu propio texto con Claude genera texto marcado); la ausencia de marca no prueba autoría humana. Los detectores no son públicos (OpenAI: investigadores aprobados; Anthropic: reguladores, medios, investigadores, educación). El marcado responde a la **Ley Europea de IA**: Google marca desde 2024; Anthropic desde Opus 4.7 (agosto 2026, global); OpenAI marca texto de ChatGPT/Codex **solo en la UE** (API opcional).

## Relacionado

- Cruza con [[resumen-WL-1157-haiku-os]] (política de Haiku contra código generado con LLM por procedencia legal).
- Eje de trazabilidad/procedencia de contenido IA — dominio ia-media-generativa relacionado.
