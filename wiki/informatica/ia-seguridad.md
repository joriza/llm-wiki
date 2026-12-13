# IA-seguridad: la misma máquina como arma y como escudo

- **Tipo**: página de concepto.
- **Dominio**: `informatica/` (seguridad).
- **Creada**: 2026-12-05 (consolidación T63 relevo 1, tramo 112 — umbral cumplido: 3 fuentes del mismo relevo).
- **Fuentes**: [[resumen-WL849-shirudo-escudo-ia-kernel-pelado-nerd]] (WL-849, self-hosting — Shirudo: parches eBPF agénticos sin reinicio) · [[resumen-WL850-ia-rompio-rsa-lo-que-sabemos-conciencia-artificial]] (WL-850, informatica — fact-check del pánico RSA) · [[resumen-WL851-ia-roto-bitcoin-bitcoin-con-jaime]] (WL-851, general — Claude vs retículos postcuánticos).

## El patrón

Tres fuentes de la misma semana (nov-dic 2026) describen la IA en los tres papeles posibles del ciclo de seguridad:

- **La IA como escudo** (WL-849): Shirudo (OpenAI+Cisco, beta open source) usa agentes para cerrar la ventana entre CVE publicada y parche disponible — generan→reproducen→testeando→aplican parches eBPF firmados sin reiniciar el kernel (raíces en Tetragon; precedentes Cilium). El agente-verificador de [[agentes-de-codigo]] llevado a infraestructura crítica.
- **La IA como criptoanalista real pero teórico** (WL-850/851): el récord público de factorización con ayuda de agentes de IA (RSA-260: 260 dígitos ≈ 864 bits, sep 2026, Cognition/Devin sobre CADO-NFS en GPU, ~$400k, método clásico GNFS) está lejos del candado real (2048; RSA-1024 ≈ 309 dígitos se estima en ~$30M y RSA-2048 sigue ~mil millones de veces más duro); Claude encontró en ~60 h y ~$100k una debilidad que redujo a la mitad la seguridad de un candado postcuántico nuevo **sin uso** (HQF/Hawk); los 4 artículos de Claude sobre retículos con estructura (541 págs., 132 teoremas verificados por máquina) son una grieta **teórica** — los 21 criptógrafos: ni 2^1000 operaciones cuánticas contra Kyber/Dilithium ligeros — pero «es razonable esperar que el ataque mejore» (Peikert) y Anthropic bajó su confianza a largo plazo.
- **La regla que queda**: «la IA no rompe candados probando más rápido — busca atajos, como un matemático» (WL-851); el atajo publicado funciona en cualquier computadora (a diferencia de la cuántica, que necesita una máquina que aún no existe — Willow 105 cúbits vs ~500.000 necesarios).
- **Ver también**: [[informatica]] (página-hub del dominio).

## La lección transversal

- **Verificación por máquina sin revisión humana** (WL-851: teoremas «certificados por una máquina aunque falte que los matemáticos los entiendan»; WL-869: alucinación = lo probable que no es lo cierto) — la misma estructura del flujo agéntico de WL-846/849: generar, testear, aplicar — con firma criptográfica donde el dominio es el kernel.
- **La respuesta no es más cripto sino agilidad**: candado doble postcuántico (~70 % navegador→Cloudflare), «tené listos el plan B y el plan C antes de que se rompa el plan A» (Vaikuntanathan), cosechar-ahora-descifrar-después como fecha límite ya pasada para secretos de 10-20 años.
- **La gestión del anuncio**: Aaronson (rumor→aclaración), los 21 criptógrafos independientes, el disclosure planetario sin destinatario único — y la contradicción «no puede alucinar» corregida (WL-870: garantiza el formato, no el acierto).

## Ver también

[[agentes-de-codigo]] · [[limites-de-los-llm]] · [[soberania-computacional]] · [[la-etiqueta-miente]] (el rumor «la IA rompió RSA» como teléfono descompuesto documentado).

## Actualización 2026-12-13 (consolidación T69 relevo 3, tramo 113 — WL-889 + cifra verificada)

**Corrección de cifras (T68→T69)**: las cifras «896 bits» (WL-850) y «862 bits» (WL-855) son garbiñeos del ASR de los videos — **el récord real es RSA-260 ≈ 864 bits** (verificación del orquestador). Esta página cita el lado 896 de WL-850: la cifra queda corregida a RSA-260 ≈ 864 bits para futuras citas.

WL-889 ([[resumen-WL889-crackeo-rsa-pelado-nerd]], informatica/ — Pelado Nerd ×10): la 4.ª voz del eje IA-seguridad y la que más se acerca al lenguaje técnico — lee el **PDF técnico de la NSA** al detalle (pide RSA 3072 o P384: «no nombra RSA 2048 porque da miedo, pero de facto te dice pasate»); «no es una amenaza inmediata ni generalizada»; «no estamos condenados, pero esto ya no es un simulacro»; Google deja de confiar en CAs ECDSA P256 desde mar 2027; modo híbrido; **Cloudflare 73 % exacto** del tráfico en postcuántico (cierra la cadena de varianza ~70 %/~3-4/73 %); las 3 teorías del canal (marketing / **mejora parcial — lo más probable** / plazo 2030 «ya era la sugerencia desde 2016, se adelantó»); el paper «galáctico» de Anthropic coincide con WL-851/855 («necesitaría más átomos que los del universo observable»).
