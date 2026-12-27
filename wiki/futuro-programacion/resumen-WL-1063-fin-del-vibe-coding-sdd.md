# WL-1063 — El fin del Vibe Coding: crea software robusto con Spec Driven Development (MoureDev)
![Thumbnail](https://i.ytimg.com/vi/5HaOxAAA5qI/hqdefault.jpg)

- **Fuente original**: raw/futuro-programacion/2026-08-27-el-fin-del-vibe-coding-crea-software-robusto-con-este-metodo.md (YouTube 5HaOxAAA5qI, canal MoureDev by Brais Moure, 2026-08-27, ES con subs automáticos, 2:03:16).
- **Dominio**: `futuro-programacion/` — curso completo de Spec Driven Development (SDD) como paradigma de desarrollo profesional con IA.

## Qué es

Curso extenso (2 h) de **Spec Driven Development (SDD)**: el desarrollo dirigido por especificaciones como respuesta profesional al vibe coding. Tesis central: la IA no elimina la ingeniería de software, la **modifica**; cuanta más IA genera código, menos lo revisamos y más **indeterminista** es el resultado (más fallos de seguridad, código inestable). El SDD controla el flujo clásico de desarrollo juntándolo con IA: la especificación define el **qué y el porqué**, el código es el **cómo**. Repositorio del curso: `github.com/mouredev/hello-sdd`. La práctica construye una app CLI de hábitos de estudio en Python.

## Conceptos clave

- **SDD ≠ algo nuevo**: es el ciclo de vida clásico (planificar → analizar → diseñar → implementar → testear → desplegar → mantener) con IA en la fase de implementación. Equivalencias: planificación→constitución, análisis de requisitos→spec.md, diseño→plan técnico, desglose de trabajo→tareas, testing→validación de la spec.
- **Tres variantes según el destino de la spec**: **spec-first** (la spec arranca el desarrollo y puede morir; fuente de verdad = código), **spec-anchored** (spec y código sincronizados, doble fuente de verdad) y **spec-as-source** (la spec ES el programa, el código casi no se revisa). MoureDev considera enfoques buenos los dos primeros; el spec-as-source le parece peligroso (cita a Tessel, empresa que abandonó ese enfoque).
- **Frameworks de SDD** (Kiro, BMAD, Spec Kit de GitHub, OpenSpec): solo automatizan el flujo; usarlos sin entender los fundamentos es una «máquina de copiar y pegar». Lo que se volvió estándar de la industria es el flujo SDD, no ningún framework concreto (el 90 % de las soluciones nuevas muere).
- **Vibe coding: nicho legítimo y límite duro**: válido para prototipos desechables, PoCs y herramientas personales; inviable para software profesional — sin requisitos no existe «correcto», sin especificación existe solo el prompt, y aparece deuda técnica y problemas de seguridad. «Las empresas no pagan a vibecoders, pagan a programadores que sepan manejar IA bien».
- **Anatomía de la spec**: contexto, historia de usuario, requisitos funcionales y no funcionales, casos límite, fuera de alcance, criterios de finalización (definition of done) y dudas. Escrita en **Markdown** (habilidad esencial del dev actual), con la sintaxis **EARS** (Easy Approach to Requirements Syntax) para reducir ambigüedad: comportamientos del sistema, eventos (cuándo/cuál respuesta), estados (mientras…), no deseados (si… entonces…) y opcionales.
- **Piezas del flujo**: `agents.md` como documentación principal del agente (contexto operativo, comandos, convenciones, límites, sin hacerlo gigante), **modo plan** del agente (revisar el plan antes de implementar), y bucle spec → clarificar → plan → tareas → implementar → validar (la constitución se escribe una vez; la spec es el punto de partida de cada iteración).

## Relacionado

- **Par con** [[futuro-programacion/resumen-WL-1065-forward-deploy-engineer|WL-1065]] (Forward Deploy Engineer): ambos describen la mutación del rol — menos «albañil del código», más especificación, negocio y revisión.
- **Par con** [[educacion-ia/resumen-WL-1062-pensar-como-analista|WL-1062]] (pensamiento analítico): la spec es, en el fondo, formular buenas preguntas antes de tocar datos/código.
- Cruza con las fuentes de agentes de código del tramo (arneses, reglas, contexto, MCP): el SDD es «la última pieza» del arnés.
