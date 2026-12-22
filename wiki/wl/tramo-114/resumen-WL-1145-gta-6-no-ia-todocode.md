# WL-1145 — GTA 6 ¿no utiliza inteligencia artificial? (TodoCode)
![Thumbnail](https://i.ytimg.com/vi/jAJPc6sgRUo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-18-gta-6-no-utiliza-inteligencia-artificial.md (YouTube jAJPc6sgRUo, canal TodoCode, 2026-11-18, ES con subtítulos automáticos, 12:38).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — IA clásica de videojuegos (máquinas de estados, pathfinding) y oficio del programador.

## Qué es

Explicación desde el desarrollo de software de la declaración del CEO de Take-Two: la **IA generativa no participa en la creación de GTA VI** (mundos «diseñados artesanalmente»), aunque sí se usa IA/ML en procesos internos. El punto pedagógico: eso no significa que el juego no tenga IA — los videojuegos llevan **décadas usando IA clásica** mucho antes de ChatGPT; simplemente no es generativa.

## Conceptos clave

- **IA ≠ IA generativa**: distinguir la familia (máquinas de estados, árboles de comportamiento, búsqueda/navegación) de los modelos generativos que dominan el titular. Un NPC «parece» inteligente por algoritmos preprogramados que analizan el entorno.
- **Máquina de estados**: estados finitos (caminando / esperando / huyendo) y condiciones que provocan transiciones (semáforo en rojo → esperar; peligro → esquivar). La calidad percibida depende del algoritmo — de ahí NPCs que corren contra paredes.
- **Pathfinding**: para moverse por una ciudad se representa el escenario como **grafo** (nodos = intersecciones, conexiones = calles) y un algoritmo busca la mejor ruta; distinto de programar un NPC simple con transiciones.
- **Coherencia como límite de la IA generativa**: un NPC debe respetar su universo y personalidad (no saber quién es Todd Howard si no existe en el juego). Meter generación libre arriesga romper la esencia de jugabilidad — Rockstar prefirió no asumir ese riesgo retrasando la salida.
- **La escala del oficio**: detrás hay equipos enteros por disciplina (gameplay, IA de juegos, gráficos, física, estructuras de datos, redes, optimización, herramientas) más artistas, animadores y guionistas, todo integrado. Conclusión contra el titular fácil: «la IA va a reemplazar a todos los programadores» ignora que programar es analizar problemas, diseñar soluciones y evaluar alternativas — la IA ayuda pero no elimina el criterio humano.

## Relacionado

- Par conceptual directo con [[resumen-WL-1146-modelos-de-decision-chris-tech]] — contraste IA clásica de juegos vs. la nueva frontera generativa.
- Cruza con futuro-programacion (IA y oficio del programador) y con informatica-teoria (grafos, autómatas/estados) — consolidación pendiente.
