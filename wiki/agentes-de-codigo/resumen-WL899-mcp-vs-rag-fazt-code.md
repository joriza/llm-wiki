# WL-899 — Las empresas pequeñas no quieren pagar API: por qué el MCP le ganó al RAG
![Thumbnail](https://i.ytimg.com/vi/mX1DJ2g3pL4/hqdefault.jpg)

- **Fuente original (raw)**: `raw/agentes-de-codigo/2026-12-05-las-empresas-pequenas-no-quieren-pagar-api-por-que-el-mcp-le-gano-al-rag.md`
- **Video**: https://www.youtube.com/watch?v=mX1DJ2g3pL4
- **Canal**: Fazt Code (21.ª fuente — la entidad ya tiene sede agentes-de-codigo/)
- **Publicado**: 2026-12-05 · **Duración**: ~17:45 · **Idioma**: es (ASR; garbiñeos: «MSP»=MCP — Model Context Protocol, «RAG» correcto)
- **Dominio previsto**: agentes-de-codigo/

## Qué trata

Tutorial técnico para empresas pequeñas: por qué **el MCP le ganó al RAG** — en vez de construir un chat con RAG (caro, límites por usuario, embeddings), crea un **MCP server** que expone tus datos de negocio y deja que cada trabajador use su propio chat (ChatGPT, Claude, Gemini) para consultarlos.

## Contenido

- **El problema con el RAG**: cada trabajador hace consultas → cada consulta cuesta tokens de API → hay que limitar a cada usuario → es incómodo; además muchos ya pagan suscripciones (Gemini/Claude/ChatGPT) — «la idea es muy simple: en vez de construir un chat, permite que tus trabajadores con su propio chat consulten tu base de datos».
- **El MCP server**: «el MCP no tiene ningún modelo — no necesita ninguno. Solamente es una forma en la que [el chat] puede comunicarse con tu base de datos»; dos direcciones (API + MCP); conexión personalizada desde ChatGPT (añadir conector personalizado) o Claude; autenticación con usuario/contraseña; permisos (lectura/escritura, preguntar siempre vs siempre permitir).
- **La demo**: aplicación web + API + MCP para inventario — consultar productos, registrar, crear 10 de ejemplo, stock total, gráfico de barras — todo desde el chat; también funciona desde ChatGPT añadiendo el conector personalizado.
- **La conclusión**: «para bases de datos como ventas, clientes o inventario no hace falta inventar un RAG la mayoría de las veces — el MCP es más práctico»; el acceso se controla con el plan Teams (ChatGPT para empresas o Claude Teams).

## Notas críticas

- Tutorial técnico correcto y práctico: el argumento MCP-vs-RAG es real (el MCP evita pagar API por consulta y aprovecha las suscripciones existentes de los trabajadores); la demo es completa (crear/consultar/graficar); el detalle de permisos por herramienta es correcto. ASR con garbiñeos sistemáticos («MSP»=MCP). Patrocinio Don Dominio excluido. Fazt Code ×21 — la entidad ya tiene sede agentes-de-codigo/.

## Cruces

- **[[agentes-de-codigo]]** +WL-899 (MCP como el estándar que WL-871 ya documentaba — aquí la demo práctica para pymes). Par con [[servidores-mcp]] (ia-uso-practico/). Previsto agentes-de-codigo/.
