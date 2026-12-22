# WL-1250 — El lenguaje latinoamericano que supera a Python: Águila (Tirando Código)
![Thumbnail](https://i.ytimg.com/vi/VW9WXSZ7HfE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-13-el-lenguaje-latinoamericano-que-supera-a-python.md (YouTube VW9WXSZ7HfE, canal Tirando Código, 2026-10-13, ES con subs automáticos, 11:44).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto futuro-programacion/** — lenguajes de programación emergentes y creación de uno propio (decisión en consolidación).

## Qué es

Presentación de **Águila**, lenguaje de programación en español creado por el ingeniero peruano **Emerson Espinosa**. Objetivo: que hispanohablantes aprendan la base de la programación sin que el inglés sea la primera barrera, sin renunciar a uso profesional. El canal entrevista al creador y prueba el lenguaje en vivo.

## Conceptos clave

- **Origen pedagógico**: Espinosa empezó con Java/C++ («traumatizado» por sintaxis + inglés), se apasionó con Ruby y Python en bootcamps de Chile, y al enseñar comprobó que la barrera real era el idioma, no la lógica: tras semanas de clase, de 20 alumnos solo 2-3 recordaban la sintaxis de Python.
- **Sintaxis**: inspirada en Python (tipado dinámico, comentarios con `#`, listas y diccionarios) más llaves al estilo JavaScript; palabras clave en español (`si/sino/sino si`, `para`, `mientras`, `imprimir`, `función`/`fn`, `retornar`). Permiten tildes y eñes en identificadores; constantes = nombre en mayúsculas.
- **Motor**: escrito en Rust (con algo de C para el JIT). Híbrido compilación → bytecode → máquina virtual propia, con **compilación just-in-time**: la VM detecta «código caliente» (bucles, funciones muy usadas) y lo compila a lenguaje máquina.
- **Benchmark** (Fibonacci recursivo n=40): Águila ~0,7-1 s; Python ~17-28 s; Rust ~0,3-0,5 s. Mucho más rápido que Python, cercano a su «padre» Rust.
- **Ecosistema**: orientado a aplicaciones web rápidas (experiencia Rails), módulos para APIs, análisis de datos, texto↔voz y videojuegos 2D.

## Relacionado

- Contraste con el debate «el software ha muerto» (WL-1251): quién crea software y en qué idioma.
- Lenguajes y rendimiento: ver WL-1253 (benchmark de servidores) para el eje lenguaje vs diseño.
