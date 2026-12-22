# WL-1106 — Qwen 3.8B de 177B a TODA VELOCIDAD con solo 12 GB de VRAM (Cognix)
![Thumbnail](https://i.ytimg.com/vi/Iy7kst7JbVs/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-11-qwen-3-8b-de-177b-a-toda-velocidad-con-solo-12-gb-de-vram.md (YouTube Iy7kst7JbVs, canal Cognix, 2026-10-11, es (rioplatense) con subs automáticos, 20:58).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — motor de inferencia Strata, MoE fuera de la GPU y prefill como métrica decisiva.

## Qué es

Análisis del demo del canal: **Strata**, un motor de inferencia de dos semanas (MIT, ~9k estrellas, casi un solo desarrollador, gran parte del código coescrito con agentes de IA) que ejecuta **una única arquitectura**: Qwen3-Flash (MoE de ~125B de 177B nominales según el título del video; el modelo pesa 11,8 GB con la cuantización GSQ). Corre con 12 GB de VRAM + 64 GB de RAM: ~40 tok/s de decodificación y ~900 tok/s de prefill, **8× el prefill de llama.cpp en la misma placa**.

## Conceptos clave

- **Prefill > decodificación para agentes**: en el demo de un pedido automatizado, el agente recurrió al modelo 26 veces, leyendo ~34k tokens de prompt por cada ~1,7k de salida (20:1); el 62% del tiempo fue prefill. Con llama.cpp a 120 tok/s, esos 34k toman casi 5 minutos; Strata, 73 s. Métrica para elegir motor/modelo local para agentes: velocidad de prefill, no de escritura (con caché de prefijos, cada paso solo re-procesa lo nuevo).
- **Por qué es rápido (la «logística», no la matemática)**: el kernel de multiplicación de expertos (MMQ) es el mismo de llama.cpp. Strata optimiza los cruces por PCIe de los expertos residentes en RAM: (1) bloques de prefill de 6.144 tokens en vez de 512 (cada experto cruza una vez cada ~6k tokens); (2) un *runner* con DMA y anillo de 384 espacios que precarga los expertos de la capa N+1 mientras se calcula la N; (3) transmitir todos los expertos pasados ~1k tokens sin esperar al router; (4) kernels propios para atención dispersa (elige ~2.000 posiciones por consulta sin construir la máscara densa), indexador y MTP.
- **Decodificación con MoE en RAM**: 512 expertos por capa, 10 activados por token. Caché de expertos de ~2.860 lugares (12% de los 24.000) cubre ~2/3 de las consultas; los fallos se reparten en 3 vías paralelas dentro de la misma capa (caché GPU, PCIe, CPU calcula desde RAM fijada) — utilización de GPU de ~90% vs 33-50% de llama.cpp. MTP redacta 3 tokens por pasada con verificación exacta (~2,1 tokens/pasada útil).
- **Integración con llama.cpp**: llama-swap como proxy delante de ambos — pide el modelo por nombre y arranca el backend correspondiente (cambio ~34 s ida, ~15 s vuelta, apagado tras 10 min de inactividad). Clientes sin cambios.
- **Trampas**: sin batching (una solicitud a la vez, no sirve para multiusuario); fija ~40 GB de RAM que nadie más puede usar mientras corre; multi-GPU fijada limitada a 8 GB en Windows, ~1 GB en WSL — Linux es la plataforma adecuada; la salida no es reproducible byte a byte (redondeo GPU/CPU, ruido medido por el propio paper, menor que llama.cpp CPU-vs-GPU); el interruptor «experimental speed projection» no es velocidad sino control de rechazos (cambia 1 de cada 10 tokens principales, +15% de perplejidad en código).
- **Verificación independiente**: el autor portó las ideas de prefill a su fork de llama.cpp (bloques grandes, DMA anticipado, atención dispersa, MTP) y pasó de ~120 a ~620 tok/s — Strata sigue arriba (~900). Lección: es más fácil un kernel hiperóptimo para un modelo que un motor general; el futuro serán motores monomodelo que se integran al generalista en un ciclo perpetuo.
- **Veredicto**: Strata + Flash reemplaza a su MoE de 35B diario (la calidad de Flash ronda «Claude Opus 4,8» según su impresión); con 64 GB de RAM entra el modelo completo, con 32 GB la variante podada para código. Configuración recomendada: quedarse con llama.cpp para todo y pedir Flash por nombre cuando la tarea necesite más cerebro.

## Relacionado

- Par directo de WL-1104 (mismo canal y día): prefill, cuantización GSQ, caché KV y el debate de VRAM mínima.
- Dominio ia-local/ (motores de inferencia, MoE, llama.cpp, llama-swap).
