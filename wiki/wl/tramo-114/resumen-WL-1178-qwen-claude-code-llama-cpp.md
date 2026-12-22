# WL-1178 — Qwen en Claude Code: programación LOCAL con IA y llama.cpp (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/DRcknO84EZk/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-08-qwen-en-claude-code-programacion-local-con-ia-y-llama-cpp.md (YouTube DRcknO84EZk, canal Nichonauta, 2026-09-08, ES con subs automáticos, 15:52).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/**

## Qué es

Tutorial completo de **desarrollo agéntico 100% local**: el modelo **Qwen 3.5 4B** cuantizado corriendo en **llama.cpp** (llama-server) conectado como backend a **Claude Code CLI** en Windows, con uso de herramientas (MCP), visión multimodal y benchmark comparativo.

## Conceptos clave

- **El modelo**: Qwen 3.5 4B es la versión más reciente de ese tamaño (no hay 3.6/3.7/3.8 en 4B con pesos abiertos; las "faneadas" rinden peor — probadas en directo). **APACHE 2.0**, multimodal (entrada imagen+texto, salida texto), modelo **denso** (no MoE), cadena de razonamiento conmutable, **262.144 tokens de contexto expandibles hasta 1M**, ~2011 idiomas, **MTP (predicción multi-token)** integrada para generar más tokens/s.
- **Descarga**: cuantización **UD-Q4_K_XL** (2,99 GB) + `mmproj` bf16 para visión (676 MB) desde el repo de unsloth; total 3,41 GB.
- **Benchmark**: ~14 de puntuación, por encima de O3-mini / O3-mini-high (~10-13), los top de servicio privado de hace año y medio — y con más contexto, multimodalidad y razonamiento desactivable (O3 es razonador forzoso).
- **Configuración de llama-server** (`.bat`): contexto completo 262k con **KV cache cuantizada a 8 bits**, muestreo recomendado por Qwen/unsloth para evitar bucles infinitos, visión con mínimo 1024 tokens por imagen, todo en GPU. Consumo en ejecución: **10,7 GB de VRAM** (incluye KV cache completa + borrador MTP + visión). Velocidad medida: **~93 tokens/s** generando un juego de Snake en HTML5.
- **Conexión con Claude Code**: llama-server expone un **endpoint estilo Anthropic** (y OpenAI); basta con definir **variables de entorno** oficiales de Claude Code (URL + puerto + modelo) — "no es ningún truco, es algo oficial". Requiere Node.js y Git instalados.
- **Pruebas agénticas**: lectura de archivos, lectura de un manual pegado en un documento e implementación de sus pasos, **instalación del MCP Context7** guiada por el propio modelo, consultas al MCP (label flotante en Bootstrap con 2 llamadas a la herramienta), descripción de imágenes arrastradas a la terminal y navegación del sistema de archivos. **Nunca falló el uso de herramientas** en la sesión.
- **Tesis final**: la habilidad total depende del modelo + cuantización, pero también del **arnés** y de las herramientas conectadas (MCPs, skills): "el modelo por sí solo no sabe de todo, pero con los MCPs adecuados se lo potencia".

## Relacionado

- Núcleo del dominio `ia-local/`: continúa la serie de Nichonauta sobre Qwen y llama.cpp de la wiki (par con los resúmenes de Gemma/Spark comparativas de este mismo tramo).
- Cruza con `agentes-de-codigo/` (Claude Code con backend local) y con [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]] (mismo eje local-vs-nube, enfoque RAG vs agéntico).
