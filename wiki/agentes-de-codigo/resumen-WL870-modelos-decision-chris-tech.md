# WL-870 — Los modelos de IA que no escriben: así funcionan los modelos de decisión
![Thumbnail](https://i.ytimg.com/vi/Be1gj7aDU5w/hqdefault.jpg)

- **Fuente original (raw)**: `raw/wl/tramo-112/2026-11-18-los-modelos-de-ia-que-no-escriben-asi-funcionan-los-modelos-de-decision.md`
- **Video**: https://www.youtube.com/watch?v=Be1gj7aDU5w
- **Canal**: Chris Tech (2.ª fuente — parte 2 de la serie de LLMs; subtítulos MANUALES es-ES)
- **Publicado**: 2026-11-18 · **Duración**: 14:00 · **Idioma**: es (subtítulos manuales)
- **Dominio destino previsto**: agentes-de-codigo/

## Qué trata

La nueva categoría de **modelos de decisión («System One»)** que no generan texto: reciben preguntas cerradas y devuelven probabilidades calibradas — nacida con Jev (TypeSafe, 15-sep-2026) y copiada por Google/Perplexity/Liquid/Celeris/Fastino/HeyGen en semanas. Qué son, cómo funcionan por dentro, qué dicen las pruebas independientes y dónde encajan («Sistema 1 delante, Sistema 2 detrás»).

## Contenido

- **El problema**: pedir un «sí/no» a un LLM = «pedirle una redacción para saber si está de acuerdo» — salida 5× el precio de la entrada, cientos de tokens de razonamiento que nadie lee, y formato frágil («Sí, claro, porque…»).
- **Jev (TypeSafe, Diogo Almeida)**: entra estado sin estructurar → salen **decisiones tipadas con probabilidades** (nombre de Kahneman); sí/no, opción múltiple, escala; 70-500 ms, $4,2 cént/M tokens entrada, salida gratis; «el modelo nunca comete errores de tipo» (renuncia a texto libre). **La lectura del canal**: «Jev no inventó la técnica, pero sí el molde» — en 3 semanas rivales con su API («systemone»), su convención y su benchmark; clasificar con probabilidades se hace desde años — lo nuevo: las categorías van en la pregunta. Matiz clave: TypeSafe llegó a decir «no puede alucinar» — falso: garantiza el **formato**, no el acierto («la respuesta siempre está en la lista, pero puede ser la equivocada»).
- **La receta (Perplexity la publicó)**: (1) partir de un LLM ya entrenado (Qwen 27B/4B); (2) añadir un token marcador y una **cabeza de decisión** (capa lineal que lee el estado interno y lo convierte en probabilidades — no se genera nada); (3) **atención bidireccional** («leer el examen entero antes de contestar»); (4) **preguntas aisladas** (la entrada se comparte; cada pregunta solo ve la entrada y a sí misma — «si una depende de otra, otra llamada»); consecuencia económica: entrada cobrada una vez (Google: hasta 1.000 preguntas sobre la misma entrada, latencia casi plana de 1 a 100, contextos hasta 16k; salida gratis — no hay salida).
- **La calibración**: confianza 0-1 con significado — «al 80 % acierta 8 de cada 10» (RL para decisiones calibradas en TypeSafe); su uso: **umbral** — por encima actúa solo, por debajo deriva a persona o modelo caro. El experimento independiente (GitHub, ~18.500 correos): Jev 96 % sin ejemplos / 98,3 % con criterios vs clasificador clásico 98,4 % — «empate estadístico»; la calibración real: <10 % de confianza → solo 0,1 % eran spam; >90 % → 99,9 %; enviando a humano solo la franja 30-70 % (4,6 % de los correos), el resto acierta 99,5 % (con las advertencias del propio autor: un experimento, no benchmark). Artificial Analysis premia «la humildad al equivocarse».
- **Los números, con cuidado**: casi todos son del vendedor; el árbitro externo (índice de decisión de Artificial Analysis v2, 45 % pruebas privadas): los mejores modelos de decisión llegan a 73 vs **Claude Haiku 5.5 (77) y GPT-6 Luna (76)** — los generales siguen acertando algo más, pero GPT-6 Luna cuesta $1.530/M tareas y >11 s por decisión vs Drex Max $102 y 275 ms («15× más barato y 40× más rápido por unos pocos puntos»). **La mejor lección del video**: Drex acierta 97 % por respuesta pero en documentos de 15 preguntas encadenadas aprueba 63 % — «un 97 % suena fiable; cuando encadenas quince decisiones, ya no tanto». Trampas del índice: abstenerse mucho parece consistencia; el precio por token engaña (doc entero por pregunta).
- **Lo que no hacen y dónde encajan**: no escriben/resumen/programan; opciones con tope (Google/TypeSafe: 2-255); preguntas sin hablarse entre sí; precios posiblemente subvencionados (TypeSafe lo admite). Encajan **delante**: «Sistema 1 delante, Sistema 2 detrás» — enrutar lo fácil y pasar lo difícil a LLM o persona (caso Google: −40 % de latencia en Gemini Notebook); Decider con pesos Apache para probar en tu propia máquina.

## Notas críticas

- La fuente más rigurosa del relevo: separa explícitamente comprobable/opinión, cita el árbitro independiente con sus trampas, corrige el marketing («no puede alucinar» ≠ verdad) y cierra con la distinción respuesta-vs-tarea que es la lección técnica central. Serie consistente con WL-869 (la referencia a los modelos de decisión «quitaban la máscara causal» enlaza ambos). ASR con garbiñeos menores (nombres de startups ficticio-futuros a verificar: TypeSafe/Jev, GLiDE, Celeris, Drex Max, «noul»). Sin patrocinios.

## Cruces

- **[[agentes-de-codigo]]** +WL-870: la pieza que faltaba del patrón multiagente (WL-846/849/810) — el enrutador System-1 delante del agente; espejo del «verificador» y del caso Google-routing. La lección «97 % por respuesta ≠ 97 % por tarea» conecta con [[limites-de-los-llm]] (WL-869: probabilidad≠verdad) y con el «confiar en que nadie falla» del trío cripto. La calibración con umbral humano dialoga con WL-850 (señales vigilables). Previsto agentes-de-codigo/.
