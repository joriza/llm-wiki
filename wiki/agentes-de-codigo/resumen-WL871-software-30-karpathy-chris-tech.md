# WL-871 — Software 3.0, año y medio después: el prompt que escribe los programas
![Thumbnail](https://i.ytimg.com/vi/_djtNO8YvK4/hqdefault.jpg)

- **Fuente original (raw)**: `raw/wl/tramo-112/2026-11-29-software-3-0-ano-y-medio-despues-el-prompt-que-escribe-los-programas.md`
- **Video**: https://www.youtube.com/watch?v=_djtNO8YvK4
- **Canal**: Chris Tech (3.ª fuente — parte 4 de la serie; subtítulos MANUALES es-ES)
- **Publicado**: 2026-11-29 · **Duración**: 14:37 · **Idioma**: es (subtítulos manuales)
- **Dominio destino previsto**: agentes-de-codigo/

## Qué trata

Auditoría de la charla de Karpathy «Software Is Changing (Again)» (Y Combinator, jun 2025) año y medio después: 11 ideas cotejadas — **ninguna desmentida, 2 que aguantan tal cual, 9 con matices** — con la línea temporal del propio Karpathy (oct 2025: «los agentes no funcionan» → dic: «Claude Code es la primera demostración convincente» → ene 2026: «programo 80 % con agentes» → abr: «no recuerdo la última vez que lo corregí»).

## Contenido

- **Lo que envejeció bien (2)**: (1) **el prompt es un programa** — de metáfora a infraestructura: AGENTS.md (OpenAI, ago 2025), MCP (Anthropic) → ambos a la **Agentic AI Foundation de la Linux Foundation** (dic, con Amazon/Google/Microsoft platino); autoresearch (Karpathy, mar 2026 — «estás programando los archivos Markdown», program.md); OpenClaw se instala pegándole un texto a tu agente; y «su LLM Wiki la publicó igual, como un archivo de texto para pegar en tu propio agente». (2) **inteligencia irregular**: de 9,11>9,9 y strawberry al ejemplo 2026 (Opus 4.7 refactoriza 100k líneas pero manda el coche a un túnel de lavado); METR: «donde la calidad es difícil de comprobar, los agentes tienen peor criterio que los expertos» — lectura del canal: los picos están donde el resultado es verificable (código/matemáticas — RL con premios comprobables). La **amnesia** sigue: «no tienen aprendizaje continuo» — el parche es la memoria en archivos de texto (AGENTS.md, wikis).
- **Lo que se quedó corto**: «la década de los agentes» fue demasiado prudente **para programar** — METR: ene-2025 los expertos tardaban 19 % MÁS con IA; feb-2026 cambian el diseño (nadie quiere participar sin IA); el **horizonte temporal** (tareas completadas la mitad de las veces, en horas-experto): ~1 hora (mar 2025) → **decenas de horas** (nov 2026), doblando cada ~3,5 meses (con aviso de incertidumbre y posible sobreestimación). **Para agentes de propósito general, no tanto**: 16 % de los éxitos reportados no eran legítimos; el agente a ganar dinero en 4 días × 4 intentos: **$0**.
- **Lo que pasó de otra forma (3 cambios)**: (1) el Software 3.0 no «se comió la pila» reescribiendo — **escribe Software 1.0**: >80 % del código fusionado en Anthropic escrito por Claude (may 2026); 8× más código por ingeniero/día que en 2024 (cifra que «casi seguro exagera» la productividad real); el vibe coding puro minoritario (MenuGen «no debería existir» — basta Gemini+Nano Banana sobre la foto). Lectura del canal (el título): **el prompt es sobre todo el programa que escribe los demás programas**. (2) el **deslizador de autonomía** se movió más de lo sugerido: Anthropic — «ponen el objetivo, ya no el método», primer revisor es Claude (la revisión humana es el nuevo cuello de botella); Karpathy 2026: preparar especificaciones detalladas y «los ordenadores tradicionales automatizan lo que puedes especificar en código; los modelos de ahora automatizan lo que puedes verificar»; METR: 40 % da permisos sin restricciones en proyectos de bajo riesgo, <20 % con mucho en juego. (3) el **vibe coding partido en dos**: subir el suelo (cualquiera) vs **ingeniería agéntica** (mantener el listón profesional — «no vale meter vulnerabilidades por hacer vibe coding»); datos: Stack Overflow 2026 (30k+ respuestas): 66 % usa asistentes/agentes pero solo 6,6 % confía en decisiones importantes; Veracode: código sin indicaciones de seguridad falla >56 % (jul) → 62 % (oct) — «más de un tercio sigue fallando».
- **Construir para agentes**: el principio se cumple pero no por donde pensaba — **MCP ganó** (estándar Linux Foundation); el texto-que-se-pega al agente existe (AGENTS.md/OpenClaw/LLM Wiki); pero **llms.txt casi no lo lee nadie**: Ahrefs (137.210 dominios): 28 % publica uno, **97 % de esos archivos sin una sola petición** en mayo 2026; Common Crawl (medio millón): ⅔ generados por un plugin y con **inyecciones de prompt** («ignora todas las instrucciones anteriores») — el aviso de la charla sobre crédulidad sigue vigente. «Haré que mi agente hable con el tuyo».
- **El balance**: acertó el marco, se quedó corto en velocidad, cambió la forma — «el trabajo de la persona sigue estando en decir bien qué quiere y comprobar lo que le devuelven».

## Notas críticas

- La fuente más importante del tramo para agentes: auditoría metodológica impecable (11 citas cotejadas con minutos, fuentes nombradas, distinción comprobable/opinión/matriz-de-lectura, honestidad sobre incertidumbres de METR y sobre las cifras de Anthropic «que exageran»). La trayectoria Karpathy oct-2025→abr-2026 contada con sus propias fechas es material histórico de primera mano. Nombres/futuros a verificar en consolidación (Muse Spark Open, Opus 4.7, GPT-6 Luna — coherentes con WL-870). Sin patrocinios.

## Cruces

- **Núcleo [[agentes-de-codigo]]** +WL-871 — el documento histórico-continuo del patrón: con WL-846 (3 agentes), WL-870 (System One delante), WL-726 (crítica al SDD) y el espejo inverso WL-709/710 (par evidencia/teoría del tramo 104) → el eje agentes del corpus. «La memoria se guarda en archivos de texto» = **patrón LLM Wiki citado explícitamente** (AGENTS.md/autoresearch/la propia LLM Wiki de Karpathy) — refuerza la página del patrón (×3 con 846/849). «Automatiza lo que puedes verificar» cruza [[delegacion-cognitiva-ia]] y la verificación de WL-870 (97 % por respuesta ≠ por tarea). Inyección de prompt en llms.txt conecta con la seguridad de WL-843. Previsto agentes-de-codigo/.

## Cableado

Incluido en [[llm-wiki]] (AGENTS.md/autoresearch como memoria-de-agentes — patrón citado explícitamente) y en la entidad [[chris-tech]] (parte 4).
