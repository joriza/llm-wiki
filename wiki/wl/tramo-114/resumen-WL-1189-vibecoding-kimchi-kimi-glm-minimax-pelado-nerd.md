# WL-1189 — Vibecoding con Kimi: usando Kimi, GLM y MiniMax (Pelado Nerd)
![Thumbnail](https://i.ytimg.com/vi/f2laroE5zgE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-29-vibecoding-con-kimchi-usando-kimi-glm-minimax.md (YouTube f2laroE5zgE, canal Pelado Nerd, 2026-09-29, ES con subs automáticos, 21:09).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — vibe coding con un harness multi-modelo de open source (Kimi K3, GLM 5.3, MiniMax, DeepSeek).

## Qué es

Demo de **vibe coding** desde la perspectiva de un sysadmin/SRE que "no sabía codear": usando **Kimchi**, un harness de código multi-modelo (Windows/Linux/Mac) que conecta con modelos open source de frontera hosteados por el proveedor — Kimi K3, **GLM 5.3**, MiniMax, DeepSeek — y un modo *multimodelo* que enruta automáticamente: modelo rápido y barato para planear, modelo más caro para codear. Tesis: hoy no hace falta ser experto programador para producir buen código, y esto cambió su relación con el código.

## Conceptos clave

- **Harness vs chat**: el harness trae las buenas prácticas, herramientas e instrucciones para codear (etapa de planificación antes de escribir código, terminal, navegador integrado); un chat genérico no. Modos de ejecución: preguntar en cada edición, solo planear, automático, y *YOLO* (todo sin preguntar) — él usa automático.
- **Tres demos en paralelo**: app de tareas en un solo HTML (2-3 min desde un prompt, con modo claro/oscuro sin pedirlo); dashboard dark que consume la API de GitHub Status; y bilingüismo (ES/EN) de su propia página web. Lección del final: el botón de idioma no funcionó porque no probó antes de mergear — **probar sigue siendo parte del trabajo**.
- **Memoria externa**: el harness crea un directorio `.kimchi/` por proyecto con plan, tareas y decisiones, porque los modelos no tienen memoria; guardar esa memoria en el repo es válido y seguro para que otro desarrollador continúe el trabajo.
- **Flujo git delegado**: commit, push, resolución de conflictos ("traé la última versión de main") y PR hechos por el agente; además un **Code Reviewer** externo de Kimchi conectado al repo que revisa el PR sin el contexto del autor — "como otra persona que viene de afuera" — y el agente puede chatear con ese reviewer y aplicar los cambios.
- **Costos**: la sesión de las tres demos: **~$2,07**; gasto del último mes ~$24. Créditos de prueba (~$50) y compatible incluso con OpenCode.

## Relacionado

- Par directo con WL-1186 (Fazt sobre Pi) mismo mes: dos videos en español sobre harness de agentes de código y su personalización/economía.
- Concepto transversal futuro-trabajo-programacion/: el SRE que delega el código ("ya ni abro los archivos") y trabaja en varios proyectos a la vez.
- Cruza con ia-uso-practica/: modelo open source de frontera como alternativa económica a Anthropic/OpenAI.
