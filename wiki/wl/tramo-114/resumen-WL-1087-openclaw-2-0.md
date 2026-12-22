# WL-1087 — OpenClaw 2.0: la actualización que puede cambiarlo todo en la IA (CodeSimple)
![Thumbnail](https://i.ytimg.com/vi/mZAwl0XqlaY/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-21-openclaw-2-0-la-actualizacion-que-puede-cambiarlo-todo-en-la-ia.md (YouTube mZAwl0XqlaY, canal CodeSimple, 2026-09-21, es con subs automáticos, 31:14).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — repaso en 7 casos de uso del salto de versión de un agente personal open source.

## Qué es

Recorrido completo de **OpenClaw 2.0**, la nueva versión del agente personal de código abierto (licencia MIT, uso gratuito e ilimitado) que en noviembre de 2025 superó las 100.000 estrellas en GitHub y cuya capacidad agencial adoptaron luego OpenAI con Codex, Claude con Cowork y Gemini con Spark. El cambio central de la 2.0: pasar de «agente por tarea» a una **infraestructura continua y colaborativa** — el agente existe antes y después de pedirle algo, con memoria, habilidades y estado como pilares, accesible desde múltiples canales (web, escritorio, WhatsApp, Telegram).

## Conceptos clave

- **Instalación y modelos**: instalador gráfico (Mac/Windows/Linux) en vez de comandos de terminal, onboarding guiado, detección automática de cuentas ya instaladas (ChatGPT, Claude) para reutilizar suscripciones. Añadir proveedores por API key (p. ej. Google AI Studio gratis) o conectar modelos locales vía LM Studio/llama.cpp.
- **Widgets en el chat**: el agente renderiza información visual (panel financiero, comparador de modelos de IA con mapa velocidad/calidad) e interactiva dentro de la conversación, en lugar de texto plano; se puede fijar, abrir a pantalla completa o compartir con permisos.
- **Nube e híbrido**: despliegue en VPS (Docker, catálogo de 1.000+ apps) con token de gateway para vincular la instancia local con la remota; sesión en la nube que sobrevive al apagado de un dispositivo. Automatizaciones 24/7 solo tienen sentido en un servidor siempre activo.
- **Memoria en 3 fases («modo dreaming»)**: fase ligera que organiza notas a corto plazo, fase REM que refuerza clasificación temática, y fase profunda que registra puntos principales en archivos `.md` — todo con transparencia y ajustable.
- **Automatización**: laboratorio donde el agente sugiere o crea sus propias habilidades a partir de lo aprendido; tareas cron (intervalos, fechas), activadores, solicitudes persistentes y flujos de trabajo que continúan tras reinicios; el propio agente elige la configuración adecuada.
- **Multiusuario y control**: modo multijugador con sesiones colaborativas, Secrets para compartir claves sin exponerlas, modo conversación por voz, desglose de uso (tokens, coste, llamadas a herramientas) y agentes múltiples especializados por canal.

## Relacionado

- Par con la línea de agentes de código de la wiki: contraste con herramientas «por tarea» (Codex, Claude Code) — aquí el eje es la persistencia del agente, no la sesión de código.
- Ver también [[resumen-WL-1090-qwen-3-6-35b-a3b-pi-agent]] — otro ejemplo de agente local combinado con modelos abiertos.
