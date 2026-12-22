# WL-1244 — MCP vs RAG vs API vs A2A: el mapa de la IA explicado en 19 minutos (Cognix)
![Thumbnail](https://i.ytimg.com/vi/no3pI3vGS5g/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-05-mcp-vs-rag-vs-api-vs-a2a-el-mapa-de-la-ia-explicado-en-19-minutos.md (YouTube no3pI3vGS5g, canal Cognix, 2026-10-05, es/subs automáticos es, 19:17).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — arquitectura de agentes: API, RAG, function calling, MCP y A2A explicados por capas con un agente ejemplo.

## Qué es

Explicación por capas del stack de un agente de IA real, siguiendo a **Atlas**, un asistente de viajes ficticio, y presentando cada pieza exactamente cuando el agente "choca contra una pared": API → RAG → function calling → MCP → A2A. Objetivo: que la diferencia entre siglas que las demos dejan borrosa quede clara antes de llevar nada a producción.

## Conceptos clave

- **API**: contrato entre programas — qué pedir, en qué formato y qué devuelve; su valor es la **previsibilidad**. Un LLM dentro de ese sistema entiende el objetivo del usuario ("planificá mi viaje a Tokio evitando escalas nocturnas") pero la API sigue exigiendo endpoints, campos y credenciales exactas: "inteligencia sin interfaz". Describir funciones a mano escala mal: 10 herramientas inflan las instrucciones y cada cambio de esquema puede romper algo en silencio.
- **RAG (generación aumentada por recuperación)**: primera pared de Atlas — el modelo no sabe datos privados y cambiantes (vencimiento del pasaporte, saldo de puntos, política de la empresa) y el fine-tuning no es base de datos confiable. RAG: fragmentar documentos, indexarlos (keywords, embeddings o híbrido), aplicar **permisos del usuario**, recuperar los mejores pasajes y ponerlos en contexto antes de generar — "respuesta al libro abierto", fresca y verificable. No da capacidad: responde *qué necesita saber*, no *qué puede hacer*; y el material recuperado hay que tratarlo (políticas desactualizadas confunden, documentos maliciosos pueden inyectar instrucciones, datos de más violan el mínimo necesario).
- **Function calling**: ciclo motor de los agentes — el modelo propone una llamada estructurada (buscar vuelos con origen/destino/fechas), el **host** valida, la herramienta ejecuta y el resultado vuelve al modelo, que decide el siguiente paso. Útil pero artesanal: cada servicio requiere conector a medida que mantener.
- **MCP (Model Context Protocol)**: estándar abierto de **Anthropic (noviembre 2024)** que estandariza la conexión app-IA ↔ herramientas. Analogía correcta del video: es el "USB-C de la IA" pero solo estandariza la comunicación — **no reemplaza a la API** (se apoya sobre REST, que sigue siendo el conjunto de reglas del servicio), no hace autenticación ni validación por sí, y no busca ni genera: también expone **recursos** (archivos, registros) y **prompts** (plantillas), pero el pipeline RAG sigue siendo tu trabajo. Arquitectura: host MCP con clientes MCP que negocian capacidades con cada servidor (JSON-RPC; stdio en local, HTTP streaming en remoto); cada servidor anuncia sus herramientas con esquema legible por máquina.
- **A2A (agent-to-agent)**: tercera pared — demasiadas herramientas en un solo agente lo vuelven lento e impreciso; las organizaciones reparten especialistas. Protocolo presentado por **Google (abril 2025)** para que agentes independientes de equipos o empresas distintas descubran qué sabe hacer cada uno, intercambien mensajes y gestionen tareas. Pieza central: la **agent card**, ficha legible por máquina (qué hace, formatos, cómo autenticarse) — "tarjeta de servicio, no perfil social": declara capacidades, **no prueba confiabilidad**; el descubrimiento debe ir por fuentes confiables y cada servicio decide los permisos.
- **Flujo final integrado**: un solo pedido ("reservá Tokio, segunda semana de marzo") atraviesa las cuatro capas — RAG trae solo los hechos necesarios; MCP consulta calendario y tarifas en vivo con validación y registro por acción; la tarifa supera el límite de empresa y se envía a finanzas por A2A (aprobación atada a ese itinerario, monto y vencimiento); Atlas re-verifica, muestra los montos y espera la **confirmación humana** antes de comprar. "Un solo pedido, cuatro roles claros".

## Relacionado

- Par directo con [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]] (implementación práctica de la capa RAG que aquí queda conceptualizada).
- Cruza con las fuentes de agentes de código de la wiki: MCP/A2A son la infraestructura estándar de ese dominio; la disciplina de permisos y confirmación humana conecta con el patrón de orquestación de esta misma wiki.
- Consolidación aplazada: página de concepto "stack de agentes: RAG/MCP/A2A", entidades Anthropic (MCP) y Google (A2A).
