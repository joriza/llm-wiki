# WL-1177 — El cliente perdió todos sus datos por mi app de Python (y cómo evité que vuelva a pasar) (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/X2eMvB_qp7c/hqdefault.jpg)

- **Fuente original**: raw/python-practico/2026-09-08-el-cliente-perdio-todos-sus-datos-por-mi-app-de-python-y-como-evite-que-vuelva-a.md (YouTube X2eMvB_qp7c, canal Código Espinoza - Automatiza tu Vida, 2026-09-07, ES con subs automáticos, 08:55).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/**

## Qué es

Relato de un incidente real de producción y su post-mortem técnico: una app de ventas en Python + **SQLite** entregada a un cliente **perdió 11 meses de datos (3.800 registros)** un viernes a las 19:00 por un **corte de luz a mitad de una escritura**. El video reconstruye la cadena causal y presenta las cuatro medidas correctivas, con pruebas.

## Conceptos clave

- **Causa raíz (post-mortem)**: el corte llegó *adentro* de una operación — entre el INSERT y el commit — y la base completa vive en **un único archivo binario**: el sistema operativo lo dejó a mitad de escritura, con páginas viejas y nuevas mezcladas en el mismo bloque → imagen de disco deformada, `malformed` a nivel de bytes.
- **Tres decisiones de 30 segundos** (la tesis del video: no fue mala suerte, "la pérdida era matemáticamente cuestión de tiempo"):
  1. **Base junto al ejecutable** (patrón del 90% de tutoriales): cualquier reinstalación/actualización/movimiento de carpeta puede pisar los datos; los datos deben vivir donde vive la información, no el programa.
  2. **Sin transacciones explícitas y sin journal real**: el modo *rollback journal* clásico escribe directamente en el archivo principal y es más frágil ante cortes que el modo **WAL**; inserts sueltos sin agrupar dejan estados intermedios.
  3. **Cero respaldos**: una sola copia en la única máquina que se quedó sin luz.
- **Recuperación forense**: el comando **`.recover`** de SQLite no repara el archivo original; escanea el disco a bajo nivel, página por página, y reconstruye una base nueva con los fragmentos legibles. En la reproducción del caso se recuperó el **87%** de los registros; las ventas de los últimos 4 días se perdieron para siempre.
- **Las 4 medidas correctivas** (el código exacto que hoy va en todas sus apps):
  1. Ruta de datos en la carpeta del usuario (AppData en Windows, equivalente en Linux/Mac), separada del ejecutable.
  2. **Modo WAL + transacciones explícitas** (+ `synchronous=full` para confirmar en disco real, no solo caché): o se guarda la operación completa o nada — ya no existe el estado a medio camino.
  3. **Respaldo automático diario con rotación de 30 días**, sin depender de la memoria de nadie.
  4. **Botón de restaurar visible** para el cliente, no escondido en menús de desarrollador.
- **Disciplina de entrega**: "una app no está entregada hasta que la tiraste abajo a propósito" — **prueba del corte simulado**: matar el proceso a mitad de escritura; repetida 15 veces con distintos timings, la base siempre reabrió intacta (puede perderse la venta en curso, no la base entera).

## Relacionado

- Directamente aplicable a las apps de escritorio con SQLite de `python-practico/`; cruza con `self-hosting/` en la cultura del backup 3-2-1.
- Par narrativo con fuentes de post-mortem/ingeniería de confiabilidad de la wiki; contrasta con [[resumen-WL-1178-qwen-claude-code-llama-cpp]] (mismo autor-ecosistema Python, fase de desarrollo en lugar de producción).
