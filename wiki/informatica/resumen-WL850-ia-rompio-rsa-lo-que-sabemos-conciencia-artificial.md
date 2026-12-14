# WL-850 — ¿La IA rompió RSA? Lo que sabemos y lo que no
![Thumbnail](https://i.ytimg.com/vi/7q5Q2SVGZs0/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-11-30-la-ia-rompio-rsa-lo-que-sabemos-y-lo-que-no.md`
- **Video**: https://www.youtube.com/watch?v=7q5Q2SVGZs0
- **Canal**: Conciencia Artificial (1.ª fuente del canal; divulgación IA «con datos, sin miedo y sin humo»)
- **Publicado**: 2026-11-29 · **Duración**: 12:16 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio**: `informatica/`

## Qué trata

Fact-checking de la ola «la IA rompió RSA» (nov 2026): separa rumor de dato con cronología fechada, explica RSA y P≠NP con analogías (licuado, rompecabezas, fábrica de candados), y cierra con la agilidad criptográfica como lección práctica para programadores.

## Contenido

- **Cronología del rumor**: lun 23-nov — Anthropic publica prueba matemática de Claude de VP-vs-VNP (abierta desde 1979), OpenAI horas después; mié 25 — Scott Aaronson en su blog: «los laboratorios tienen guardadas una o más bombas en criptografía» (la mitad que se citó menos: no sabía qué eran, no quería esparcir rumores); jue 27 — Aaronson ordena: avance teórico en criptoanálisis «sin peligro inminente»; dom 29 — la página del CIRC (21 criptógrafos independientes) compartida sin contexto se lee como confesión. «Teléfono descompuesto» → «la IA rompió RSA».
- **El candado explicado**: RSA = factorizar (el licuado: multiplicar es fácil, separar es lentísimo; primos de producto de 617 cifras); «RSA es una apuesta: 50 años sin atajo encontrado, nadie demostró que no exista».
- **P vs NP y por qué la prueba no rompe nada**: lo demostrado es «el hermano menor» (mundo solo-suma-y-multiplica, VP vs VNP); además va en dirección contraria — demuestra que un atajo NO existe. Y aunque P≠NP: no garantiza que factorizar sea de los difíciles, y basta un solo caso fácil («fábrica con 9 candados de cartón y uno de acero»). **Impagliazzo 1995, los cinco mundos**: algorítmica / heurística / Pessiland / Minicrypt / Cryptomania — demostrar P≠NP solo tacha la primera; «nadie demostró en cuál vivimos».
- **Rumor vs dato**: rumor «factorizan 2048 bits» — dato: sin artículo/código; el récord público es **RSA-260 (260 dígitos ≈ 864 bits; sep 2026, Cognition/Devin, GNFS clásico en GPU, ~$400k — verificación T67: la cifra «896 bits» del video es incorrecta)** y 864→2048 «no crece en línea recta, se dispara». Rumor «vaciar Bitcoin» — dato: Bitcoin usa curvas elípticas, ni RSA ni pruebas de ruptura.
- **Lo que sí sabemos (4 incógnitas)**: qué guardan los laboratorios; si las pruebas se sostienen (verificadas por programa, sin revisión humana completa — Anthropic lo avisa); hasta dónde llegan (jul 2026: Claude + investigador encontró debilidad en un candado nuevo sin uso en ~60 h vs 2 años de revisión humana — «ya hacen criptoanálisis de verdad»); quién se entera primero.
- **Los candados de repuesto**: amenaza cuántica (Shor) → estándares postcuánticos de EE.UU. 2024; Cloudflare: ~3/4 de conexiones ya usan candado doble (clásico + PQ) — «dos candados en la misma puerta; hay que romper los dos» — porque en 2022 un candidato PQ cayó en minutos en una PC común.
- **Agilidad criptográfica** (la idea central): «cambiar la cerradura sin tirar la puerta» — Vinod Vaikuntanathan (de los 21): «ten listos el plan B y el plan C antes de que se rompa el plan A».
- **Qué hacer si programas** (6 puntos): inventario de RSA/ECC (certificados, firmas, respaldos); actualizar (OpenSSL/OpenSSH/navegadores ya traen el candado doble para intercambio de llaves — ojo: certificados de identidad siguen clásicos); comprobarlo (un comando); no clavar el algoritmo en el código; priorizar lo que debe seguir secreto 10 años (harvest-now-decrypt-later); NO inventar criptografía ni comprar «a prueba de IA». «Nada de esto es urgente por el rumor; era importante desde antes».
- **La señal vigilable**: los números-reto de RSA (canarios de la mina, Lance Fortnow) — si cae uno de 1536 bits o más, esa es la alarma real.

## Notas críticas

- La mejor fuente del relevo en rigor: cronología con fechas, distinción sistemática rumor/dato, analogías correctas (licuado=_factorizar_, cinco mundos de Impagliazzo bien presentados), límites honestos (pruebas sin revisión humana completa), y consejo accionable sin alarmismo. Citas nombradas y verificables (Aaronson, Impagliazzo, Vaikuntanathan, Fortnow, Cloudflare). RÉCORD VERIFICADO en consolidación: RSA-260 = 260 dígitos ≈ 864 bits (blog de Cognition, Eric Lu, 2026-09-09) — la cifra «896 bits» del video era errónea; el caso Claude-60h sigue según el propio video — verificar fuentes primarias. ASR: «VP/VNP» = P/NP, «CIRC» nombre a verificar, «Clow»=Claude, «Impagliazzo» correcto. Sin patrocinios; CTA final.

## Cruces

- Par temático directo con **WL-849** (Shirudo: la IA defensiva en la ventana del parche — aquí la IA en criptoanálisis ofensivo/teórico; el eje «la IA acelera el ciclo ataque-parche» ×2 → umbral de hilo). **[[limites-de-los-llm]]** +WL-850 (qué sabe/no sabe la IA, verificación programa vs humana). Hilo criptografía-postcuántica ×1 (afín a WL-767 cuántica). La cronología del rumor es material canónico de [[la-etiqueta-miente]] (teléfono descompuesto, frase de Aaronson recortada) y del ecosistema «pánico IA» del tramo (WL-843 relato). Previsto informatica/.

## Cableado

Incluido en [[ia-seguridad]] (×3 con WL-849/851); [[limites-de-los-llm]] actualizado.
