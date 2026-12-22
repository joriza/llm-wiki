# WL-1090 — Qwen 3.6 35B A3B en Pi Agent: más inteligente y rápido con MoE (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/MFf8WPXHESw/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-21-qwen-3-6-35b-a3b-en-pi-agent-mas-inteligente-y-rapido-con-moe.md (YouTube MFf8WPXHESw, canal Nichonauta, 2026-09-21, es con subs automáticos, 13:50).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — prueba de un MoE de 35B (3B activos) en llama.cpp + Pi Agent con GPU modesta de 12 GB.

## Qué es

Prueba de agentic coding en local con **Qwen 3.6 35B A3B** (mezcla de expertos, 3B de parámetros activos) corriendo en llama.cpp contra **Pi Agent**, sobre una RTX 3060 de 12 GB. El contraste es con el video anterior del canal: un fine-tuning ajeno (NeoForge, sobre Qwen 3.5 4B) que prometía mejoras agénticas pero que en la práctica rindió peor que el modelo oficial más grande.

## Conceptos clave

- **La tesis MoE**: con *mixture of experts* conviene cargar los expertos que no se usan a CPU/RAM y dejar en GPU solo lo que importa — el modelo completo no cabe en la GPU de 12 GB y aun así genera ~40 tok/s (más en código gracias a MTP, multi-token prediction), con ~28 GB de RAM totales mientras graba. La velocidad depende de los parámetros **activos** (3B), no del tamaño total (35B).
- **Setup reproducible**: script de llama-server + `presets.ini` con flags específicos por modelo y ajustes globales compartidos, para intercambiar modelos en tiempo de ejecución; el mmproj de visión se fuerza a CPU porque se usa de forma esporádica, liberando VRAM para generación de texto.
- **La prueba**: mismo prompt que con el modelo anterior — un gestor de contraseñas en HTML/CSS/JS con Bootstrap, tres archivos. Qwen 3.6 35B A3B lo resolvió one-shot a la primera, sin errores de herramientas, con código organizado (clases Bootstrap en CSS, cambios puntuales en style inline) y con contexto completo cargado.
- **Iteración**: cambio de estilo total a «hacker» (fondo negro/verde) bien manejado — el modelo detectó que el cambio era profundo y reescribió el archivo completo en vez de parchearlo; un fallo menor (texto gris poco legible) se corrigió en una iteración más.
- **Conclusión**: mejor el modelo oficial grande con MoE que fine-tunings de modelos pequeños; no llega al nivel de los frontier (Mistral, Astra, Fable), pero es funcional, rápido y estable en hardware modesto. Sugerencia del canal: añadir Playwright para que el agente pruebe su propio output.

## Relacionado

- Par con la serie de ia-local de la wiki (playlist llama.cpp del canal: «modelo grande en GPU pequeña», también para Gemma y Qwen) y con [[resumen-WL-1087-openclaw-2-0]] — modelos abiertos conectados a agentes locales.
