# WL-889 — Todo lo que tenés que saber sobre el crackeo a RSA está en este video
![Thumbnail](https://i.ytimg.com/vi/Py19izduL9c/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-12-08-todo-lo-que-tenes-que-saber-sobre-el-crackeo-a-rsa-esta-en-este-video.md`
- **Video**: https://www.youtube.com/watch?v=Py19izduL9c
- **Canal**: Pelado Nerd (10.ª fuente — WL-343/624/747/750/751/849/866/873/885/889; la 4.ª del tramo 112-113 sobre IA-seguridad)
- **Publicado**: 2026-12-08 · **Duración**: ~20:30 · **Idioma**: es (ASR; garbiñeos señalados: «Laris Frontier»=Lattice Frontier? — nombre del grupo de criptógrafos sin confirmar; «Filippo»=criptógrafo citado)

## Qué trata

La reconstrucción más completa de la semana de pánico cripto desde el canal que mejor lo hace (el mismo de WL-849/866/873): línea de tiempo fechada, RSA/ECC explicados desde cero, el comunicado de la NSA en AWS re:Invent leído al detalle (PDF incluido), las 3 teorías de lo que pasó, y el consejo práctico. Es la tercera voz del trío cripto (WL-850/851) y la que más se acerca al lenguaje técnico.

## Contenido

- **La línea de tiempo**: el grupo de criptógrafos (calendar of events) — 25-nov Scott Aaronson («rumor sin verificar», «un tweet con nada más que el link del sitio»); la historia de lo que «supuestamente se rompió».
- **RSA/ECC desde cero**: cifrado simétrico vs asimétrico (la clave pública cifra, la privada descifra — «lo que pasa cada vez que abrís una web con HTTPS»); números primos; **GNFS** (General Number Field Sieve) para factorizar — «factorizar 91 le toma milisegundos, pero RSA 2048 usa...» (casi imposible hoy); **ECDHE** para intercambio de claves en HTTPS.
- **Shor 1994**: una computadora cuántica rompe RSA y curvas elípticas — «hoy no existe» la máquina que lo haga a escala.
- **El miedo IA**: nov 2025 — un matemático de Anthropic afirmó haber encontrado con Claude una prueba de la hipótesis de Riemann; el paper mismo llama a su algoritmo **«galáctico»** — «necesitaría muchos más átomos que los que existen en el universo observable» (coincide con WL-851/855 y corrige la lectura de WL-850: el avance es teórico, no práctico).
- **El comunicado de la NSA en AWS re:Invent (Las Vegas)**: «hay que hacer la transición» a postcuántico; **«no es una amenaza inmediata ni generalizada»** (Filippo lo lee así); «no estamos condenados, pero esto ya no es un simulacro»; el documento técnico (PDF tras el comunicado) pide pasar a **RSA 3072 o P384** — «no nombra RSA 2048 porque da miedo — no me estás nombrando RSA como algo roto, pero de facto te estás diciendo pasate».
- **Google**: deja de confiar en CAs con claves ECDSA P256 desde el 15 de marzo (2027); **modo híbrido** (curva clásica + postcuántico); **Cloudflare: 73 % del tráfico humano ya usa cifrado postcuántico** (coincide con WL-850/855: ~3/4, ~70 % — ahora la cifra exacta).
- **Las 3 teorías del canal**: (1) marketing («me parece difícil, pero es la que todo el mundo está diciendo»); (2) **mejora parcial — lo más probable para mí**: encontrar una forma de hacer el ataque mucho más eficiente (no romper RSA de cero); (3) el plazo 2030 «ya era la sugerencia desde 2016 — simplemente se adelantó para que la hicieras ahora».
- **El consejo práctico**: rotar claves, no quedarse en P256, migrar a postcuántico donde se pueda; «todo esto es [peligro] técnicamente viable, como salir caminando y que te atropelle un bondi — viable, pero no recomendable perder el tiempo en el miedo».

## Notas críticas

- La fuente que más se acerca al lenguaje técnico del trío cripto: lee el **PDF técnico de la NSA** al detalle (RSA 3072/P384 como requisito concreto), distingue amenaza teórica de inmediata, y las 3 teorías con la 2 (mejora parcial) como la más probable. **NOTA T68: las cifras «896 bits» (WL-850) y «862 bits» (WL-855) son garbiñeos del ASR — el récord real es RSA-260 ≈ 864 bits** (verificación del orquestador); este video no repite la cifra (dice solo «número de 896 bits» no — mejor, no la repite). El «galáctico» coincide con WL-851/855 (el algoritmo cuántico para retículos con estructura). Par directo con [[ia-seguridad]]. ASR con garbiñeos menores en nombres propios.

## Cruces

- **Par directo con [[ia-seguridad]]** (×4 con WL-849/850/851/889 — el cuádruple más completo del corpus: escudo-arma-criptoanálisis-teoría) y con WL-850/851/855 (mismo rumor, 4.ª voz — la que lee el documento técnico). El «galáctico» y «necesitaría más átomos que el universo» coinciden con WL-851/855. La cifra Cloudflare 73 % cierra la cadena de varianza (~70 %/~3-4/~73 % → 73 % exacto). Backlink a [[ia-seguridad]] añadido. Previsto informatica/ (ia-seguridad).

## Cableado

Par directo con [[ia-seguridad]] (×4 con WL-849/850/851 — la 4.ª voz y la que lee el PDF técnico de la NSA); **NOTA T68 resuelta**: las cifras 896/862 bits de WL-850/855 son garbiñeos del ASR — el récord real es **RSA-260 ≈ 864 bits** (verificación del orquestador).
