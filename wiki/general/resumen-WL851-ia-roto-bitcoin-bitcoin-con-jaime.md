# WL-851 — Dicen que la IA ha ROTO Bitcoin. ESTO es lo que encontró de verdad
![Thumbnail](https://i.ytimg.com/vi/jEk9ULhFEOs/hqdefault.jpg)

- **Fuente original (raw)**: `raw/general/2026-11-30-si-la-ia-descifra-esto-se-cae-tu-banco-tu-whatsapp-y-tu-bitcoin.md`
- **Video**: https://www.youtube.com/watch?v=h8LrtVtz_0Q
- **Canal**: Bitcoin con Jaime (1.ª fuente del canal; «explico bitcoin con datos, no con humo»)
- **Publicado**: 2026-12-01 · **Duración**: 18:38 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio**: `general/`

## Qué trata

La contraparte Bitcoin del rumor RSA de la semana (espejo directo de WL-850): qué encontró realmente Claude (4 artículos, 541 páginas, teoremas verificados por máquina — grieta TEÓRICA en retículos con estructura), por qué no afecta a Bitcoin hoy, y el peligro real (Shor contra la curva elíptica) con fechas y cifras.

## Contenido

- **Qué pasó**: Anthropic publica 4 artículos descubiertos por un modelo interno de Claude — 132 teoremas en lenguaje verificable por máquina, sin revisión humana independiente aún; aviso previo a 21 criptógrafos y al gobierno de EE.UU.
- **Cómo se protege Bitcoin** (desde cero): clave privada = número de 78 cifras → pública → dirección (hash); curva SECP256K1 como «reloj de saltos» (adelante fácil, atrás 10^17 años según Chaincode Labs con un top-superordenador); analogía de la pintura mezclada.
- **La amenaza cuántica**: Shor 1994; los números se acercan — RSA: 20M cúbits (2019) → <1M (2025); curva de Bitcoin: <500.000 cúbits físicos y ~9 minutos (Google 2026); hoy: Willow 105 cúbits (harían falta ~5.000), récord de ruptura EC cuántica = clave de **15 bits** vs 256 de Bitcoin.
- **El detalle que casi nadie cuenta**: no todas las BTC tienen igual riesgo — la dirección normal esconde la clave pública tras el hash (el cuántico no deshace hashes); expuestas: direcciones antiguas, **reutilización** (~5M BTC) y **Taproot** (~200k) — total ~6,9M (⅓, informe Project 11 2026). Ahí están los ~1,1M de Satoshi (contra-punto Coindesk: repartidas en 32.000 direcciones de ~50 BTC).
- **El escudo y la grieta**: postcuántica NIST 2024 — Kyber (cifrar) y Dilithium (firmar) sobre **retículos con estructura** (caleidoscopio: guardar una pieza, girar el resto), Sphincs sobre hashes. El artículo «galáctico» (283 págs.): algoritmo cuántico que explota la estructura repetida del retículo — «galáctico» = más rápido solo en problemas imposiblemente grandes. Veredicto de los 21: ni 2^1000 operaciones cuánticas contra la versión ligera de Kyber/Dilithium (número de 302 cifras); Anthropic: «sin consecuencias prácticas hoy» — pero «confianza a largo plazo bajada» y los criptógrafos: «es razonable esperar que el ataque mejore» (Chris Peikert en BBC: a corto plazo, ninguna preocupación).
- **Precedente**: Claude vs «Hawk» — ataque en ~60 h y ~100.000 $ que dejó la seguridad efectiva a la mitad (espejo del dato de WL-850); rumores de Riemann, Musk, Chamath; Saylor (falacia lógica), Adam Back («la IA no es magia»); Damian Stelle: gestión «irresponsable».
- **Mercado**: BTC 57.800 → 60.600 tras el anuncio — «el mercado no vendió por miedo, hizo lo contrario».
- **Para Bitcoin**: impacto directo cero (Rob Hamilton: «impacto cero»); el peligro real es Shor contra SECP256K1 — «las curvas caerán primero» (Dev Ojha, Zcash). Ironía: Dilithium era candidata para el BIP 360 (que aún no elige firma); la vía reforzada: **firmas basadas en hash** (Blockstream ya transaccionó en Liquid 2026; tamaños: 64 B actual vs 2.420 Dilithium vs ~8.000 Sphincs vs 324 Blockstream). Justin Drake: «cree en los hashes».
- **El dilema Satoshi**: BIP 361 (Lopp +5): congelar a los 5 años las monedas no migradas de direcciones vulnerables vs vía intermedia **Hourglass** (1 BTC por bloque saliente, ~144/día — sin congelar).
- **Los relojes**: Global Risk Institute (26 expertos): 28-49 % de ruptura en 10 años; Project Eleven: escenario central 2033; Lopp: ≥una década; Drake alarmista (2027-28); **NIST: EC obsoleta después de 2030, prohibida después de 2035**; EE.UU. federal 2031; Ethereum 2029; Bitcoin = años de debate+consenso casi unánime.
- **Qué hacer tú**: no reutilizar direcciones (ojo Taproot), no creer titulares, vigilar la migración postcuántica. «No es consejo de inversión, es seguridad básica». Cierre personal: el riesgo dejó de ser solo de hardware (cuándo hay máquina) para ser también de matemáticas (qué encuentra la IA) — «la carrera no es contra la máquina, es contra el reloj».

## Notas críticas

- La fuente más completa del eje IA-seguridad del tramo: cifra por cifra con fuentes nombradas (Chaincode, Project 11, Coindesk, NIST, GRI, Peikert, Drake, Lopp, Hamilton, Ojha, Back, Stelle) y matices de ambos lados del dilema BIP 361/Hourglass. Complementa (no repite) a WL-850: mismo rumor, objeto distinto, mayor profundidad Bitcoin. Cifras según el propio video — verificar en consolidación (Sphincs ASR, «Kaiber»=Kyber, «Sailor»=Saylor, «Hawk»=HQF/otro). Marco cripto-nativo del canal señalado (defensa de Bitcoin consistente, pero con datos). Sin patrocinios.

## Cruces

- **Par directo con WL-850** (mismo rumor RSA/IA, misma semana, canal distinto y enfoque complementario) → el hilo **IA-seguridad-criptografía ×3** con WL-849 (umbral fuerte: arma→escudo→grieta-teórica). «Claude 60 h vs Hawk» aparece en AMBAS fuentes (WL-850/851) — dato cruzado consistente. [[limites-de-los-llm]] +WL-851 (verificación por máquina sin revisión humana — eco del «programa verifica» de WL-850 y del agente-testea de WL-846/849). Soberanía computacional (WL-843/847) +WL-851 (possesión amenazada por matemáticas-IA). Hilo «monedas congeladas/dead coins» ×1. Previsto general/.

## Cableado

Incluido en [[ia-seguridad]] (×3 con WL-849/850) y [[soberania-computacional]].
