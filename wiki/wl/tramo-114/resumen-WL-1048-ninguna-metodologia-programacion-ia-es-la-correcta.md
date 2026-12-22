# WL-1048 — Ninguna metodología de programación con IA es la correcta (Eric Risco | Inteligencia Artificial)
![Thumbnail](https://i.ytimg.com/vi/gQJbQUQFMXc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-05-ninguna-metodologia-de-programacion-con-ia-es-la-correcta.md (YouTube gQJbQUQFMXc, canal Eric Risco | Inteligencia Artificial, 2026-11-05, es con subs automáticos, 24:09).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — comparativa de metodologías para gobernar agentes de código (SDD, ODD, FTD, ASTD) dentro de un meta-harness.

## Qué es

El autor (desarrollador profesional, creador del meta-harness "RSC Harness") repasa las metodologías de programación asistida por IA que se han puesto de moda — SDD, ODD (de Gentleman Programming), FTD y su propia ASTD — y llega a una conclusión explícita: **ninguna es "la correcta"**. Los modelos cambian cada pocos meses y el arnés (harness) que sirve hoy puede no encajar con el modelo de mañana; hay que aprender de los sistemas de otros y adaptar el propio. Su criterio personal: un agente debe poder llevar una plataforma de punta a punta durante 3-4 horas sin preguntar nada, pero registrar y escalar las decisiones de negocio/producto para no perder el control del proyecto.

## Conceptos clave

- **Modelo = caballo indomable; harness = arnés**: los agentes generan desde código excelente a código sin sentido; el harness (Claude Code, Codex, etc.) y encima el meta-harness (skills + hooks + memoria) los doman. Pero si mañana cambia el caballo, el arnés puede no servir.
- **SDD (Spec Driven Development)**: especificación → planificación → tareas → implementación TDD → verificación → ship. Problema observado en proyectos grandes: el agente asumía decisiones no especificadas (añadió doble OAuth y autenticadores no pedidos), duplicaba código y se perdía el objetivo. La verificación por tests es ambigua: "login seguro" significa cosas distintas para humano y agente. Veredicto: está pensada para humanos, no para agentes.
- **ODD (Organic Driven Development)**: autorización → exploración → resolver dudas con preguntas por cada decisión real de producto → clasificar cambio pequeño/sustancial → documentar antes de codificar → implementar tarea a tarea → cerrar con qué funciona/qué falló/qué sigue. Punto débil para el autor: la clasificación automática es crítica y un punto único de fallo.
- **FTD**: reacción a que SDD era demasiado pesado para cambios triviales (cambiar el color de un botón). Un solo documento con intención, alcance (qué entra y qué no), checklist con criterio demostrable por tarea, evidencia real y siguiente paso, con bucle de autocomprobación y evaluación de riesgo (el ejemplo del botón que arrastró al botón de registro).
- **ASTD (Agent Spec Driven Development)**: para tareas grandes end-to-end. La verificación deja de ser una fase separada y se mete dentro de la implementación de cada tarea (construye, comprueba, mide riesgo, revisa, corrige, verifica contra la spec). Todo lo que no debe decidir un agente va a una lista "revisar después": se registra, no se hace, y al cerrar se expone al humano. Si es bloqueante, salta a la siguiente tarea.
- **RSC Harness**: meta-harness instalable en proyectos nuevos con memoria (documentación en Markdown con decisiones registradas), skills reutilizables y conexión a herramientas (busca documentación, crea scripts o se conecta por MCP). La memoria de decisiones ahorra tokens: el agente consulta las decisiones de arquitectura registradas en vez de re-explorar todo el código.
- **Recomendación final**: si estás aprendiendo, quédate en ODD o FTD con tareas pequeñas para no perder el control; ASTD para experimentar con tareas end-to-end. Mañana, con modelos más potentes, quizá SDD vuelva a tener sentido.

## Relacionado

- Cruza con la wiki de agentes de código: workflows con specs, TDD con agentes, memoria de decisiones, meta-harnesses.
- El "ODD" de Gentleman Programming mencionado aquí es un acrónimo distinto del ODD de este proyecto (Outside-in Driven Development); útil como referencia de nomenclatura en consolidación.
