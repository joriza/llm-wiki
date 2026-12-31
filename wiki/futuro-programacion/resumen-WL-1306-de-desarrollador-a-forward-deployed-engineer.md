# WL-1306 — De desarrollador a Forward Deployed Engineer: Qué aprender el 2027? (HolaMundo)
![Thumbnail](https://i.ytimg.com/vi/foTmvzJ5NKo/hqdefault.jpg)

- **Fuente original**: raw/futuro-programacion/2026-12-14-de-desarrollador-a-forward-deployed-engineer-que-aprender-el-2027.md (YouTube foTmvzJ5NKo, canal HolaMundo, 2026-12-14, es con subtítulos automáticos, 12:24).
- **Dominio**: `futuro-programacion/` — impacto de la IA en el oficio de programar: empleo, roles emergentes y demanda laboral.

## Qué es

Análisis de HolaMundo del auge del rol **Forward Deployed Engineer (FDE)** en 2026-2027: qué es, de dónde viene, quién lo contrata, cuánto paga en EE. UU., Latam y España, y qué capacidades exige para llegar ahí.

## Conceptos clave

- **Qué es**: ingeniero de software que trabaja dentro de la empresa del cliente, propone soluciones (casi siempre de IA) y las lleva a operación real. Término inventado por Palantir (del lenguaje militar, sus FDE se llamaban «Deltas»). Frente al ingeniero de producto no espera roadmap: entra directo a los problemas del cliente; frente al consultor no hace presentaciones: escribe código que va a producción.
- **Por qué explota ahora**: con IA, validar una idea y demostrar un prototipo es baratísimo; el nuevo cuello de botella es poner en producción, mantener y extender. Cita un informe del MIT: ~95% de los pilotos de IA empresarial fracasan.
- **Datos de mercado (US)**: de ~50 ofertas/mes a fines de 2024 a más de 4.000 en junio de 2026; censo de 1.111 puestos en 429 empresas (4 dic 2026). Inversiones: AWS >1.000 M USD en una organización de FDE; Microsoft lanzó «Frontier Company» con 2.500 M y ~6.000 expertos dentro de clientes. Contratan laboratorios (OpenAI, Anthropic), plataformas de datos (Palantir, Databricks), SaaS (Salesforce, SAP) y consultoras (Accenture, Deloitte, PwC). Banda media en EE. UU.: 170.000–247.000 USD/año; Anthropic publica ofertas de 280.000–320.000 USD.
- **Latam**: existe en toda la región, sobre todo como puesto remoto para empresas extranjeras; México 20 ofertas, Argentina 16, Colombia 14, Chile 6 (8 dic 2026), de Salesforce, Eleven Labs, Happy Robot, Google Cloud, Murphy AI, entre otras. Ventaja: huso horario compatible con EE. UU. Casi no hay avisos junior: piden 5+ años de experiencia.
- **España**: mercado ~4 veces más denso que Latam sumada, concentrado en Madrid y Barcelona (también Valencia y Zaragoza), un tercio remoto. Empresas: AstraZeneca, Deloitte, Indra, Novartis, Revolut, MercadoLibre, Accenture, Palantir, Salesforce, Nvidia, N8N. Banda salarial: 30.000–202.000 EUR/año; lo alto es para senior/mid-senior. No es exclusivo de tecnología: farmacéutica, consultoría, banca.
- **Perfil en forma de T y tres capas**: base técnica sólida + habilidades sociales para hablar con el cliente. Análisis de más de 1.000 avisos: la base técnica se da por sentada; marca la diferencia la puesta en producción con IA y la experiencia con clientes.
  - *Ingeniería*: Python, TypeScript, JavaScript, SQL, AWS/GCP/Azure, Docker; integrar y mover datos (APIs REST, webhooks, auth, colas, conectores a ERP/CRM); frontend (React); full stack.
  - *IA aplicada*: LLM por API, RAG, evals, ingeniería de prompts, agentes con función/tool calling, MCP; bases vectoriales, chunking, trazabilidad, costo, latencia, guardarraíles. Se pide capacidad más que marca (casi no se cita LangChain): la IA se trata como commodity.
  - *Cliente y negocio*: levantar requerimientos, gestionar stakeholders, extraer reglas no escritas, rediseñar flujos, tolerar la ambigüedad y criterio de producto. 2026 pasó de una pila de conocimiento técnico a un híbrido descubrir-cliente + implementar.
- **Transversal**: seguridad y privacidad (salud, banca, farmacéutica), inglés fluido y disponibilidad para viajar 20–50%. Aunque se publique como entry level, piden 4–7 años (Palantir lo bajó a 1–4): juniors no entran directo.
- **Balance Latam 2025→2026**: el rol pasó de desconocido a categoría propia, pero la región exporta talento más de lo que contrata localmente; crecimiento real con tamaño modesto frente al AI Engineer. Consejo para entrar: ofrecer implementar gratis una solución (práctica laboral), construir un agente o RAG, llevarlo a producción y documentar el aprendizaje con el cliente.

## Relacionado

- Encaja en [[futuro-programacion]] y cruza con [[agentes-de-codigo]] y [[ia-uso-practico]] (RAG, evals, MCP, agentes en producción).
