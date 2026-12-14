# Resumen: 🔥 DeepSeek Cambió las Reglas: ¡Así Funciona su Nuevo Creator Mode!
![Thumbnail](https://i.ytimg.com/vi/wVWr0LOTq0Q/hqdefault.jpg)

- **Fuente original**: [raw/agentes-de-codigo/2026-11-11-deepseek-cambio-las-reglas-asi-funciona-su-nuevo-creator-mode.md](../../raw/agentes-de-codigo/2026-11-11-deepseek-cambio-las-reglas-asi-funciona-su-nuevo-creator-mode.md) ([vídeo](https://www.youtube.com/watch?v=wVWr0LOTq0Q))
- **Canal**: Informática DP
- **Fecha**: 2026-11-11 (11:47, subtítulos automáticos es)
- **Tipo**: tutorial práctico: el Creator Mode del arnés de DeepSeek [ASR «DeepSeek Armes/Arnes» — la plataforma que la wiki documenta como [[deepseek-harness]]]: crear plugins y herramientas integradas con instrucciones en lenguaje natural, instalado sobre un proveedor personalizado y probado con dos demos

## Marca de sesgo

Tutorial de instalación y demo con entusiasmo de presentación oficial («cambió las reglas»), pero honesto en los tropiezos: muestra en pantalla su propio error de proveedor (API con créditos agotados) y el fallo visual del formateador que arregla con un prompt rápido. Las cifras de verificación (89 pruebas automáticas) son autoinformadas por el propio DeepSeek y se transmiten sin verificación independiente. Sin patrocinios detectados; CTA estándar de like/suscripción.

## Puntos clave

1. **Qué es el Creator Mode** [00:00-01:03]: incorporado de manera experimental en septiembre de 2026 y presentado oficialmente días antes del vídeo; forma parte del arnés de DeepSeek — plataforma de agentes gratuita y de código abierto — y permite crear herramientas y plugins propios con instrucciones en lenguaje natural, sin programarlos a mano. Aún en prueba pública.
2. **Instalación y proveedor personalizado** [01:03-03:28]: instalación desde la aplicación de escritorio (también posible por línea de comandos). Recurso de la plataforma open source: trabajar con cualquier proveedor y modelo, a diferencia de Claude Code o Codex, que «solamente nos dejan trabajar con sus modelos». Configuración completa de un proveedor custom (panel → añadir model provider): API Key generada en el proveedor «Command Code» [ASR — proveedor no identificado, verificar], base URL de su documentación (api.commandcode.ai [ASR]), protocolo OpenAI Chat Completions y elección del modelo DeepSeek 4.1 Flash [ASR — verificar versión].
3. **La diferencia con un agente tradicional** [03:28-04:53]: con Codex u «OpenAI Code» [ASR] se puede crear una aplicación completa desde un prompt; el Creator Mode va un paso más allá — crear la herramienta COMO PLUGIN INTEGRADO en el propio entorno: un generador de QR pedido como aplicación se ejecuta y ya está; pedido al modo creador, queda instalado dentro del arnés y reutilizable «sin tener que volver a generarlo desde cero». Formulación del canal: «estamos usando IA para ampliar las capacidades de la propia herramienta de IA». Reconoce que otros agentes también pueden desarrollar plugins — la novedad es que este modo está específicamente diseñado para facilitarlo dentro del arnés.
4. **Demo 1 — generador de códigos QR** [04:53-08:14]: prompt en inglés pidiendo una herramienta integrada en la interfaz: ingresar URL, personalizar colores y descargar el QR. El primer intento falla por elegir el modelo de un proveedor equivocado (créditos agotados); corregido, el proceso tarda «unos minutos» y produce todos los archivos: interfaz, lógica del generador, configuración del plugin e integración en el menú lateral — sin servicios externos ni dependencias adicionales en tiempo de ejecución («funciona completamente dentro del propio plugin»). DeepSeek informa 89 pruebas automáticas contra una implementación de referencia, todas satisfactorias [autoinformado]. Prueba real: QR de la URL del canal, cambio de color, descarga PNG. Persistencia comprobada: cerrar y reabrir la aplicación deja el plugin integrado y funcionando.
5. **Demo 2 — JSON toolkit** [08:14-10:53]: plugin para desarrolladores con cuatro funciones — formatear, validar estructura, detectar errores y visualizar los datos en árbol interactivo. Más rápido (~4 minutos) y con un detalle de arquitectura interesante: reutilizó la estructura del plugin anterior sin modificarlo ni afectarlo. Funcionalidades verificadas en pantalla: editor con orden automático e indentación de dos espacios, validación de sintaxis (implícita al pegar), minify en una línea, vista de árbol expandible con conteo de claves, copiar y limpiar. Todo local, JavaScript sin dependencias, sin backend y «sin consumir tokens de IA cada vez que lo usamos». Un fallo visual del formateador se corrige con un prompt rápido («un pequeño fix»). DeepSeek confirma el plugin instalado y activo aunque «no pudo ejecutar todas las comprobaciones automáticas» — el canal lo prueba a mano.
6. **Más allá de los plugins** [10:53-11:47]: el modo creador no sirve solo para crear plugins: permite agregar herramientas nuevas al agente, conectarlo con servicios externos vía MCP [ASR «AIM y P»], inspeccionar componentes internos y crear configuraciones personalizadas que cambian su forma de trabajar. La propuesta de fondo: construir un entorno de IA adaptado a las necesidades propias con lenguaje natural.

## Advertencias

- ASR con garbeos de nombres, normalizado solo aquí y con verificar pendiente: «DeepSeek Armes/Arnes» = DeepSeek Harness (la plataforma ya documentada en la wiki — coincide en «plataforma de agentes gratuita y de código abierto»); «Cloud Code» = Claude Code; «Command Code» y «api.commandcode.ai» = proveedor no identificado (contrastar con la descripción del vídeo); «DeepSeek 41 Flash» = versión del modelo a verificar; «AIM y P» = MCP; «OpenAI Code» = probablemente Codex.
- Las cifras de verificación (89 pruebas; «no pudo ejecutar todas las comprobaciones») son autoinformadas por la propia plataforma DeepSeek dentro de su salida — no verificación independiente.
- El vídeo no muestra límites ni fallos del modo más allá de los dos tropiezos menores narrados — la impresión de fluidez puede deberse al montaje.
- Cruces: [[deepseek-harness]] (página de entidad — esta fuente amplía la plataforma con su Creator Mode y su mecánica de plugins persistentes), [[resumen-nuevo-deepseek-harness-completamente-gratis-usando-gemma-4]] y [[resumen-deepseek-harness-conectar-modelos-locales-de-llama-cpp-para-programar-con-ia]] (las dos fuentes previas del arnés: setup local gratis con Gemma 4 vía Ollama e integración llama.cpp con presets), y [[resumen-deepseek-acaba-de-superar-a-claude-este-flujo-de-codigo-lo-cambia-todo]] (WL-23, mismo día y tramo: la otra pieza DeepSeek — el método superagente de orquestación en Claude Code).


## Ver también

- [[agentes-de-codigo]]
- [[deepseek-harness]]
- [[desarrollo-con-modelos-locales]]
- [[panorama-herramientas-open-source-ia]]
