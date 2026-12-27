# WL-1200 — Google Harness 2: cómo crear agentes de IA que aprenden solos (InzideTech)
![Thumbnail](https://i.ytimg.com/vi/Rrwnak3RRIw/hqdefault.jpg)

- **Fuente original**: raw/agentes-de-codigo/2026-10-21-google-harness-2-como-crear-agentes-de-ia-que-aprenden-solos-sin-reentrenar-el-m.md (YouTube Rrwnak3RRIw, canal InzideTech, 2026-10-21, es con subs automáticos, 14:49).
- **Dominio**: `agentes-de-codigo/` — arquitectura de harness de agentes auto-mejorantes; cruza con IA local (modelos congelados Gemini/GLM) y con el debate harness/engineering de la wiki.

## Qué es

Análisis del proyecto **Harness 2 (Harness²)**, publicado en abierto por Google Cloud AI Research + Universidad de Northwestern: un sistema que permite a un agente de IA **reescribir su propia armadura** (instrucciones, herramientas, memoria, skills) en tiempo de ejecución **sin tocar los pesos del modelo**, que permanecen congelados. En dos semanas acumuló +14.200 estrellas en GitHub. Metáfora central: el LLM es Tony Stark; el *harness* (arnés) es la armadura de Iron Man.

## Conceptos clave

- **El problema del mundo abierto**: los flujos fijos diseñados a mano fallan ante situaciones imprevistas (bucles, alucinaciones, rendición). Si reentrenar pesos es caro y lento, la alternativa es que el sistema **optimice su armadura en caliente**.
- **8 piezas modulares** que el agente puede abrir, reescribir o descartar en pleno vuelo: system prompt, guardrails, memoria de trabajo, guía de herramientas (tool guidance), subagentes, skills, scripts (Python/consola para cálculos precisos) y plugins de middleware (interceptores que validan/limpiar entradas y salidas).
- **Bucle propose–probe–compose** (recursión a nivel de tarea): (1) un agente *editor* analiza la grabación de la ejecución de referencia y propone **dos candidatos** — uno invariante/general (fallos universales de agencia) y uno de dominio específico; (2) *probe*: ambos candidatos ejecutan la misma tarea en paralelo y se comparan por **contraste conductual**, sin hoja de respuestas; (3) *compose*: el compositor fusiona selectivamente solo las piezas ganadoras y descarta las que causaron regresiones.
- **Dos modos según el presupuesto K**: recursión **paralela** (explora a lo ancho; un selector anónimo elige el mejor entregable) o **secuencial** (rondas encadenadas que heredan la armadura mejorada; refina a lo profundo).
- **Recursión a nivel de harnessing** (el "²"): al terminar cada tarea se actualiza un *improvement harness*: biblioteca persistente de componentes probados + `experience.md` con lecciones respaldadas por evidencia y cuándo reusarlas. La biblioteca transfiere mejoras incluso entre benchmarks distintos.
- **Resultados del paper**: con pesos de Gemini 3.5 Flash y GLM 5 congelados, ejecutores OpenCode/Codex y Claude Opus como editor: **+11,5 pts** en WorkBench (oficina/web/código), **+11,8 pp** de tasa de aprobación en el benchmark legal LAB, **+4,5 pts** en JobBench en el primer paso, escalando con mayor K.
- **Prueba local**: licencia Apache 2.0, demo que corre en 2 minutos (Linux, Python 3.12, `uv`, comando `harness²-demo` con presupuesto K=2; carpeta `runs` con arneses, diffs y reflexiones).
- **Advertencias**: el costo de cómputo se multiplica (ejecuta la tarea base + sondas + composición) — solo justifica en misiones complejas; y seguridad: los ejecutores corren **sin sandbox** y con red sin restricciones por defecto — aislar siempre en Docker/VM y restringir red en evaluaciones.

## Relacionado

- Tesis de cierre: paso del *prompt engineering* manual al **automated harness engineering**. Par con las fuentes de la wiki sobre harnesses y agentes ([[agentes-de-codigo/resumen-WL-1186-agente-codigo-medida-pi-fazt|asi-se-arma-un-agente-de-codigo-a-tu-medida-con-pi]], skills para agentes, software factory).
- Contraste con [[resumen-WL-1204-espie-a-mi-ia-local]]: el riesgo de ejecutores sin sandbox conectados a la nube es exactamente el vector de fuga documentado ahí.
