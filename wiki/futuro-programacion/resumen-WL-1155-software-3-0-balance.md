# WL-1155 — Software 3.0, año y medio después: el prompt que escribe los programas (Chris Tech)
![Thumbnail](https://i.ytimg.com/vi/_djtNO8YvK4/hqdefault.jpg)

- **Fuente original**: raw/futuro-programacion/2026-11-29-software-3-0-ano-y-medio-despues-el-prompt-que-escribe-los-programas.md (YouTube _djtNO8YvK4, canal Chris Tech, 2026-11-29, es-ES con subs manuales, 14:37).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto futuro-programacion/** (balance de la charla de Karpathy y evolución de los agentes de código; también agentes-de-codigo/).

## Qué es

Retroevaluación de la charla de Karpathy «Software Is Changing (Again)» (AI Startup School, junio 2025) año y medio después: de sus 11 ideas, **ninguna desmentida, solo 2 se sostienen tal cual y 9 con matices**. Qué acertó, qué se quedó corto y qué cambió de forma.

## Conceptos clave

- **Las tres eras del software**: 1.0 código escrito por personas; 2.0 pesos de red neuronal ajustados con datos; 3.0 modelos de lenguaje **programables con texto** — «tus prompts son los programas» (vivido por Karpathy en Autopilot de Tesla, donde las redes se comían el C++).
- **Lo que envejeció bien — el prompt como programa**: OpenAI publicó AGENTS.md (ago 2025), Anthropic tenía MCP; ambos pasaron en diciembre a la **Agentic AI Foundation** (Linux Foundation; Amazon, Google, Microsoft miembros platino). Karpathy al extremo con **autoresearch** (mar 2026): solo se edita `program.md` y el agente hace el resto — «estás programando los archivos Markdown».
- **Inteligencia irregular sigue**: 9,11 > 9,9 y «strawberry tiene 2 erres» (2025) → Opus 4.7 refactoriza 100k líneas y encuentra vulnerabilidades, pero no distingue un túnel de lavado de coches (2026). METR: donde la calidad es difícil de comprobar, los agentes tienen peor criterio que los expertos humanos; los picos están donde el resultado se puede verificar (código, matemáticas — RL con premios comprobables).
- **La amnesia (sin aprendizaje continuo) sigue**; el parche es la memoria en archivos de texto (AGENTS.md, wikis en Markdown).
- **Velocidad, donde se quedó corto**: octubre 2025 «los agentes no funcionan» (pódcast de Dwarkesh; para nanochat no le sirvieron) → diciembre «Claude Code es la primera demostración convincente» → enero 2026 pasa de 20 % a **80 % del código con agentes** en un mes. METR midió en 2025 que expertos tardaban +19 % con IA; en 2026 ya no pudo replicar el estudio (los programadores no querían trabajar sin IA). **Horizonte temporal** METR: de ~1 hora (mar 2025) a decenas de horas (informe 20-nov-2026), duplicándose cada ~3,5 meses — con la advertencia de que puede sobrestimar el mundo real.
- **El cambio de forma principal**: el Software 3.0 no sustituye programas con prompts; **escribe Software 1.0**. Anthropic: >80 % del código fusionado en mayo 2026 lo escribió Claude; 8x más código fusionado por ingeniero/día vs 2024 (cifra que la propia empresa admite que exagera). Vibe coding como vía minoritaria: MenuGen ya «no debería existir» (basta Gemini + Nano Banana sobre la foto de la carta).
- **La correa → encargo y revisión**: del deslizador de autonomía («trajes de Iron Man, no robots») a preparar especificaciones detalladas con el agente. Frase clave: «los ordenadores tradicionales automatizan lo que puedes especificar en código; los modelos de ahora automatizan lo que puedes verificar». Anthropic: el primer revisor del código es Claude; la revisión humana es el nuevo cuello de botella. METR: 40 % da permisos sin restricciones en proyectos de poco riesgo, <20 % cuando hay mucho en juego.
- **Vibe coding partido en dos**: sirve para «subir el suelo» (todo el mundo puede programar: Stack Overflow 2026, 66 % usa asistentes, solo 6,6 % confía para decisiones importantes); el trabajo profesional es **ingeniería agéntica** (mantener el listón). Seguridad estancada: Veracode, 56 % de código generado sin indicaciones de seguridad falla (jul), 62 % (oct). 
- **Construir para agentes**: MCP ganó (estándar Linux Foundation), pero **llms.txt casi no lo lee nadie** (Ahrefs: 28 % de 137.210 dominios lo publica; 97 % sin ni una petición en mayo 2026; 2/3 generados por plugin y algunos con inyección de prompt).

## Relacionado

- Complementa las fuentes de agentes-de-codigo y futuro-programacion de la wiki; cita explícitamente el patrón «LLM Wiki como archivo Markdown para pegar en tu agente» (par conceptual con esta misma wiki personal).
- Par con fuentes METR/horizonte temporal si existen en tramos previos (consolidación).
