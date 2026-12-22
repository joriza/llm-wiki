# WL-1100 — ¡Por fin! Conecta Odoo a la IA con Claude MCP (Fazt)
![Thumbnail](https://i.ytimg.com/vi/Wznzbz4rbtA/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-07-por-fin-conecta-odoo-a-la-ia-con-claude-mcp.md (YouTube Wznzbz4rbtA, canal Fazt, 2026-10-07, ES con subs automáticos, 16:48).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-uso-practico/** — integración de un ERP real con IA vía MCP; candidata alternativa agentes-de-codigo/.

## Qué es

Tutorial paso a paso de **Fazt** para conectar **Odoo** (ERP/CRM open source: contabilidad, CRM, documentos, sitio web, compras, ventas, facturación, RR. HH.) a un asistente de IA mediante su **servidor MCP oficial**. La demo usa Claude (chat/desktop) como cliente MCP, pero señala que cualquier herramienta que soporte MCP (Claude Code, GPT Codex, Cursor, Open Code) sirve. La tesis: tareas que antes exigían aprender la interfaz y saltar entre módulos se delegan ahora en lenguaje natural, con el usuario revisando cada paso.

## Conceptos clave

- **Qué es Odoo**: plataforma modular de gestión empresarial que se va extendiendo a medida que crece el negocio; en el video se instala con módulos de e-commerce, CRM, facturación, documentos y empleados.
- **MCP (Model Context Protocol)**: conector estándar que permite a aplicaciones de IA comunicarse con plataformas externas; Odoo lo expone como módulo «Servidor MCP e IA» que se activa desde Aplicaciones.
- **Configuración**: (1) activar el módulo MCP en Odoo; (2) crear una **clave de API** en Mi perfil → Preferencias → Seguridad, con alcance MCP y caducidad (día/mes/año); (3) pegar URL + API key en el cliente de IA dentro de una carpeta de trabajo, para centralizar reportes y descargas.
- **Herramientas de lectura y escritura**: por defecto solo se exponen 5 herramientas de lectura. Para escribir hay que activar el modo desarrollador (Ajustes → Técnico → **Acciones del servidor**) y marcar «Disponible en MCP» en cada acción: crear registros, actualizar registros, cargar datos de muestra, obtener HTML de páginas, describir reportes de contabilidad, etc. El conteo de herramientas pasa de 5 a 13 en la demo.
- **Casos de uso mostrados**: crear y actualizar contactos por chat; registrar tres clientes dictados en texto libre (sin formato riguroso) y generar sus oportunidades de CRM; pegar un correo de cliente y pedir el flujo completo (oportunidad + recordatorio en calendario + checklist); consultas («¿cuál es el componente más caro que compra Diego?»). El propio modelo detecta errores (NIF inválido) y propone correcciones.
- **Human in the loop**: el asistente puede pedir confirmación paso a paso; el autor recomienda revisar los primeros flujos, dar ejemplos del flujo de trabajo y, cuando está maduro, capturarlo como **skill** para no repetirlo.
- **Limitaciones observadas**: sin conversión de monedas activada, el modelo ofrece opciones en vez de decidir; los datos de muestra son ficticios; la interfaz traducida cambia los nombres de las acciones MCP.

## Relacionado

- **Par con** el eje MCP de la wiki ([[resumen-WL-1098-programar-agentes-ia-2026-rsc]] — arneses de agentes como clientes MCP) y con los tutoriales previos de Odoo del canal citados en el raw.
- Cruza con ia-uso-practico: automatización de oficina con LLM sin escribir código.
