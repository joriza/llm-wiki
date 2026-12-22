# WL-1203 — Los 7 lenguajes de programación más raros (LinuxChad)
![Thumbnail](https://i.ytimg.com/vi/ZlfY3tF3qBY/hqdefault.jpg)

- **Duplicado de**: [[resumen-WL155-los-7-lenguajes-de-programacion-mas-raros]] (mismo video, WL-155 — mismo YouTube ZlfY3tF3qBY).
- **Fuente original**: raw/informatica-teoria/2026-10-25-los-7-lenguajes-de-programacion-mas-raros.md (YouTube ZlfY3tF3qBY, canal LinuxChad, 2026-10-25, es con subs automáticos, 16:00).
- **Dominio**: `informatica-teoria/` — lenguajes esotéricos, Turing-completitud y filosofía del código como expresión; par con fuentes de historia de la informática de la wiki.

## Qué es

Recorrido por los **lenguajes de programación esotéricos** (esolangs): sus autores, historias de origen y la frontera conceptual que empujan cada vez más lejos — de programas que son recetas de cocina a programas que **no existen ni como archivos**.

## Conceptos clave

- **Chef** (David Morgan-Mar): los programas son recetas; ingredientes = variables, cuencos = pilas, ingredientes líquidos se imprimen como letras y los secos como números; los bucles se escriben con cualquier verbo; "para N personas" es la orden de imprimir. El Hello World oficial es un suflé (72 g alubias, 101 huevos, 111 tazas de aceite, 33 patatas — ASCII). El único programa comestible real: *Hello World Cake* de Mike Worth (2013), horneado y comido.
- **Rockstar** (Dylan Beatty, tras un tweet de Paul Stovel): programas que son letras de baladas de hard rock; los números se escriben contando letras por palabra ("Fire is ice" → 3; una frase que suena a canción triste codifica pi). Funciona, con ejecutables desde 2024. Familia meme: **LOLCODE** (HAI…KTHXBYE) y **ArnoldC** (cada frase es de Schwarzenegger; para devolver: "I'll be back"). Precursor: **Intercal** (Princeton, 1972).
- **Turing-completitud**: basta con almacenar datos, operar, condicionales y bucles para calcular lo que Python o C; todo lo demás es decoración. Epigrama de Alan Perlis: la "ciénaga de Turing", donde todo es posible pero nada interesante es fácil.
- **Shakespeare** (Hasselström & Åslund, KTH Estocolmo 2001, hechos en una madrugada): cada personaje es una variable, actos/escenas son saltos, los números se escriben con insultos y piropos (sustantivo bonito +1, feo −1, cada adjetivo ×2 → "-64" = H en ASCII). David Touretzky (galería de DeCSS) les propuso escribir DeCSS como obra para demostrar que código = expresión protegida; nunca lo hicieron ("muy larga y muy aburrida").
- **Lingua::Romana::Perligata** (Damian Conway, 2000): Perl en latín — el orden no manda, mandan los **casos**: acusativo = dato leído, dativo = destino, plural = lista; números romanos, cero = *nullum*, stderr = el oráculo. Primer programa: la criba de Eratóstenes. Mencionado también **Wenyan** (Lingdong Huang, CMU 2019): programar en chino clásico, hecho en 3–4 días de semana de exámenes; +20.000 estrellas en GitHub y un récord Guinness.
- **Piet** (Morgan-Mar, por Mondrian): el programa es una imagen; **la instrucción es el cambio de color**, y cada mancha vale su área. El programa de Richard Mitel que calcula π es literalmente un círculo que se mide a sí mismo. Historia: alguien fotografió un cuadro abstracto ajeno, lo ajustó a la paleta y **ejecutó**: era un bucle infinito — un artista pintó sin querer un programa funcional.
- **Whitespace** (Brady & Morris, 01-04-2003): solo entiende espacio, tabulador y salto de línea; todo lo demás es comentario. Números en binario con espacios y tabs. 400.000 visitas el día del lanzamiento en Slashdot. "Ideal para espías": el tutorial visible era un programa que calcula factoriales. Su autor dirige hoy **Idris** en St. Andrews.
- **Folders** (Daniel Temkin, 2015): el programa es una estructura de **carpetas vacías anidadas** — ni letras ni archivos; las letras van en "bits de carpetas" (con subcarpeta = 1, vacía = 0); el Hello World son 209 carpetas. Bromas serias que destapa: Windows dice que una carpeta pesa 0 bytes (NTFS guarda cada entrada en la MFT; en ext4 cada carpeta vacía ocupa 4 KB) y **git ignora carpetas vacías** — un programa en Folders subido a GitHub desaparece. Temkin publicó en 2025 un libro sobre esolangs en la editorial del MIT.
- **Coda — Malbolge**: diseñado para ser casi imposible ("círculo del infierno" de Dante); su primer Hello World requirió un algoritmo de búsqueda escrito en Lisp.

## Relacionado

- Eje transversal: código como expresión (DeCSS/Shakespeare) conecta con la historia del software y la libertad de expresión.
- Par con [[resumen-WL-1202-virtualdj-2026-del-chiste-al-lider-tecnico]]: lo "no serio" que termina siendo técnicamente sólido (Brady/Idris, Rockstar con ejecutables).
