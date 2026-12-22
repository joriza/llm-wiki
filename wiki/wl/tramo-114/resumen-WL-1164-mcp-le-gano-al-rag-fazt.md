# WL-1164 — Las empresas pequeñas no quieren pagar API: por qué el MCP le ganó al RAG (Fazt Code)
![Thumbnail](https://i.ytimg.com/vi/mX1DJ2g3pL4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-05-las-empresas-pequenas-no-quieren-pagar-api-por-que-el-mcp-le-gano-al-rag.md (YouTube mX1DJ2g3pL4, canal Fazt Code, 2026-12-05, es con subs automáticos, 17:42).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-uso-practico/** — integración de IA en empresas pequeñas vía MCP; candidata también a frontera-industria-ia/ por la adopción del estándar.

## Qué es

Fazt argumenta que el patrón dominante de 2025 — construir un chat con **RAG** (Retrieval Augmented Generation) conectado a una API de IA — no encaja con las empresas pequeñas porque **no quieren pagar API por uso**: el gasto es impredecible por trabajador y exige construir, desplegar y mantener un chat propio. La alternativa que propone es exponer los datos de la empresa vía **MCP (Model Context Protocol)** y dejar que cada trabajador lo conecte desde el chat que ya usa (Claude, ChatGPT) con su suscripción existente (~20 USD/mes plan individual).

## Conceptos clave

- **El problema del RAG por consumo**: cada pregunta = llamada a API de pago; para una empresa pequeña es un riesgo presupuestario y limitar usuarios resulta incómodo. Además los trabajadores ya tienen chats con suscripción pagada; a lo que no acceden es a los datos de la empresa.
- **MCP sin modelo propio**: el MCP no contiene ninguna IA; es un conector entre el chat del usuario y la API del sistema. La empresa sigue siendo dueña de los datos y del control de acceso: una API bien diseñada (permisos, roles) da un MCP bien diseñado.
- **Flujo**: el chat del trabajador llama al MCP → el MCP llama a la API → la API consulta los datos y devuelve. Ejemplo: un vendedor con rol limitado pregunta «¿cuánto vendimos este mes?» desde Claude.
- **Conexión práctica**: en Claude Desktop se añade como conector personalizado con la URL; para desarrollo local se usa **Cloudflare Tunnel** (sin login) para exponer HTTPS. ChatGPT: ajustes → complementos → añadir servidor MCP personalizado. Autenticación OAuth contra la app.
- **Casos demostrados**: crear productos, insertar en bloque una grilla de Excel, consultas de stock total (3084 unidades), gráficos de barras generados desde el chat sin implementarlos en la web.
- **CLI + skills como alternativa para agentes de terminal**: los CLI se instalan en la máquina de cada usuario; el MCP no requiere instalar nada, solo conectar por URL.
- **¿Murió el RAG?** No: conviven. El RAG (búsqueda por significado) sigue teniendo sentido para documentación suelta (PDFs, manuales); para datos estructurados en base de datos el MCP hace consultas exactas y basta. Google Maps ya abrió su MCP para agentes, sin construir app nueva.
- **Control**: quién paga/accede se resuelve con permisos de la API; para más privacidad, planes Teams (ChatGPT/Claude for enterprise).

## Relacionado

- «Par con [[resumen-WL-1166-crackeo-rsa-pelado-nerd]]»: ambos tratan cómo la IA de frontera interviene en infraestructura crítica — ahí criptografía, aquí acceso a datos corporativos.
- Cruza con [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]] (RAG clásico con Ollama/LangChain): contraste entre RAG por embeddings y acceso estructurado vía MCP.
- Tema MCP y agentes de código → consolidación con dominio agentes-de-codigo/ y frontera-industria-ia/.
