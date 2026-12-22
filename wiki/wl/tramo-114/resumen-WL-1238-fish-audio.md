# WL-1238 — Fish Audio: la alternativa a ElevenLabs — clona tu voz + agentes de llamadas + MCP (Pablo Martínez)
![Thumbnail](https://i.ytimg.com/vi/1Lbb4yGZ9v4/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-20-fish-audio-la-alternativa-a-elevenlabs-clona-tu-voz-agentes-de-llamadas-mcp-con-.md (YouTube 1Lbb4yGZ9v4, canal Pablo Martínez, 2026-09-20, es con subs automáticos, 61:48).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-media-generativa/** — tutorial completo de una plataforma de voz generativa (clonación, TTS, agentes de voz).

## Qué es

Tutorial maratoniano (62 min) de **Fish Audio / Fish Studio**, plataforma «de 0 a 100» para voz con IA presentada como alternativa a ElevenLabs: clonación de voz, TTS con voces de biblioteca, diseño de voces por prompt, efectos de sonido, audio→texto, cambio de voz, avatares con sincronización labial y **agentes de voz que atienden llamadas** — más integración por **MCP** con Claude/ChatGPT.

## Conceptos clave

- **Modelos de negocio de la voz**: tres vías de clonación — *instantánea* (10 segundos de audio, la que usa el video), *diseño de voz* (descripción en texto → muestra de 15 s) y *profesional* (voz verificada de persona real, calidad estudio, con reparto de ingresos). Créditos gratuitos al registro (~8.000); consumo visible por operación (p. ej. ~68.000 créditos un avatar de 10 s, ~39 la generación vía MCP).
- **Velocidad como diferenciador observado**: el canal subraya tiempos casi instantáneos en cada herramienta — análisis de audio ~10 s, clones ~2 s, TTS en streaming en tiempo real, agente de llamadas conversando en vivo con transcripción simultánea. Genera 2 muestras por defecto para elegir.
- **Ecosistema creativo**: *estudio de historias* importa Word/PDF/TXT y los divide en capítulos y hablantes para audiolibros/podcasts multi-locutor (con emociones y suspiros marcados en la línea de tiempo); biblioteca de voces clasificadas y efectos de sonido generados por prompt (hasta 60 s, libres de derechos).
- **Agente de llamadas**: dashboard con métricas, bases de conocimiento (el ejemplo carga un protocolo de uso de IA de la empresa en PDF de 17 páginas), tools activables (búsqueda web), histórico de conversaciones y llamadas de prueba en tiempo real — el agente «Elías» rechaza correctamente subir balances financieros a ChatGPT según el protocolo.
- **Integración MCP**: conector personalizado en Claude (URL `https://api.fish.audio/mcp`, OAuth) que permite pedir desde el chat la generación de audio con una voz del workspace — el agente busca la voz («voz de Pablo»), autoriza y genera; el mismo patrón sirve para ChatGPT y clientes MCP.
- **Pipeline multimodal**: imagen→vídeo con modelos tercerizados (MiniMax, Seedance, Kling, Wan), sincronización labial desde foto+audio (avatar «one shot» en ~3 min), separación de audio por pistas (voz, batería, bajo, piano) y transcripción ASR con detección de hablantes (límites: 1 GB / 10 h).
- **Contexto editorial**: el autor ubica la herramienta en la «era de la voz» tras las eras del texto (ChatGPT 2022) y de la imagen — la voz realista como frontera actual del contenido generado (podcasts, audiolibros, narración de videos).

## Relacionado

- Par directo con la fuente posterior del backlog «700 mensajes con tu voz sin grabar ni uno — Fish Audio» (mismo producto, caso de uso de automatización) — consolidar juntas en ia-media-generativa.
- El módulo MCP es el mismo eje protocolario que los resúmenes de agentes del dominio agentes-de-codigo (conexión herramienta-LLM).
- Alternativa a ElevenLabs: al consolidar, contrastar con cualquier fuente de TTS/clonación previa de la wiki.
