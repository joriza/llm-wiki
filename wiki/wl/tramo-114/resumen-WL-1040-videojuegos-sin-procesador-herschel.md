# WL-1040 — ¿Cómo funcionaban los videojuegos sin procesador? (Herschel González)
![Thumbnail](https://i.ytimg.com/vi/x1N0-uv-D_U/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-02-como-funcionaban-los-videojuegos-sin-procesador.md (YouTube x1N0-uv-D_U, canal Herschel González, 2026-11-02, ES con subs automáticos, 14:50).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — electrónica digital discreta y prehistoria de los arcades.

## Qué es

Explicación técnica de cómo **Pong** (1972) — y toda una generación de arcades — funcionaba sin CPU: las reglas del juego estaban cableadas directamente en la electrónica. Recorrido histórico desde Spacewar hasta la llegada del microprocesador, con la ingeniería de circuitos como protagonista.

## Conceptos clave

- **Antecedentes**: *Spacewar* (MIT, 1962) corría en software sobre una PDP-1 — demasiado cara para un bar. Nolan Bushnell y Ted Dabney lo llevaron a hardware dedicado en **Computer Space** (1971): sin microprocesador, pero demasiado difícil para el público casual. Lección: faltaba simplicidad.
- **Atari y Al Alcorn (1972)**: Bushnell funda Atari y encarga a Alcorn un juego de tenis bajo una historia ficticia (contrato inexistente de «General Electric») para motivar el ejercicio. Mejoras de Alcorn sobre la idea de Magnavox Odyssey: rebote variable según el punto de impacto de la paleta, sonido y puntuación.
- **Cómo se «dibuja» sin imagen almacenada**: en un CRT el haz recorre la pantalla línea por línea. **Contadores** — circuitos que cuentan pulsos y cambian de estado — se sincronizan con ese barrido; cuando la cuenta coincide con una posición, la electrónica genera señal visible. La línea central, las paletas y la pelota no son una imagen guardada: son señal de vídeo producida al vuelo.
- **Controles y física por hardware**: las perillas son potenciómetros cuya resistencia altera tiempos de señal → posición vertical de la paleta. La colisión se detecta cuando las señales de pelota y paleta coinciden; esa señal de contacto conmuta los circuitos de movimiento. Hasta la velocidad creciente tras varios intercambios era lógica de estados eléctricos.
- **Defectos convertidos en diseño**: las paletas no llegaban arriba por una limitación del circuito — Alcorn lo dejó así porque evita partidas interminables (crítico en una máquina de monedas). Los «pips» sonoros salieron de reutilizar frecuencias ya presentes en la electrónica, no de un sintetizador dedicado.
- **Éxito y límites del modelo cableado**: prototipo en Andy Capp's Tavern → depósito de monedas lleno, no avería. Pero cada juego nuevo exigía diseñar circuitos nuevos: en **Breakout**, Steve Wozniak redujo el prototipo a ~44 chips, aunque la versión de producción de Atari usó un diseño distinto por fabricabilidad.
- **La transición al microprocesador**: *Gun Fight* (Midway, 1975) re-implementa el Western Gun de Taito sobre un **Intel 8080**; *Space Invaders* (Taito, 1978, Nishikado) también en 8080. Las reglas pasan a ser instrucciones ejecutables → cambiar el juego sin rediseñar la electrónica. Ambos enfoques convivieron años, además de chips especializados que integraban funciones de juego.
- **Confirmación moderna**: el investigador Stephen Edwards (Columbia) reconstruyó el Pong original en lógica programable, documentando cómo coordinaban imagen, controles, colisiones y puntuación. Morada: los procesadores también son circuitos que operan y guardan estado — lo que cambió fue *cómo* aprovecharlos.

## Relacionado

- Par con otras historias de hardware de la wiki (token ring vs Ethernet, Maxtor, Zip drive): misma línea de «cómo funcionaba de verdad la tecnología previa a la dominante».
- Cruza con historia-informatica/: el paso «lógica cableada → programa» es el mismo salto conceptual que Logo/BASIC hicieron accesible a los usuarios.
