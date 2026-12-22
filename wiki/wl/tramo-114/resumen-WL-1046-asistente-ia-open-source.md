# WL-1046 — Me hice mi propio asistente de IA (open source). Por qué y cómo (Gentleman Programming)
![Thumbnail](https://i.ytimg.com/vi/mXQEpPqhOqU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-04-me-hice-mi-propio-asistente-de-ia-open-source-por-que-y-como.md (YouTube mXQEpPqhOqU, canal Gentleman Programming, 2026-11-04, ES con subs manuales, 12:55).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-uso-practico/** — construcción de un asistente personal open source sobre un agente CLI existente (con eje self-hosting/).

## Qué es

Presentación de «Gentle Dot», un asistente de IA personal open source (licencia MIT, early preview) construido por el autor como capa propia sobre un agente ya existente: invocable a una tecla (Alt+Espacio), con memoria persistente (Engram) y control del Mac (pantalla, clics, teclado, voz). Demo incluida: buscar información en Google controlando la pantalla, y modo voz offline con un modelo local (Parsec), usando modelos open source (DeepSeek V4 Flash vía NaN) en lugar de Claude/Grok/Codex de pago.

## Conceptos clave

- **Arquitectura de 3 capas**: (1) *cara*: app de escritorio Tauri 2/Rust (atajos globales, helper nativo de pantalla y voz; misma UI en React para el navegador); (2) *cerebro*: daemon pequeño en Node que lanza el agente como proceso hijo, le pone identidad, lo reinicia si cae y traduce sus eventos a un protocolo WebSocket propio; (3) *agente*: el agente CLI del ecosistema en modo RPC (JSON por stdin/stdout), nunca visible — «white label».
- **White label, no fork**: no reescribe el agente; reutiliza el existente con otra cara e identidad. Sin sobreingeniería: «un agente ya existe, otra cara, no reinventé la rueda».
- **Seguridad fuera del agente** (decisión central): las reglas de control de pantalla viven en la app Rust, no en el prompt — si la regla vive dentro del agente, el agente puede saltársela. Incluye permiso de sesión temporario, botón de pánico (Alt+Shift+Esc), lista negra (gestores de contraseñas, ajustes de sistema), prohibición de controlarse a sí mismo, confirmación nativa de acciones riesgosas (enviar, pagar, borrar) y conectores solo vía un proxy MCP del daemon. Concesión honesta: los comandos de shell se chequean «best effort». Credenciales al keychain de macOS, nunca al chat ni a archivos; connectors.json firmado.
- **Gestión de contexto**: cada llamada al modelo lleva solo la última captura de pantalla (las anteriores quedan como línea de log); al crecer la conversación rota una sesión nueva con resumen — controla el coste de contexto que generan los flujos agénticos con capturas repetidas.
- **Motor aislado**: home propio (`~/.gentle-dot`) para no tocar el setup personal de agentes.
- **Desarrollo con ODD**: construido con su propio flujo agéntico — especificaciones con acceptance criteria, checks, decisiones y logs como «bitácora de capitán» que otro agente o persona puede leer para saber qué se hizo, qué no reintentar, y rutas/status de tareas.
- **Self-hosting en VPS**: el mismo daemon corre en un VPS (HostGator), sin control de pantalla, con shell sobre el contenedor. Seguridad del despliegue: solo HTTPS (el 4317 nunca expuesto; contenedor solo en loopback), doble candado (contraseña del web server + access key), separación de usuarios del sistema (daemon/root con capacidades mínimas, agente, conectores — el agente no puede leer la key porque el SO no lo deja), secretos cifrados AES-256-GCM con clave solo en el entorno del daemon, y PIN para acciones importantes que el asistente nunca ve. Despliegue reproducible en 6 pasos (subdominio, clone a /opt, .env con chmod 600, docker compose up, Apache/AutoSSL + htpasswd) y documentado en el README.

## Relacionado

- Uso directo del ecosistema de agentes CLI, modo RPC, MCP servers, subagentes y ODD — cruce natural con agentes-de-codigo/ y con la infraestructura de esta misma wiki (pi + Engram + ODD aparecen literalmente en el video).
- Par con WL-1045: la práctica del paradigma «yo dirijo, la IA ejecuta».
- Eje self-hosting/ (VPS, Docker, HTTPS, secretos) y de asistencia local con modelos open source (ia-local/).
