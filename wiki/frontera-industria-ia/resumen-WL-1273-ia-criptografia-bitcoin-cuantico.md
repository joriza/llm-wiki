# WL-1273 — Dicen que la IA ha roto Bitcoin: esto es lo que encontró de verdad (Bitcoin con Jaime)
![Thumbnail](https://i.ytimg.com/vi/h8LrtVtz_0Q/hqdefault.jpg)

- **Fuente original**: raw/frontera-industria-ia/2026-12-01-dicen-que-la-ia-ha-roto-bitcoin-esto-es-lo-que-encontro-de-verdad.md (YouTube h8LrtVtz_0Q, canal Bitcoin con Jaime, 2026-12-01, es con subs automáticos es, 18:38).
- **Dominio**: `frontera-industria-ia/` — IA aplicada a matemáticas avanzadas, criptografía postcuántica y el riesgo cuántico de Bitcoin.

## Qué es

Desmontaje con datos del rumor «la IA rompió Bitcoin»: Anthropic publicó 4 artículos (hasta 541 páginas, 132 teoremas verificados por máquina, sin revisión humana independiente) donde un modelo interno de Claude halló un algoritmo cuántico «galáctico» contra la criptografía de **retículos con estructura** — la base de Kyber/Dilithium del NIST. Resultado real: grieta **teórica** sin impacto práctico (ni con 2^1000 operaciones contra Kyber/Dilithium ligeros), aviso previo a 21 criptógrafos y al gobierno de EE. UU. Ni RSA ni la curva de Bitcoin fueron rotas; el mercado incluso subió (57.800 → ~60.600 $).

## Conceptos clave

- **Seguridad de Bitcoin**: la clave privada es un número aleatorio de 78 cifras; de ella se deriva en un sentido la pública (analogía de la pintura mezclada). La curva SECP256K1 es un «reloj» de saltos — invertirlo con hardware clásico llevaría ~10^17 años (informe de Chaincode Labs con el superordenador Frontier).
- **Amenaza cuántica**: el algoritmo de **Shor** (1994) resuelve el problema del logaritmo discreto; los requisitos se derrumban — RSA de 20M de cúbits (2019) a <1M (Google, 2025) y <500.000 cúbits físicos para la curva de Bitcoin (2026), ~9 minutos por clave. Hoy: chip Willow con 105 cúbits; récord de clave elíptica rota = 15 bits vs 256 de Bitcoin. No existe la máquina, pero el reloj corre.
- **Exposición desigual**: ~6,9M de BTC (≈1/3, Project 11) tienen la clave pública a la vista — direcciones reutilizadas (~5M), direcciones antiguas (~1,7M) y Taproot (~200k). Ahí están los ~1,1M de BTC de Satoshi. Las direcciones normales esconden la pública tras un hash, que lo cuántico no deshace.
- **Criptografía postcuántica**: NIST 2024 aprueba Kyber (cifrado) y Dilithium (firmas), ambos sobre **retículos con estructura** (cuadrícula en 768 dimensiones con patrón repetido que reduce tamaño de claves), y Sphincs+ (hashes). El hallazgo de la IA explota justo esa estructura repetida — «galáctico»: teóricamente más rápido, inútil en la práctica.
- **Impacto en Bitcoin**: impacto cero directo (no usa retículos), pero la ironía es que Dilithium era candidata para el BIP 360; la vía de **firmas basadas en hash** (Blockstream, primeras transacciones postcuánticas en Liquid, 324 bytes vs 64 actuales) sale reforzada — «cree en los hashes» (Justin Drake).
- **Dilema de las monedas muertas**: BIP 361 (Lopp) propone congelar a los 5 años las monedas no migradas de direcciones vulnerables — sacrificar la propiedad sagrada de «nadie congela tus monedas»; alternativa Hourglass: limitar a 1 BTC por bloque (~144/día).
- **Cronograma**: expertos del Global Risk Institute dan 28-49% a romper estos candados en 10 años; NIST: firmas elípticas obsoletas tras 2030, prohibidas tras 2035. Previos: la IA de Anthropic rompió HAWK a la mitad de seguridad en ~60 h/100k $. Consejo práctico: no reutilizar direcciones.
- **La lección de fondo**: el riesgo cuántico ya no es solo de hardware — es también de matemáticas, y las matemáticas ahora las hace una IA que encontró lo que no vieron los mejores criptógrafos.

## Relacionado

- Dominio frontera-industria-ia/ (capacidad emergente de los modelos en matemáticas; protocolo de divulgación responsable de Anthropic).
- Cruza con [[resumen-WL-1270-bilinkis-ia-que-viene]]: la IA como potencia que supera a los especialistas humanos.
- Eje criptografía/informatica-teoria/ si se crea el dominio.

**Cruces (consolidación tramo 114, 2026-12-22)**: [[criptografia-postcuantica]].
