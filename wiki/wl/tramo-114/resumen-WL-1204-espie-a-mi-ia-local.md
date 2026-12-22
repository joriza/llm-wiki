# WL-1204 — Espié a mi IA local… y descubrí algo inesperado (Cognix)
![Thumbnail](https://i.ytimg.com/vi/WdOLEwGuEN8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-26-espie-a-mi-ia-local-y-descubri-algo-inesperado.md (YouTube WdOLEwGuEN8, canal Cognix, 2026-10-26, es (rioplatense) con subs automáticos, 15:52).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — auditoría empírica de privacidad de Ollama/LM Studio/Jan/llama.cpp; central en el dominio de IA local de la wiki.

## Qué es

Auditoría práctica de **qué escapa realmente de tu máquina** cuando usas "IA local": captura completa de paquetes en un Mac mini (16 GB, interfaz PCAP + tcpdump con proceso firmante + registrador de conexiones a 2 Hz) sobre **Ollama, LM Studio, Jan y llama.cpp**, con **cadenas canario** (contraseña y SSN falsos únicos) para rastrear dónde terminan los prompts. Contexto: respuesta verificadora a un video viral de 400k vistas que afirmaba lo mismo sin mostrar un solo paquete.

## Conceptos clave

- **Vocabulario de la trama**: *local* (el modelo corre en tu hardware) ≠ *sin conexión* (nada sale) ≠ *privado* (nadie más lo ve). Se puede ser local sin estar desconectado y desconectado sin ser privado.
- **Resultado central positivo**: durante el chat con modelos locales (Qwen 3.5 4B en Ollama, 8B en LM Studio y llama.cpp) **cero paquetes salientes** — la promesa del modelo se cumple. El problema es todo lo que la app hace *alrededor* del chat.
- **Telemetría silenciosa**: Ollama contacta ollama.com al arrancar (lista y recomendaciones de modelos cada 4 h, firmado con una clave generada en silencio en tu home); la app de escritorio verifica actualizaciones **cada hora**, con identificador de dispositivo en Mac, y no se puede apagar (issue abierto desde mayo 2024). LM Studio descargó ~170 MB apenas instalado, sin clics. Jan: actualizaciones + un modelo de embeddings de ~50 MB sin preguntar. **llama.cpp: cero conexiones** — el único sin nada que demostrar.
- **Filtro de intereses**: las búsquedas/descargas van por el proxy del propio proveedor (LM Studio → search.lmstudio.ai; Ollama → registro + Cloudflare) — el proveedor conoce tu IP y qué modelos te interesan; la documentación "offline" de LM Studio aún dice que va a Hugging Face.
- **La nube escondida**: los modelos *cloud* de Ollama se listan junto a los locales (`ollama list`, solo un guion en tamaño); un prompt canario a Gemma vía cloud fue directo a ollama.com. La configuración del autor ya apuntaba a un modelo cloud desde Open Code. Hasta el mensaje de error de un modelo retirado (GLM 5.1) te empuja al plan gratuito: "embudo de ventas en los errores".
- **La variable de entorno peligrosa**: `OLLAMA_HOST=0.0.0.0` expone el servidor a toda la red local **sin contraseña**, permite correr modelos en la nube **con tu cuenta** y el endpoint `api/me` devuelve nombre, correo y plan sin login; además **desactiva la verificación anti-DNS-rebinding** (403→200). Agravantes: firewall de Mac apagado por defecto; en Docker los puertos publicados se saltan UFW (usar 127.0.0.1 delante del puerto).
- **Prompts en disco**: los canarios aparecieron en dos sitios: el historial de la CLI de Ollama (`history`, texto plano, sin opción de apagarlo) y — peor — los **logs del servidor de LM Studio escriben el prompt completo palabra por palabra**, con permisos legibles por cualquier usuario. Spotlight no los indexa (carpetas ocultas). llama.cpp responde a cualquiera sin API key (riesgo DNS rebinding; mitigable en 10 s).
- **La escala del problema**: Sentinel Labs/Censys contaron **175.000 servidores Ollama abiertos a internet** en 130 países; Intruder: ~1/3 de 5.000 expuestos respondió sin autenticación; honeypot de Kaspersky: encontrado en 3 h, 113.000 pedidos en un mes, atacantes buscando cómputo gratis y claves. Caso emblemático: el robo en la consola cloud de Open Code (claves API expuestas, cargos de hasta ~1.700 USD) — la parte local nunca fue tocada; robaron la **capa de comodidad en la nube**.
- **Recomendaciones**: revisar `ollama list` e integraciones buscando "cloud"; cerrar sesión si no se usa; deshacer los 0.0.0.0 y usar Tailscale/proxy con contraseña; vaciar los logs de LM Studio; API key en llama-server; activar el firewall; usar **Lulu** (gratis) para vigilar conexiones. Salvedad metodológica: el contenido cifrado se infiere del código fuente; pruebas de minutos, una Mac. Corrección: la fuga de memoria de Ollama se parcheó en 0.17.1 (febrero), bug de root en Docker en 0.35; actual: 0.40.11.

## Relacionado

- Par directo con [[resumen-WL-1200-google-harness-2-agentes-que-aprenden-solos]]: ejecutores sin sandbox + red abierta = el mismo vector de riesgo.
- Cruza con self-hosting y agentes de código (Open Code) de la wiki; "promesas de folleto" como concepto revisable en la página de concepto de IA local.
