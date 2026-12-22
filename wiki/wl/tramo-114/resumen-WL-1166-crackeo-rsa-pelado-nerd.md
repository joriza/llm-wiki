# WL-1166 — Todo lo que tenés que saber sobre el crackeo a RSA está en este video (Pelado Nerd)
![Thumbnail](https://i.ytimg.com/vi/Py19izduL9c/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-08-todo-lo-que-tenes-que-saber-sobre-el-crackeo-a-rsa-esta-en-este-video.md (YouTube Py19izduL9c, canal Pelado Nerd, 2026-12-08, es con subs automáticos, 21:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — episodio de actualidad: laboratorios de IA de frontera (Anthropic/OpenAI) reportan debilidades criptográficas; la parte didáctica de RSA/curvas elípticas es claramente informatica-teoria/.

## Qué es

Cronología del pánico de fines de noviembre–diciembre de 2026: rumores de que la IA habría roto **RSA 2048** (charla borrada del calendario del workshop de criptógrafos en el MIT, 7,2 M de visitas al sitio del nuevo Cryptography Incident Review Group, tuit de Elon Musk), el paper teórico de Anthropic sobre retículos, el comunicado de la **NSA** pidiendo migración inmediata a criptografía postcuántica, y la confirmación final de que **Anthropic y OpenAI** encontraron, cada una por su lado, debilidades en criptografía en uso actual.

## Conceptos clave

- **Base criptográfica**: cifrado simétrico vs asimétrico; RSA se basa en la dificultad de **factorizar** el producto de dos primos (GNFS, el mejor algoritmo clásico; RSA 2048 = 617 dígitos, miles de millones de años con computadoras normales). Las curvas elípticas se basan en el **logaritmo discreto**, con claves más chicas para igual seguridad: X25519 (HTTPS), Ed25519 (SSH), P-256 (JWT/ES256), SECP256K1 (Bitcoin).
- **Computación cuántica**: el algoritmo de **Shor (1994)** rompe RSA y curvas elípticas en tiempo polinomial, pero no existe hardware a esa escala; la respuesta es la criptografía postcuántica sobre **retículos/lattices**: ML-KEM (intercambio de claves) y ML-DSA (firmas).
- **El paper de Anthropic era real pero «galáctico»**: ataque cuántico teórico contra los retículos (¡la postcuántica, no RSA!) que necesitaría más átomos que los del universo observable. NPR lo tituló mal.
- **El comunicado de la NSA (2 de diciembre)**: migración inmediata a postcuántica, no por computadoras cuánticas sino porque «empresas de IA de frontera» divulgaron responsablemente descubrimientos que afectan criptografía en uso. Contradicción con «no es amenaza inmediata ni generalizada»; nadie decía qué algoritmos. Comunicado conjunto de 8 empresas (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) y CEO de Cloudflare alimentando el fuego («hay cosas peores que eso», luego borrado).
- **Análisis de Filippo Valsorda** (mantenedor de criptografía de Go): como la NSA no menciona máquina cuántica, probablemente es un **ataque clásico** caro de correr; su lectura: **curvas elípticas de 256 bits probablemente rotas** (X25519, Ed25519, P-256 — «peor que RSA», por eso la tabla importa), RSA y P-384 probablemente bien temporalmente, postcuántica bien. La ausencia de RSA 2048 de la lista 2016 no lo declara roto (ya entonces se recomendaba RSA-3072).
- **Confirmación Anthropic/OpenAI (sábado)**: debilidades en la matemática de los algoritmos, no un bug; hallazgos restringidos, protección de sus modelos, migración postcuántica propia adelantada a 1er semestre 2027. Google deja de confiar en CAs con claves ECDSA P-256 desde el 15-3-2027.
- **Qué hacer**: lo urgente es el **intercambio de claves** (riesgo *harvest now, decrypt later*): modo **híbrido** clásico+postcuántico (Chrome/OpenSSL ya usan X25519+ML-KEM-768; el 73% del tráfico humano de Cloudflare ya va cifrado postcuántico). Firmas (menos urgente): rotar claves SSH viejas (OpenSSH ya genera híbridas), parche NSA para JWT ES256 (RSA-3072 o P-384), activar pre-shared key en WireGuard, inventario completo (VPNs, firmware, equipos borde) — el plazo 2030 se adelantó a «ahora», como pasó con Log4j.
- **Teorías del autor**: descarta marketing; lo más probable es una **mejora parcial** del ataque (más rápido pero aún caro, accesible en ~1 año); lo menos probable, todo roto de un día para otro.

## Relacionado

- «Par con [[resumen-WL-1164-mcp-le-gano-al-rag-fazt]]»: dos caras de la IA de frontera de finales de 2026 — como capa de acceso a datos corporativos y como fuente de hallazgos criptográficos reportados al gobierno.
- Conecta con el histórico de criptografía postcuántica y con la mentalidad de inventario/rotación típica de seguridad (dominio informatica/ y self-hosting/).
