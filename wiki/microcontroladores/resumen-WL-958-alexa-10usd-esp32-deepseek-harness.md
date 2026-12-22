# WL-958 — Crea tu Alexa por $10 USD con ESP32 y DeepSeek Harness (Programador Novato)
![Thumbnail](https://i.ytimg.com/vi/r6S6w5H6FSE/hqdefault.jpg)

- **Fuente original**: raw/microcontroladores/2026-09-04-crea-tu-alexa-por-10-usd-con-esp32-y-deepseek-harness.md (YouTube r6S6w5H6FSE, canal Programador Novato, 2026-09-03, español con subs automáticos, 23:19).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto microcontroladores/**.

## Qué es

Tutorial completo de un **asistente de voz casero por ~$10 USD**: un ESP32 con micrófono captura la orden, la envía por WiFi a una PC donde **Whisper** transcribe el audio y **DeepSeek Harness** (agente con LLM) interpreta la intención y devuelve JSON; el ESP32 ejecuta la acción física. Arquitectura IA + IoT + robótica replicable para robots, seguridad o talleres inteligentes.

## Arquitectura y componentes

- **Hardware** (~$5–7 USD total): ESP32, micrófono **KY-037** (~$1–2, hay que hablarle cerca y fuerte), sensor ultrasónico de distancia (nivel de agua de un tinaco), LED como foco, servomotor (válvula/puerta), pulsador tipo push-to-talk. El diagrama se arma en el simulador **Wokwi** (el KY-037 se simula con un tensiómetro).
- **Flujo**: pulsador → ESP32 graba ≤2 s de audio → POST a la PC (puerto 5000) → servidor Python con **Whisper** transcribe → prompt al Harness exige **«devuelve solamente JSON válido sin markdown»** con acciones (`abrir_válvula`, `cerrar_válvula`, `apagar_led`, `consultar_estado`; lista vacía si nada aplica) → respuesta vuelve al ESP32 por su IP.
- **Software**: Arduino IDE (URL de librerías ESP32 en preferencias + librería ESP32 Servo), Python **3.11 obligatorio** (venv por carpeta, no afecta otras versiones), Node.js para instalar DeepSeek Harness con un comando npm.

## Conceptos clave

- **Límites del ESP32 clásico**: solo puede grabar instrucciones de **≤2 segundos** por memoria; para más, un ESP32-**S3**. El ESP8266 directamente no alcanza. Con power bank el circuito queda portátil.
- **Configuración de red**: hardcoded WiFi + contraseña + IP IPv4 de la PC (obtenida con `ipconfig`); la IP del ESP32 se lee al resetear por el monitor serie.
- **Resultado demostrado**: «enciende la luz», «apaga la luz», «abre la válvula» (mueve el servo) y «¿qué tan lleno está el tinaco?» (28 cm ≈ 72% de agua, válvula abierta, LED apagado) funcionan de punta a punta.
- **Extensibilidad**: el mismo patrón sirve para robots, sistemas de asistencia o control de cualquier dispositivo; el prompt define el catálogo de acciones.

## Relacionado

- LLM como cerebro de hardware barato — complementario a la línea ia-local/microcontroladores de la wiki.
- [[resumen-WL-957-spark-x25-4b-vs-gemma-qwen]] — qué modelo pequeño conviene detrás de un harness: ahí Gemma 4 gana a Spark.
