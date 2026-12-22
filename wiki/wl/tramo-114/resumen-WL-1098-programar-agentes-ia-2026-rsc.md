# WL-1098 — Así se programa con agentes de IA en 2026 (Eric Risco | Inteligencia Artificial)
![Thumbnail](https://i.ytimg.com/vi/wrhTDWv66kQ/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-06-asi-se-programa-con-agentes-de-ia-en-2026.md (YouTube wrhTDWv66kQ, canal Eric Risco | Inteligencia Artificial, 2026-10-06, ES con subs automáticos, 15:46).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — flujos de trabajo con agentes de código (Claude Code, Codex), memoria y documentación forzada.

## Qué es

Demo práctica del autor de **RSC**, su propio «metarnés»: una capa que se instala *por encima* del agente de código (Claude Code, Codex, OpenCode, Antigravity, Pi…) para dotarlo de **memoria estructurada persistente** entre proyectos y sesiones. El problema que ataca: al empezar un proyecto nuevo el agente no recuerda cómo se montó el anterior, lo que genera código duplicado, inconsistencias, repetición de setup de skills y riesgo de skills de terceros con código malicioso.

## Conceptos clave

- **Arnés vs. metarnés**: el agente de código (Claude Code, Codex…) es un arnés; RSC es una capa instalable sobre cualquiera de ellos, agnóstica del agente.
- **Documentación forzada (OKF — Open Knowledge Format, propuesta por Google)**: cada decisión, feature nueva y restricción se documenta automáticamente en cada interacción. Evita «ya lo tenemos hecho» duplicados y **ahorra tokens**: menos iteraciones por desinformación y menos re-exploración de la arquitectura en cada cambio.
- **AGENTS.md/CLAUDE.md mínimos**: esos ficheros viajan siempre en el contexto, así que deben contener lo mínimo indispensable; el detalle vive en la capa de documentación del metarnés.
- **Herramientas reutilizables («brazos» del arnés)**: en vez de regenerar un script de conexión a la base de datos en cada petición, se crea una vez, se documenta y el agente lo reutiliza — otro ahorro fuerte de tokens.
- **Constitución**: reglas que el agente nunca salta (ej. «nunca subir a main», siempre PR).
- **Greenfield y Brownfield**: el onboarding funciona tanto para proyectos vacíos como para legacy — la demo instala RSC sobre un minijuego de un hackathon de hace 9 años y luego genera con un comando la documentación completa (`02-docs`: arranque, arquitectura, gameplay, *known issues*).
- **Trabajo en equipo con autosync**: las carpetas `01-tools` y `02-docs` hacen commit+push+pull automáticos vía rama compartida (`rsc-knowledge`), de modo que todos los miembros tienen la documentación al día en <5 minutos.
- **Actualización en fleet**: se puede pedir a cualquier agente «busca todos los RSC instalados en mi ordenador y actualízalos», adaptándose a tendencias nuevas (SDD→FTD, skills tipo Superpowers, nuevas modas de prompting) sin rehacer cada proyecto.
- **Trabajo remoto**: control del arnés desde el móvil (`/remote-control`) sobre una máquina local (Mac mini) o un servidor propio (Hetzner), incluso por voz.

## Relacionado

- **Par con** la línea de agentes de código de la wiki (arneses, skills, SDD/FTD, AGENTS.md); contrasta con los flujos de skills de terceros por su enfoque de memoria propia.
- Cruza con [[resumen-WL-1097-patrones-api-senior]] en la preocupación común por la evolución de sistemas a largo plazo; complementa el concepto de MCP de [[resumen-WL-1100-odoo-ia-claude-mcp]] como otra capa de integración sobre el agente.
