# WL-1058 — Build the Gemma Translator: No Internet Required (DroneBot Workshop)
![Thumbnail](https://i.ytimg.com/vi/tyELRiuEG40/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-23-build-the-gemma-translator-no-internet-required.md (YouTube tyELRiuEG40, canal DroneBot Workshop, 2026-08-23, es-US con subs automáticos, 27:02).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — traductor de voz autónomo con modelos locales en Raspberry Pi.

## Qué es

El autor reconstruye el **«Gemma Translator»** publicado por Google: un dispositivo con **Raspberry Pi 5 (8 GB)** + micrófono USB + altavoz que funciona como **traductor de voz a voz completamente autónomo**, sin internet tras la instalación inicial. El video cubre la arquitectura, la instalación paso a paso, los problemas encontrados y cómo añadir idiomas adicionales.

## Conceptos clave

- **Arquitectura de tres etapas, todo en la CPU de la Pi**: *speech-to-text* con **Moonshine** (familia de modelos ASR de Useful Sensors, diseñados para edge, un modelo entrenado por idioma), traducción con **Gemma 4 E2B** (2B de parámetros efectivos, ~2.6 GB, mismo linaje de investigación que Gemini) y *text-to-speech* con **Moonshine Voice** (motor neuronal, grafema→fonema por idioma, devuelve muestras de audio crudas).
- **Gemma como LLM de propósito general usado de traductor**: no es un modelo de traducción dedicado, sino un prompt fijo que exige responder con **JSON válido** («Eres un traductor de alto rendimiento… No devuelvas nada más»), servido por un servidor ligero (llama.cpp) local.
- **Pipeline completo**: captura (tecla Z, interfaz React) → HTTP al backend Python → Moonshine STT → prompt a Gemma → JSON → Moonshine Voice → reproducción en el front-end. Arranque en modo quiosco con Chromium a pantalla completa.
- **Limitaciones honestas**: latencia apreciable (la Pi no es potente y corre todo por CPU, sin GPU); requiere Pi 5 de 8 GB y microSD ≥32 GB; el proyecto de Google no especifica micrófono/altavoz compatibles (el autor construyó sin la carcasa 3D); bug en `setup.sh` (hashes inexistentes) que hay que corregir a mano; la UI está dimensionada para pantalla 480×320 y hay que forzar el factor de escala.
- **Idiomas**: trae 6 de fábrica (inglés, español, japonés, chino, coreano, árabe). El cuello de botella para ampliar es **Moonshine**, no Gemma: se pueden añadir 12 idiomas más, pero solo vietnamita y ucraniano funcionan como entrada; el resto, solo salida. Añadir uno implica editar tres matrices (menú en `translator_app.jsx`; voz y «oído» en `server.py`) y reconstruir; el primer uso de un idioma nuevo necesita internet para descargar el modelo y tiene latencia alta solo esa vez.

## Relacionado

- Par directo con fuentes de IA local en la wiki: modelos Gemma pequeños y cuantizados, llama.cpp, edge IA en Pi/ESP32.
- Contraste con [[ia-en-mcu]] y las fuentes de asistentes locales con ESP32: aquí toda la inferencia es en la Pi, sin nube.
