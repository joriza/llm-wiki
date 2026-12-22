# WL-1110 — Hice la misma app en Python, Electron y Tauri: la más liviana no es la que todos dicen (Código Espinoza - Automatiza tu Vida)

![Thumbnail](https://i.ytimg.com/vi/vvCCnOivQhE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-12-hice-la-misma-app-en-python-electron-y-tauri-la-mas-liviana-no-es-la-que-todos-d.md (YouTube vvCCnOivQhE, canal Código Espinoza - Automatiza tu Vida, 2026-10-11, ES con subs automáticos, 04:17).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — comparativa empírica de stacks de apps de escritorio (medición, no opinión).

## Qué es

Benchmark casero y reproducible de la **misma app de punto de venta** (catálogo de 12 productos, buscador, carrito con IVA, cobro, resumen diario) construida tres veces: Python + Tkinter (153 líneas, un archivo), Electron y Tauri (misma UI HTML/JS de ~130 líneas; 14 líneas de JS vs 7 de Rust para abrir la ventana). Mismo flujo de ventas en las tres. Tesis: "dejé de opinar y lo medí" — y los resultados contradicen al consenso de internet.

## Resultados medidos

- **Peso en disco**: Python con PyInstaller 12,3 MB · Electron 125 MB (296 MB instalado, 24× Python) · Tauri 1,4 MB. La liviandad de Tauri tiene trampa: no trae navegador propio (WebView2 en Windows, WebKit en Linux) — como AppImage "todo incluido" pesa 80 MB; el navegador lo instaló el sistema.
- **RAM** (script que abre cada app 5 veces y suma procesos): Python **28 MB** (1 proceso) · Electron 221 MB (6 procesos: es un Chrome entero) · **Tauri 310 MB, el peor en esta prueba**. Matiz honesto: medido en Linux sin GPU, con render por software; con otro modo de dibujo baja a ~190 MB y en Windows usa otro motor. Lo que no cambia: en disco liviano, en memoria sigue siendo un navegador.
- **Arranque**: Electron 0,43 s · Python 0,63 s · Tauri 1,25 s (mismo castigo del render por software). Hallazgo práctico: el ejecutable único de PyInstaller descomprime a carpeta temporal en cada apertura; entregado como carpeta, Python abre en **0,37 s, el más rápido de los tres**.

## Conclusiones de uso

- **Python/Tkinter**: apps internas, puntos de venta y herramientas de oficina en PCs modestos — la más ahorradora de RAM por lejos, y cero curva si ya sabés Python.
- **Electron**: equipos web y necesidad de look idéntico en todos lados; se paga en disco y RAM.
- **Tauri**: instalador mínimo con cliente en Windows moderno; aprender algo de Rust y no creer en liviandad universal.

## Relacionado

- Mismo canal/autor que [[resumen-WL-999-stack-ia-programar-fazt]] — línea de contenido práctico en español sobre herramientas de desarrollo (nota: WL-999 es de Fazt; este es Código Espinoza, par temático de comparativas de stacks).
- Cruza con la discusión de la wiki sobre elegir tecnología por medición en contexto (hardware modesto, cliente final) vs hype.
