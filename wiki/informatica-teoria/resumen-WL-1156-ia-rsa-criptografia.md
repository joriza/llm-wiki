# WL-1156 — ¿La IA rompió RSA? Lo que sabemos y lo que no (Conciencia Artificial)
![Thumbnail](https://i.ytimg.com/vi/7q5Q2SVGZs0/hqdefault.jpg)

- **Fuente original**: raw/informatica-teoria/2026-11-30-la-ia-rompio-rsa-lo-que-sabemos-y-lo-que-no.md (YouTube 7q5Q2SVGZs0, canal Conciencia Artificial, 2026-11-29, es con subs automáticos, 12:16).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** (criptografía, P vs NP y complejidad; también critica-tecnologica/ por el análisis del rumor mediático).

## Qué es

Desmontaje del rumor de la semana del 23-29 de noviembre de 2026 («la IA rompió RSA»): qué es dato, qué es rumor, cómo funciona RSA y qué hacer si programas. Tras el origen real: **Scott Aaronson** (UT Austin) escribió en su blog que lo que viene es «un avance teórico que no pone en peligro inminente a ningún sistema en uso».

## Conceptos clave

- **Cronología del rumor**: lunes 23-nov — Anthropic y luego OpenAI publican pruebas matemáticas (hechas por Claude) de **VP contra VNP**, problema abierto desde 1979. El blog de Aaronson («los laboratorios tienen guardadas una o más bombas en criptografía») se viralizó sin la segunda mitad: que no sabía qué eran y no quería esparcir rumores. El 27 aclaró: «avance mayor en criptoanálisis teórico sin peligro inminente». El 29 se viralizó el sitio del **CIRC** (21 criptógrafos de primer nivel) leído como confesión; era solo un enlace compartido sin contexto — el grupo es independiente y su primera declaración seguía sin publicarse al grabarse el video.
- **RSA explicado con un licuado**: multiplicar dos primos es fácil; separar el producto (**factorizar**) es lentísimo. El producto tiene 617 cifras; con el mejor método conocido tomaría más que la edad del universo. Nadie ha demostrado que no exista atajo: RSA es una apuesta de ~50 años.
- **VP vs VNP ≠ romper nada**: es el «hermano menor» de P vs NP en el mundo de solo sumas y multiplicaciones; y va al revés — demuestra que en un problema el atajo **no existe** (romper un candado sería encontrarlo). P: resolubles rápido; NP: verificables rápido. La pregunta del millón de dólares: ¿todo lo verificable rápido es resoluble rápido? La mayoría cree que no.
- **Incluso demostrar P≠NP no salvaría RSA**: 1) solo probaría que existe al menos un problema sin atajo, sin decir si factorizar es uno; 2) los «cinco mundos» de **Impagliazzo (1995)**: algorítmica (todo tiene atajo), dos mundos con problemas difíciles no aptos para candados, minicripto (solo cifrado con llave compartida) y **criptomanía** (la isla en que creemos vivir, con candado de llave pública). Demostrar P≠NP solo tacha la primera.
- **Rumor vs dato**: no hay artículo, código ni demostración pública de factorización de 2048 bits; el récord público es un número de **896 bits** (septiembre, con ayuda de Claude y el método de siempre) — de 896 a 2048 la dificultad se dispara, no crece lineal. Bitcoin no usa RSA: firma con curvas elípticas, sin pruebas públicas de ruptura.
- **Lo que sí es real**: Claude + un investigador encontró (julio) una debilidad en un candado nuevo sin uso, en ~60 horas, tras 2 años de revisión humana → las IA ya hacen criptoanálisis de verdad; las pruebas de la semana las verificó un programa, ningún humano las revisó completas. Y la cuestión de quién se entera primero: lo que encuentren los laboratorios solo lo saben las empresas que los tienen.
- **Candado doble y agilidad criptográfica**: la computación cuántica grande abriría RSA (algoritmo de Shor); desde 2024 hay estándares de **criptografía postcuántica** de NIST, y según Cloudflare ~3 de cada 4 conexiones ya usan híbrido (dos candados en la misma puerta). Los nuevos son jóvenes: en 2022 un candidato (SIKE) cayó en minutos en una computadora común. Idea central: **agilidad criptográfica** — cambiar la cerradura sin tirar la puerta («ten listos el plan B y el plan C antes de que se rompa el plan A», Vinod Vaikuntanathan).
- **Para programadores**: inventario de dónde usas RSA/curvas elípticas; actualizar OpenSSL/OpenSSH/navegadores (el intercambio de llaves ya trae candado doble; los certificados aún no); comprobar con un comando; no clavar el algoritmo en el código; priorizar lo que debe seguir secreto en 10 años (riesgo de «guardar hoy para descifrar después»); no inventar criptografía propia ni comprar «a prueba de IA». **Señal pública**: los números de reto RSA — los «canarios de la mina» (Lance Fortnow); si cae uno de 1536 bits o más, esa es la alarma.

## Relacionado

- Par con fuentes de critica-tecnologica sobre rumores de IA amplificados por redes (teléfono descompuesto de la frase de Aaronson).
- Tema transversal candidato: P vs NP / límites de la computación.
