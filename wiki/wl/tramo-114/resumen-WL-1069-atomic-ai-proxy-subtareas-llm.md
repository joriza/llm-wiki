# WL-1069 — Atomic AI Tutorial Completo: potencia tus modelos de IA con subtareas (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/iCokaxKK8_I/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-30-atomic-ai-tutorial-completo-potencia-tus-modelos-de-ia-con-subtareas.md (YouTube iCokaxKK8_I, canal Nichonauta, 2026-08-30, ES con subs automáticos, 12:03).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — proxy local que compensa modelos pequeños con descomposición de tareas; encaja con la línea de la wiki sobre llama.cpp, modelos 2B–4B cuantizados y Open Code.

## Qué es

Tutorial de **Atomic AI** (github.com/nichonauta/atomicai): un proxy en Python que se interpone entre cliente y proveedor del LLM. Cada solicitud del cliente se descompone recursivamente en **subtareas atómicas no divisibles**, se ejecutan en orden y se sintetiza la respuesta final. La idea central: en modelos locales pequeños, **intercambiar memoria por procesamiento** — los tokens de razonamiento son "gratis" y rápidos, así se suple la falta de habilidad de un modelo de 2B.

## Conceptos clave

- **Contexto del canal**: serie con modelos 2B a 4 bits en llama.cpp, usados desde chat hasta desarrollo en Open Code con MCPs instalados. Diagnóstico: el cuello de botella de los modelos pequeños no es tanto la habilidad como el conocimiento (archivos tan pequeños no pueden saberlo todo); a 2B incluso la habilidad se resiente, mientras 4B+ ya no (el autor cita que un 3.5-4B supera a Llama 3 Mini High, que fue frontera cerrada).
- **Ventaja económica de memoria**: KV cache pasada a Q8 mantiene ~99% de calidad consumiendo la mitad de la ventana de contexto — por eso sobra el "presupuesto" para gastar tokens en descomposición.
- **Instalación y configuración**: clonar/descargar el repo, entorno virtual local (venv + dependencias en la carpeta, no global), archivo `.env` con URL del proveedor real (llama.cpp), API key y modelo (gemma-4-e-2b). Variable clave: **profundidad máxima de descomposición** (por defecto 3; el autor recomienda 1–2 en uso normal, porque 3+ genera demasiados tokens y latencia; y el modelo puede parar antes si considera una tarea ya atómica).
- **Integración transparente**: no es un MCP ni un skill ni un prompt — es un proveedor más. En Open Code se registra como proveedor personalizado (URL con `/v1` al final, puerto 8000) copiando la configuración del proveedor llama.cpp real, heredando entrada de texto+imagen y límite de contexto.
- **Matiz del autor**: la "cadena de razonamiento" visible es una cadena de razonamientos — cada subtarea individual tiene su propia cadena real del modelo; se gasta mucho, pero en modelos pequeños y locales eso es aceptable.

## Relacionado

- Par directo con la línea ia-local de la wiki (llama.cpp, Ollama, modelos cuantizados) y con agentes-de-codigo (Open Code, MCPs).
- Cruza con la estrategia general "compensar capacidad con más cómputo", par con técnicas de prompting agéntico documentadas en frontera-industria-ia.
