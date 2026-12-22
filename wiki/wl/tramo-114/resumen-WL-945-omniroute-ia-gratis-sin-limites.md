# WL-945 — ¡Lo consiguió! Omniroute Regala la Mejor IA GRATIS y SIN Límites (Alejavi Rivera)
![Thumbnail](https://i.ytimg.com/vi/q1hFEja170A/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-27-lo-consiguio-omniroute-regala-la-mejor-ia-gratis-y-sin-limites.md (YouTube q1hFEja170A, canal Alejavi Rivera, 2026-08-27, es-ES con subs manuales, 36:04).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-uso-practico/** — router local open-source de modelos gratuitos para deslimitar herramientas (decisión final en consolidación).

## Qué es

Tutorial completo de **Omniroute**, plataforma **open-source (licencia MIT)** lanzada recientemente que actúa como puerta de entrada a IA gratuita: reclama ~**1,5 mil millones de tokens gratis mensuales** unificando un catálogo de **+300 proveedores** (API, autenticación OAuth, modelos locales). Se instala en 3 comandos (requiere Node.js), corre en local y expone un endpoint compatible con la API de OpenAI.

## Conceptos clave

- **Puntuación de 12 factores** para priorizar modelos (límite, latencia, etc.) y elegir automáticamente el mejor gratuito disponible.
- **Context Relay**: cuando el contexto de un modelo se acerca a su límite, genera un resumen y lo pasa al siguiente modelo para continuar la tarea — encadenamiento entre proveedores.
- **Optimización de prompts**: hasta 95% (89% de media) por iteración vía **RTK** (filtra salidas voluminosas de herramientas) y **Cavem** (reescribe prompts más cortos) — clave para estirar cuotas gratuitas.
- **Tipologías de proveedores**: (1) **sin autenticación** (9 proveedores; sin cuenta asociada, sin riesgo de baneo propio — ej. Mimo de Xiaomi, Nemotron de Nvidia, Hunyuan); (2) por login OAuth (ej. Google Antigravity/Gemini, Kiro AI con primer mes Pro gratis); (3) por clave API gratuita (OpenRouter, Groq, Nvidia NIM con GLM/DeepSeek/Nemotron gratis, Orca Router con DeepSeek V4 Pro gratuito, +120 proveedores con modelos gratis, 56 siempre gratuitos).
- **Combos**: combinaciones propias o preconfiguradas (`best free`, `DeepSeek free`, etc.) con estrategias de enrutamiento (prioridad, round-robin, ponderado); si un modelo falla o se agota, salta al siguiente de forma transparente, con trazabilidad y logs por petición (se ve qué modelo/proveedor atendió cada llamada).
- **Casos de uso demostrados**: deslimitar **Claude Code** apuntando su `settings.json` al endpoint local; conectar **Hermes Agent** como endpoint personalizado (encuentra +1.700 modelos); usarlo en **n8n** como credencial OpenAI-compatible para automatización; playground para testear y comparar prompts entre modelos.
- **Despliegue**: también en VPS/Docker (el autor lo corre en Hostinger) para disponibilidad 24/7 sin depender del PC; el cómputo sigue ocurriendo en los servidores de cada proveedor conectado (excepto si se conecta Ollama para modelos locales).

## Relacionado

- Par con WL-942: ambos documentan la disputa del ecosistema no occidental (proveedores chinos: DeepSeek, Zhipu, Qwen) contra plataformas consolidadas.
- Par con WL-943 (FreeToken vs llama.cpp): ambos evalúan capas intermediarias sobre IA; Omniroute resuelve el problema de límites de cuota, FreeToken el de velocidad local — con veredictos opuestos de utilidad real.
- Dominio [[self-hosting]]: instalable en VPS con Docker; dominio [[ia-local]] por la integración con Ollama.
- Cruza con las fuentes de la wiki sobre OpenRouter/proxies de IA gratuitos (ver consolidación).
