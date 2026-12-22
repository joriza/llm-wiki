# WL-1096 — Compilar llama.cpp [Comparativa] ¿Vale la pena frente al precompilado? (Nichonauta)
![Thumbnail](https://i.ytimg.com/vi/R94y_vpg_UM/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-28-compilar-llama-cpp-comparativa-vale-la-pena-frente-al-precompilado.md (YouTube R94y_vpg_UM, canal Nichonauta, 2026-09-27, ES con subs automáticos, 08:53).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-local/** — motor local (llama.cpp) con compilación CUDA: según la regla del tramo, motor/hardware local → ia-local/.

## Qué es

Experimento con **agente de código (Codex CLI)** como ejecutor de la compilación de **llama.cpp** desde el repositorio oficial con backend **CUDA para RTX 3060 12 GB** (SM 86 / Ampere), y comparación honesta de tokens/s contra el binario **precompilado oficial** con parámetros idénticos de ejecución.

## Conceptos clave

- **Agente como operador**: en lugar de copiar comandos, se le pide a Codex «lista mi estructura, clona el repo oficial y compila para mi GPU». El agente detecta que faltan CMake y NVCC, instala el toolchain en una carpeta local (portátil, sin sudo), clona ggml-org/llama.cpp y configura el backend CPU + kernels CUDA SM86. El usuario vigila y aprueba los comandos con permisos — pedir a una IA no garantiza que lo haga bien.
- **Teoría vs. realidad**: compilar para tu hardware exacto *debería* ser más óptimo, pero «que aparente ser optimizado no significa que lo notes día a día». El build con kernels CUDA tarda mucho más que uno solo-CPU.
- **Benchmark pareado**: mismo modelo (Qwen 3.8 flash, parámetros idénticos corregidos respecto al video anterior), GPU igual → precompilado ~9.2 tok/s vs. compilado ~9.5 tok/s estable a los 1000+ tokens (la cifra inicial de ~14 tok/s era un artefacto de cálculo). Con el modelo tan grande, parte de los expertos caen en CPU/RAM.
- **Conclusión**: diferencias reales pero marginales (~5% optimista) — no justifican cambiar el flujo de trabajo ni reinstalar todo; salvo que el precompilado oficial estuviera mal optimizado, compilar uno mismo no rinde beneficios prácticos en este caso.

## Relacionado

- Continuación directa de la serie llama.cpp del canal (video previo de comparativa de tokens/s); ejes repetidos de la wiki en ia-local: llama.cpp, GPUs de consumo, límites de VRAM (offload parcial a CPU/RAM).
- Par metodológico con los benchmarks de agentes: usar un agente de código para tareas de sysadmin/compilación muestra el flujo «vigilar comandos con permisos» típico de agentes-de-codigo.
