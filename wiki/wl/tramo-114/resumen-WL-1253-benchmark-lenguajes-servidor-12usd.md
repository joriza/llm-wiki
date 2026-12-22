# WL-1253 — Benchmark de lenguajes de programación: ¿cuál gana? (CodeSimple)
![Thumbnail](https://i.ytimg.com/vi/y3Fjr2LGW_w/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-17-benchmark-de-lenguajes-de-programacion-cual-gana.md (YouTube y3Fjr2LGW_w, canal CodeSimple, 2026-10-17, ES con subs automáticos, 17:58).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — rendimiento de sistemas y diseño de servidores (decisión en consolidación).

## Qué es

Relato del reto comunitario de CodeSimple: exprimir una mini red social en el servidor más barato posible (12 USD/mes, 1 vCPU compartida, 2 GB RAM, 50 GB disco). De un récord inicial de 14.000 usuarios concurrentes (Rust) se pasó a **64.000** con 28 propuestas en 13 lenguajes. Tesis: **ganó el diseño, no el lenguaje**.

## Conceptos clave

- **Reglas del examen**: SQLite obligatoria (prohibida BD en memoria/aparte), autenticación real por petición, escritura persistida antes de responder. Aprobación: 5 min sostenidos, p95 < 500 ms, p99 < 1 s, <1% errores. Las propuestas más rápidas saturaron incluso al generador de carga (4 máquinas extra).
- **Resultados** (usuarios concurrentes): Ruby 3.500 con Rails → 14.000 sin Rails (servidor en C, respuestas preformateadas desde SQLite). Erlang 15.000 (restringido a 1 núcleo). Python 2.150 → 22.000: un programador **midió** dónde se iba el tiempo, quitó capas intermedias del framework y duplicó. Go 22.000 (un solo trabajador de BD, guardado en grupo de 256). C# 32.000 (sin intermediarios, memoria reutilizable, 93% de CPU). Fortran 38.000 (¡por delante de Python, Go y C!). PHP de 750 → 40.000 con Swoole (servidor persistente, 250 líneas). Rust 43.000 con Axum; C 46.000 con io_uring y SQLite compilado a medida (39 MB, récord de memoria). Bun+TS 47.000 (lector HTTP propio en ~350 líneas). Zig 61.000. Final: **Rust y C++ empatan en 64.000**; gana Rust por latencia p99 (224 ms vs 910 ms) y medio CPU libre.
- **Los 5 trucos repetidos**: quitar Nginx y atender conexiones directo; preparar consultas una vez y reutilizar una única conexión; pedir a SQLite respuestas ya montadas; **guardado en grupo** (batching de escrituras); saltarse el framework y escribir servidor/gestión de memoria/bucle de eventos propios.
- **Advertencias**: el propio autor no aprobaría estas soluciones en producción (1.300-2.400 líneas, código inseguro en Rust, protocolo HTTP parcial, límites puestos a mano). El batching falla en grupo y una única conexión puede bloquear a todos. La técnica clean-room de copiar software con IA se discute en WL-1251.
- **Lección transferible**: antes de comprar más hardware, medir; el caso Python duplicó sin cambiar de lenguaje ni máquina. «Cuando el diseño es bueno, casi cualquier lenguaje corre; cuando es malo, ninguno te salva» (Fortran del 58 superó a Go y C).

## Relacionado

- WL-1250: otro eje lenguaje-vs-rendimiento (Águila/JIT vs Python vs Rust).
- WL-1251: si la IA escribe el código, el diseño y la medición siguen siendo la parte humana clave.
