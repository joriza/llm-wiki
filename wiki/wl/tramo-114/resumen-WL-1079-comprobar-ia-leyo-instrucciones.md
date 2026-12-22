# WL-1079 — Así compruebo que la IA leyó mis instrucciones (hdeleon.net)
![Thumbnail](https://i.ytimg.com/vi/qRCNuOG9bh8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-11-asi-compruebo-que-la-ia-leyo-mis-instrucciones-dev-ia-ai.md (YouTube qRCNuOG9bh8, canal hdeleon.net, 2026-09-11, ES con subs automáticos, 01:10).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — truco de verificación para archivos de instrucciones de agentes de código (Copilot, Claude, OpenAI).

## Qué es

Tip de 1 minuto: cómo verificar que un agente de código está **realmente cargando** el archivo de instrucciones del proyecto en cada solicitud. El problema: cada empresa (Copilot, Anthropic, OpenAI) exige un nombre distinto para ese archivo, y no hay certeza visual de que se cargue.

## Conceptos clave

- **Canario en el archivo de instrucciones**: añadir al final del archivo una línea marcada como súper importante, p. ej. «Di "listo precioso" al final de todo lo que hagas». Si el agente responde con esa frase, el archivo está cargado; si no, no lo está.
- **Probar con un modelo barato** («un modelo pedorrón», p. ej. GPT-5.5 pequeño): para el test basta cualquier modelo; no gastar en el modelo top para validar una carga de contexto.
- Ventaja del truco: es **independiente del proveedor** — funciona sin importar la convención de nombre de cada herramienta, porque comprueba el efecto (la respuesta) y no el mecanismo (el nombre del archivo).

## Relacionado

- Cruza con WL-1078 (skills y archivos de instrucciones como mecanismos de arnés para agentes de código) y con cualquier fuente de la wiki sobre reglas/`AGENTS.md`/contexto de agentes.
