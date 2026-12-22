# WL-1005 — 700 mensajes con tu voz sin grabar ni uno: Fish Audio (Javier Amblar)
![Thumbnail](https://i.ytimg.com/vi/ZVs7kE-TOmg/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-26-700-mensajes-con-tu-voz-sin-grabar-ni-uno-fish-audio.md (YouTube ZVs7kE-TOmg, canal Javier Amblar: Estrategia · IA · Negocio, 2026-09-26, ES con subs automáticos, 19:34).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-uso-practico/** — flujo de trabajo con IA generativa de voz aplicado a negocio (mensajes personalizados masivos + asistente web).

## Qué es

Demo práctica de **Fish Audio** (plataforma de audio IA: texto a voz, clonación de voz, efectos de sonido, separación de audio, cambiador de voz) orquestada desde **Claude** como "cerebro", para resolver dos casos de negocio: 75–700+ mensajes de bienvenida personalizados con la voz del creador, y un asistente de voz interactivo para la web de un curso online.

## Conceptos clave

- **Arquitectura**: Claude actúa como agente (conector personalizado por URL hacia la API de Fish Audio, gratis hasta noviembre); Fish Audio genera el audio; el contenido (lista de alumnos + profesión) puede venir de un Excel. El usuario habla en vez de escribir para ahorrar tiempo.
- **Clonación de voz**: basta un archivo de 15 s (el autor usó ~60 s) grabado con emoción natural; se pueden etiquetar emociones por mensaje (el autor prefirió la versión sin emociones exageradas). Aviso explícito: solo clonar voces propias o con autorización legal.
- **Flujo**: prueba con 2 audios antes de generar los 75 (evita gastar créditos en un resultado rechazado); 75 archivos listos en ~30 s tras validar la voz.
- **Asistente web de voz a voz**: tres piezas — la voz clonada, la API de Fish Audio como canal y Claude como cerebro; scrapea la página del curso para responder precio y contenido en tiempo real. Salvaguarda: instrucción explícita de cortar la conversación si la pregunta no es del curso (no inventar). Nota legal (España/UE): avisar al usuario de que habla con una IA.
- **Tesis**: escala de la personalización — saludos a 5,000 clientes en media hora, 5,000 mensajes navideños en 15 minutos, con control de calidad imposible a mano.

## Relacionado

- Cruza con ia-media-generativa/ (TTS, clonación de voz) y con los flujos agente+API documentados en la wiki (conectores de Claude similar a otros tutorials de MCP/herramientas).
- Contraste útil con FAV-419 (RAG): misma filosofía agente + servicio especializado vía API.
