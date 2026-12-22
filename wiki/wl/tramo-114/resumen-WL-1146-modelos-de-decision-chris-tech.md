# WL-1146 — Los modelos de IA que no escriben: así funcionan los modelos de decisión (Chris Tech)
![Thumbnail](https://i.ytimg.com/vi/Be1gj7aDU5w/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-18-los-modelos-de-ia-que-no-escriben-asi-funcionan-los-modelos-de-decision.md (YouTube Be1gj7aDU5w, canal Chris Tech, 2026-11-18, ES con subtítulos manuales, 14:00).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto frontera-industria-ia/** — nueva categoría de modelos de la industria (TypeSafe Jev, Google, Perplexity, Liquid); también usable en agentes-de-codigo.

## Qué es

Análisis de la **ola de «modelos de decisión»** (marcados «System One», por Kahneman): modelos que renuncian a generar texto — reciben preguntas cerradas (sí/no, opción múltiple, escala) y devuelven directamente probabilidades tipadas, en una sola pasada. Arranca con Jev de TypeSafe (15-sep-2026) y en dos meses copian Google (Gemini Decision 1), Perplexity (Decider, pesos abiertos Apache), Celeris, Fastino, HeyGen y Liquid. Tesis: Jev no inventó la técnica pero sí **el molde** — nombre, forma de API y vara de medir.

## Conceptos clave

- **Por qué**: los agentes toman muchísimas decisiones pequeñas (elegir herramienta, chequear políticas, enrutar consultas) y preguntárselo a un LLM es «pagar una redacción por cada monosílabo» — la salida se cobra ~5× la entrada y el formato libre obliga a parsear («Sí, claro, porque…»).
- **Receta interna (Perplexity)**: partir de un LLM preentrenado (Qwen 27B / 4B), añadir un token marcador con una **cabeza de decisión** (capa lineal que lee probabilidades del estado interno), atención **bidireccional** (cada token ve todo el texto) y preguntas **aisladas** entre sí para que una no contamine a la otra.
- **Economía**: la entrada común se procesa y comparte (Google: hasta 1.000 preguntas por llamada, latencia casi plana hasta 100, contextos de 16K tokens) y **la salida no se cobra** — no hay nada que generar. Precios citados: Google 10 ¢/M tokens entrada, Celeris 0,4 ¢, Jev 4,2 ¢.
- **Calibración**: la confianza debe significar acierto (80 % seguro ≈ 8/10) — sirve para fijar umbral: encima actúa el sistema solo, debajo escala a humano o modelo caro. Experimento independiente con ~18.500 correos: Jev 96 % sin ejemplos, 98,3 % con criterios; clasificador clásico entrenado con 14.800 correos: 98,4 % (empate). Franja dudosa 30–70 % = solo 4,6 % de correos a revisión humana, resto con 99,5 %.
- **Números con cautela**: casi todas las métricas las publica el vendedor; el único árbitro externo es el índice de Artificial Analysis (45 % pruebas privadas). Los LLM generales siguen acertando algo más (77–76 vs. 73), pero GPT-6 Luna cuesta $1.530/M tareas y >11 s/tarea vs. Drex Max: $102 y 275 ms.
- **Lección central**: un 97 % por respuesta suelto **no es un 97 % por tarea** — encadenar 15 decisiones sobre un documento deja el aprobado en 63 %. Más trampas: modelos «consistentes» que se absten mucho, y precio por token que engaña si cobran el documento entero por cada pregunta.
- **Límites**: no escriben ni resumen; opciones acotadas (2–255 en Google); sin lógica encadenada en una llamada. Encajan **delante**: Sistema 1 barato que decide lo fácil y escala lo difícil. Caso Google: −40 % de latencia en el enrutado de Gemini Notebook.

## Relacionado

- Par directo con [[resumen-WL-1145-gta-6-no-ia-todocode]] — dos mundos de IA (clásica de juegos vs. decisión tipada) frente al mito de la IA generativa como solución universal.
- Encaja con agentes-de-codigo (routers y clasificadores en pipelines de agentes) y con ia-uso-practico (umbral humano-en-el-lazo) — consolidación pendiente.
