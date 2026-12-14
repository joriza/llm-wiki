# WL-806 — Build Fast and Smooth Web Apps from Feature Phone to Desktop (Google I/O '19)
![Thumbnail](https://i.ytimg.com/vi/w8P5HLxcIO4/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2019-05-09-build-fast-and-smooth-web-apps-from-feature-phone-to-desktop-google-i-o-19.md`
- **Video**: https://www.youtube.com/watch?v=w8P5HLxcIO4
- **Canal**: Chrome for Developers (1.ª fuente del canal; ponentes: Mariko Kosaka y equipo del «Proxx project» — Jake Archibald, Surma, Kenji Baheux)
- **Publicado**: 2019-05-09 · **Duración**: 39:05 · **Idioma**: en (subtítulos MANUALES)
- **Dominio destino previsto**: informatica/ (web performance)

## Qué trata

Charla de Google I/O 2019: el equipo del ecosistema web de Chrome construye **Proxx** (un Buscaminas de proximidad, proxx.app) que funciona igual de bien desde un **smart feature phone** (KaiOS, teclado T9) hasta desktop — y explica cada decisión de arquitectura y rendimiento.

## Contenido

- **El mercado que nadie mira**: 370 M de smart feature phones previstos 2019-2021 (Counterpoint Research); KaiOS es todo web (HTML/CSS/JS con un navegador moderno-ish + ecosistema de apps). Ejemplos reales en KaiOS: Google.com carga bien pero es «solo enlaces»; Squoosh (16 KB de first load) rompe el layout; Twitter Lite funciona idéntico. Historia personal de Mariko con las «garakei sites» japonesas.
- **Baseline acordada en equipo** (aprendizaje 1): misma experiencia núcleo en TODOS los dispositivos (una app, no tres), accesible por input y lectores de pantalla, TTI < 5 s en 3G lento, 60 fps en animaciones. Ese baseline decidía debates: «quiero doble tap para marcar» → «no: introduce delay de interacción» → descartado por diseño.
- **Arquitectura**: lógica de juego sin UI (escrita por Jake en un vuelo sin internet) + servicio de estado, **movidos a un Web Worker** para liberar el main thread (aprendizaje 2: «el worker es crucial para una app smooth»); comunicación vía **Comlink** (abstracción de postMessage — mejorada a v4 durante el proyecto); UI en **Preact** (la librería más chica que entraba en el presupuesto).
- **Carga inicial < 25 KB**: pre-render en build con **Puppeteer** (Chrome headless desde script: genera el HTML inicial y lo inyecta en index.html → sitio estático).
- **Gráficos**: la tabla DOM con CSS transforms resultó en un bug de repintado de Chrome (tocar un botón repintaba todo) — y separar en layers hunde la memoria. Solución: **2 Canvas** (fondo + grid) con requestAnimationFrame; canvas interno a 1/5 del tamaño real y estirado; **sprite animation generada en el cliente** según device pixel ratio y cacheada en IndexedDB (cero imágenes por el cable).
- **Accesibilidad**: Canvas invisible para el usuario pero con una tabla DOM de botones oculta detrás — focus, roles (tr→row, td→gridcell), tabindex roving (un solo botón tabbable + navegación con teclas de dirección), aria-labels por celda («column 9 of 16») — el juego funciona con VoiceOver.
- **La sorpresa de Android Go**: crashes en los teléfonos «upgrade» — causa: 4× más píxeles por pantalla que un feature phone. Solución pragmática (declarada «naive pero funciona»): detectar si el hardware aguanta WebGL; si no, render estático 2D.
- **Inputs múltiples**: mouse, teclado (F para marcar, flechas+enter), tap+toggle, D-pad con teclas numéricas (5 mueve, # toggla), guía de shortcuts en pantalla; debate pinch-zoom vs scroll nativo (ganó el nativo: implementar scroll propio «no será comparable de rápido»).
- **Proceso**: presupuesto de tamaño vigilado por CI — script que comenta en cada pull request cuánto creció cada archivo (aprendizaje 3: la primera interacción define la carga; mantenerla chica trae usuarios más rápido). Código abierto, PRs bienvenidos.

## Notas críticas

- Charla técnica de primer nivel con decisiones y contrapartidas explícitas (modelo ideal de «trade-offs declarados»); sin patrocinios (evento propio de Google). Sin garbiñeos relevantes; audio con [INAUDIBLE] puntuales sin pérdida de contenido.

## Cruces

- Cruza [[historia-software-corporativa]] (museo del web perf 2019: Squoosh, Comlink, Puppeteer, KaiOS), [[historia-de-la-tecnologia]]; hilo web performance (×1); espejo inverso del hilo «ya no escribo código» — la artesanía de rendimiento como oficio. Candidata para consolidación: «presupuesto de rendimiento y baseline» (×1).
