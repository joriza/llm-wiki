# WL-1023 — Cómo usar REA para clonar apps con IA (explicado fácil) (Martín Toledo | IA & Automatización)
![Thumbnail](https://i.ytimg.com/vi/1yUWkR32QXQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-15-como-usar-rea-para-clonar-apps-con-ia-explicado-facil.md (YouTube 1yUWkR32QXQ, canal Martín Toledo | IA & Automatización, 2026-10-15, es con subs automáticos, 25:21).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — agente de código (Claude Code/Codex) conectado vía MCP a herramientas de ingeniería inversa.

## Qué es

Explicación divulgativa de **REA (Reverse Engineer Anything)**, repositorio de GitHub en plena explosión (~230.000 estrellas en menos de dos semanas, desde ~400 el 2 de octubre) que conecta un agente de código (Claude Code o Codex) con herramientas de análisis de software para investigar cómo funciona una aplicación y construir una versión propia. Incluye instalación, conceptualización de la ingeniería inversa y demo en vivo clonando la interfaz de TypeLess.

## Conceptos clave

- **Ingeniería inversa hoy**: recorrer el camino «desde el resultado funcionando hacia cómo lo consigue». Antes existían herramientas (Ghidra, IDA, Hopper para binarios; otras para apps web), pero exigían saber usarlas y conectar pistas; REA baja la barrera: el usuario solo plantea el objetivo y el agente orquesta las herramientas.
- **Las 5 piezas del flujo**: (1) el humano con una pregunta concreta, (2) el agente trabajador (Claude Code / Codex), (3) REA como capa que da acceso a las herramientas de análisis, (4) hallazgos devueltos con evidencias y lo aún-desconocido, (5) uso del aprendizaje: explicar, documentar o escribir una nueva implementación.
- **MCP como «enchufe»**: la conexión tipo estándar que permite al agente usar herramientas externas — aquí las herramientas de investigación que REA expone.
- **Distinción disciplinada**: separar lo **observado** (hallado realmente), lo **deducido** (interpretación de pistas) y lo **desconocido**; la IA tiende a maquillar respuestas convincentes aunque no lo sepa todo.
- **Demo**: con una captura de pantalla de TypeLess y un prompt acotado (respetar distribución, colores y contenido ficticio; solo el aspecto visual; HTML autocontenido; sin dependencias extra), el agente clona la interfaz casi idéntica. Para replicar funcionalidad (dictado por voz) habría que dejar investigar más a fondo.
- **Uso legítimo vs. límites**: copiar para **uso personal/local** para ahorrar suscripciones (TypeLess, panel propio de Slack, OBS personalizado) — pero comercializar lo replicado casi siempre trae problema legal, y las condiciones de uso del producto analizado se aplican igual.
- **Contra el «muerte del SaaS»**: al pagar un SaaS se paga también mantenimiento, integraciones, soporte, confianza e historial compartido (el iceberg); lo que sí cambia es el coste de explorar y construir alternativas. El proveedor debe responder: ¿qué valor añadido sostiene la elección?

## Relacionado

- Protocolo MCP ya cubierto en la wiki (estándar de Anthropic de 2024) — REA es un caso de uso agéntico del mismo enchufe.
- Ejemplos comunitarios citados: Selin Odier (réplicas tipo Mario/Minecraft/Photoshop), Pirate Nation (los «*Craft»: PhotoCraft, VectorCraft, FilmCraft…) y reconstrucción inspirada en TradingView.
- Tensión temática con [[futuro-programacion]]: agentes que no solo escriben código sino que investigan software existente.
