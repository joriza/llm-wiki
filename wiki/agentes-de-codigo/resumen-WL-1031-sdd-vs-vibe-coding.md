# WL-1031 — Spec-Driven Development vs vibe coding: cuál usar y cuándo (Torti Code)
![Thumbnail](https://i.ytimg.com/vi/k83I32V0IFg/hqdefault.jpg)

- **Fuente original**: raw/agentes-de-codigo/2026-10-17-spec-driven-development-vs-vibe-coding-cual-usar-y-cuando.md (YouTube k83I32V0IFg, canal Torti Code, 2026-10-17, ES con subs automáticos, 16:25).
- **Dominio**: `agentes-de-codigo/` — metodología de trabajo con agentes de código: especificaciones antes del prompt, SDD vs. vibe coding.

## Qué es

Explicación práctica del **desarrollo guiado por especificaciones (SDD)** frente al *vibe coding* de Karpathy. Caso de apertura: pides «agregá olvidé mi contraseña» y el agente la hace en 4 minutos — pero el enlace no vence, sirve 10 veces, y si el correo no está registrado la página lo delata. Vera Code midió (2025, +100 modelos): cuando el código admite una forma segura y otra insegura, los modelos eligen la insegura el **45%** de las veces. Las reglas existían — en tu cabeza; el agente no lee cabezas.

## Conceptos clave

- **La especificación**: archivo corto en lenguaje normal, en el repositorio junto al código, revisado antes de que exista una línea y releído por el agente en cada etapa. Cierra las dos grietas del vibe coding: decisiones enterradas en el chat y ventana de contexto en blanco en cada sesión. Escribir requisitos es tan viejo como el software; lo nuevo es quién escribe el código.
- **Qué lleva una buena especificación**: historia de usuario; requisitos **numerados** (el enlace vence a los 30 minutos, sirve una sola vez, uno nuevo anula el anterior, la respuesta es idéntica exista o no el correo); por cada requisito al menos un escenario de aceptación **dado/cuando/entonces** observable (→ se convierte en prueba automática); qué queda **fuera** (sin SMS, sin Google); dudas marcadas como preguntas abiertas, no adivinadas (Spec Kit las etiqueta «necesita aclaración»). Y a propósito no dice el cómo: ni base de datos ni lenguaje — primero qué, después con qué.
- **Reglas de calidad**: cada requisito se comprueba con sí/no («rápida» es opinión; «responde en menos de un segundo» se mide). Metáfora conductor-sastre: Ramiro (tú) escribe la hoja; Emilio (el agente) corta rápido pero nunca vio al cliente — con una frase de pedido cosería lana gruesa para una boda en la playa a 30°.
- **Del documento al código**: especificación aprobada → **plan** (el patrón de papel: tabla de enlaces con vencimiento y marca de usado, hash del código del enlace, dos rutas) revisado antes de que exista código → **tareas** pequeñas y ordenadas con las pruebas primero (TDD: el agente las escribe desde los escenarios de aceptación, tú las lees contra la especificación — una prueba equivocada aprueba código equivocado) → implementación hasta que pasan → comparación final construcción/especificación. Spec Kit llama **Constitución** a las reglas generales del proyecto.
- **Cuando cambia un requisito**: se cambia primero en la especificación (30→15 minutos, nuevo requisito de aviso por correo) y todo baja en cadena: plan, tarea, prueba, código. Pedirlo solo por chat produce **deriva de la especificación** — dos verdades para el próximo agente. Birgitta Böckeler distingue tres niveles: especificación desechada por tarea (el común), especificación viva por funcionalidad (mapa del sistema, el nivel recomendado para sistemas mantenidos; Open Spec trabaja así), y regenerar el código desde la especificación (experimental).
- **Cuándo NO conviene**: cambios que caben en una frase y se comprueban de un vistazo (un color, un error de línea) — Böckeler convirtió un error pequeño en 4 historias con 16 criterios con Kiro; Colin Eberhardt gastó 2.500 líneas de Markdown y 3,5 h de revisión (8 min de agente + 15 min de revisión con su método habitual). Si aún no sabés qué querés, prototipo primero (vibe coding para lo desechable). Riesgo de fondo: volver al modelo en cascada — antídoto, especificaciones cortas por funcionalidad. Y los agentes se saltan instrucciones: las pruebas y tu lectura del código siguen siendo obligatorias.
- **Regla práctica**: escribí especificación cuando el cambio tiene **reglas que un agente adivinaría mal y que alguien va a mantener**. Escribí rápido; decidís vos qué significa «terminado» — y si vas a aprobar el plan del agente, tu criterio de diseño pesa más que nunca.

## Relacionado

- «Par con» agentes-de-codigo/: el eje central del dominio (TDD con agentes, revisión humana, contexto). Cruza con futuro-programacion (Karpathy, vibe coding) y educacion-ia (la especificación como documento pedagógico del proyecto).
