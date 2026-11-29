# Plan de fusión de playlists — camino de ejecución explícito

Censo 2026-11-28 (regenerado en vivo con yt-dlp, conteos reales por lista en `.atl/scratch/playlists-censo-conteo-nuevo.json`): **259 entradas en el feed, de las cuales 257 son listas propias** (WL y «Liked videos» no cuentan: no se fusionan ni se borran). Ya NO hay 299: las colas ≤2 del censo viejo en su mayoría fueron absorbidas; quedan solo **13 colas ≤2**.
Objetivo: **<150 listas** para recuperar el buscador del diálogo «Guardar en…». Este plan deja ~105.
Método (en cada línea): abrir la lista ORIGEN → **⋮ → «Agregar todas a…»** → elegir DESTINO → verificar el conteo del destino → **borrar la origen a mano**. O usar `doc/fusionar-playlists.js` (una pegada por par).
Todas las decisiones del mapa viejo están cerradas: cada línea es una sola operación. Lo único marcado `[REVISAR 1 VEZ]` exige mirar el contenido antes de mover; lo marcado `[BORRAR]` no requiere fusionar nada.

## Paso 0 — Vacías y feeds de canal (8 borrados, sin fusionar)

- `[BORRAR]` IPTV (vacía)
- `[BORRAR]` Videos Recientes en Platzi (1714), Aprende con Platzi (1453), CvanderNews (104), Tutoriales (147), Tutoriales de Isadora en español (11), Aprende ahora! Cursos gratuitos (23) — feeds de canal, no curación propia
- `[BORRAR]` CURSO COMPLETO DE STATA (8) — curso ajeno no seguido

## Paso 1 — Colas ≤2 que quedan (13 fusiones)

- DNS(1) → Home Server
- Boludeces Sociales(2) → Humor
- Python Deteccion Objetos(1) → Python Librerias
- Feminismo Desmentido(2) → Sociedad
- Inventario Parque Informatico(1) → Archivo
- Terraform(1) → DevOps
- Merlo(2) → Calles Merlo
- Plantar(2) → Casa
- Madera Ropero(2) → Madera Muebles
- Sonido(2) → Electronica (junto con el bloque audio del paso 8)
- Innovaciones(2) → Herramientas Trucos
- WOW+(2) → Archivo (tema no identificado)
- Profesorado Practica 2(2) → Docencia - a alumnos (ver paso 11 antes: si ya la fusionaste, va a Docencia)

## Paso 2 — Familia IA (15 fusiones; IA-Recursos(57) e IA-Clasificar(44) NO se tocan acá)

- IA-Local ← LLM Propio(82), IA-Crea Libros con(9), IA-RAG(4), IA-Python(7)
- IA-Modelos ← IA-Teoria(9), IA-Automation(7), LLM API(4), AI Reasoning with HRM 2025(33), Computacion Cuantica(7)
- IA-Docencia ← Talleres Sobre IA para docentes(28), Curso Gratis de Inteligencia Artificial 2026 con Certificado(3)
- IA-Social ← IA-Nuevas fomas de trabajo(18) (corregirle el nombre a la origen al absorber)
- IA-Agentes ← MCP(3), Asistentes de codificacion(26)
- IA-Clasificar(44): `[REVISAR 1 VEZ]` — es cola de clasificación. Una sola pasada moviendo cada video a IA-Local / IA-Modelos / IA-Docencia / IA-Social; al quedar vacía, borrar.

## Paso 3 — Música (18 fusiones + 1 renombrado)

- Renombrar «Baygon Naranja»(123) → **«Musica/Baygon»**, luego: Baygoncito(37) y Baygon(17) → Musica/Baygon
- Musica/80s - Varios(141) ← 80's 12inch remix(553), Versiones 12'pulgadas.(57)
- Musica/Aspen (destino único: usá «Musica/Aspen Night» renombrada a **«Musica/Aspen»**) ← Musica/Aspen Medio(64), Musica/Aspen Clasic(36), Musica/Aspen Club(34)
- Musica(14) ← Musicales(58), Lokero Lista musical(98), Pump It Up - Remix Station(97), Pump It Up(12), M_Guasones(17), M_Laura Pausini(15), Radio01(49), Enganchados(14), Musica para programar(6), Vocalizacion(6), Karaoke(5), Baile(5), Metal Pesado(5), Timba(4), Mix Music Create(3), Buenas Voces(12), Ana Cecilia(10), Piojita(6)

## Paso 4 — Trading (10 fusiones)

- Bursatil(197) ← Python para Trading e Inversiones(71), Eco-Analisis Tecnico(27), Eco-Analisis Fundamental(24), Eco-Opciones Financieras(17), Análisis Técnico John Murphy(17), Python Finance(9), Cómo GESTIONAR el RIESGO(11), Bursatil-2(6), Libertad Financiera(12)
- Bursatil/IBKR(20) ← Invertir en Interactive Brokers Paso a Paso(9)

## Paso 5 — Infraestructura / self-hosting (16 fusiones)

- Home Server ← Docker(28), Docker Apps(21), tv box(17), http tunel(8), VPS(15), Nginx Proxy(9), IOT(10), Antena(7), A_TV(6), Traefik proxy(6), MiniPC(3), Raspberry(3), Modem Huawei HG8145V5(3), Hosting(3), DNS (si no lo hiciste en paso 1)
- NAS(15) ← NAS(6) [duplicado literal]
- Proxmox(5) ← Proxmox App(3)

## Paso 6 — Casa (10 fusiones)

- Casa(177) ← Techos de Chapa(37), Lavarropas Drean(23), Ladrillos Caseros(27), Impermeabilizar(6), Electrodomesticos(5), Velas(6), Aire Acondicionado(4), Porton Corredizo(4), Cerco Premoldeado(3), Salamandra casera(3)
- Quedan intactas: Receta Cocina, Cocina/Carnicero, Mosquitos(33)

## Paso 7 — Python (8 fusiones)

- Python(37) ← Flask codigofacilito(34), Curso Flask(28), Python Framework(9), Python async(8), Expresiones Regulares(8), Python Despliegue Azure(5), PythonWeb(4), Python Compilador(4)
- Queda intacta: Python Librerias(7)

## Paso 8 — Electrónica y audio (7 fusiones)

- Electronica(85) ← Audio/Amplificador(11), Sonido(5), Electronica/Cargador Bateria(11), Electronica/Boyero(9), EIN-Proyecto_Seguidor_Solar(11), Arduino Project(12), Mano Robotica(7)
- Queda intacto: Maker(52) (Impresoras(4) → Maker también, si querés dejar Maker como único hub de impresión 3D)

## Paso 9 — Hack (4 fusiones)

- Hack Etico(5) ← Jammer Bluetooth(14), Hack/Bluetooth(9), Hack/Wifi(8), m_Virus(4)

## Paso 10 — Madera (4 fusiones)

- Madera Herramientas Caseras(50) ← Madera Muebles(37), Madera Varios(7), Madera Router(7), Madera Sierra Circular(5)

## Paso 11 — Duplicados literales (10 fusiones)

- Humor ← Humor2(21), Humor(21) [segunda «Humor»]
- Moto ← Moto(3) [segunda], Moto/Ciclomotor(4)
- Entrevistas ← Entrevistas(3) [segunda]
- Hardware(21) ← Hardware(4) [segunda], Manejo de hardware(7), Sony Ericson Live(3)
- Docencia(51) ← Docencia(41), Docencia - a alumnos(46), Hardware Docencia(6)
- Productividad ← Productividad(5) [segunda]

## Paso 12 — Desarrollo / código (6 fusiones + 1 renombrado)

- Renombrar «Developing»(123) → **«Desarrollo»**, luego: Desarrollo(14) → Desarrollo
- .Net(28) ← CURSO C# DESDE CERO CON VS Y VS CODE(50), Desarrollo/c# Imagenes y Hardware(27), C# API(13), Curso básico de C# desde cero en Linux(8)
- JS-Examples(5) ← JS Imagenes y Hardware(17)
- Quedan intactas: Trucos Vs(22), Vibe Coding(5), Patrones de diseño(5), OpenCV Tutorial Visual Studio(33)

## Paso 13 — Linux y Windows (4 fusiones)

- Linux(74) ← Linux Apps para Terminal TUI(7), Linux Apps(6), Escritorios(6)
- Windows Trucos(34) ← Win/Programs(3)

## Paso 14 — Colas personales → Archivo (10 fusiones; `[REVISAR 1 VEZ]` opcional: mirarlas antes de volcarlas)

- Archivo(110) ← Tato(18), 50 Años(6), Voyager3(5), falopa(4), Triptico(4), Programacion(4), Harnes(3), Lili(3), Contenido(3), Base de Datos(3)

## Paso 15 — Sociedad, economía y salud (12 fusiones)

- Sociedad(42) ← No Hay Plata(9), Politica 2025(4), Mujeres(4), Denuncias Falsas(3), Sociologia(3), Mexico(3), Chorros(5)
- Economia(12) ← Productos Digitales(5), Monetizar(3), Payoneer(3)
- Salud(17) ← Lumbalgia(9), Piojita(6) (si no fue a Música en paso 3 — si dudás, va a Salud)
- Habilidad(26) ← Capacitacion(18), Seniority(5), Crecimiento Profesional(5), Desarrollo Personal(20)

## Paso 16 — Resto chico definido (5 fusiones)

- Redes IRI(8) → IRI(32)
- Policia ok(10) ← Multas Transito(4)
- Libros/AudioLibros(14) ← e-reader(3)
- Futbol → renombrar **«Deportes»**, luego: Voley(4) y ajedrez(5) → Deportes
- Quedan intactas a propósito: Inglés(31), Nudos(16), Emigrar(48), Historia Argentina(9), Historia Informatica(16), Trenes(6), Calles Merlo, IRI, Juegos(3), Curiosidades(4), Apps Interesantes(4), GoogleDocs(5), Typst(6), PocketTube(12) (metadatos del navegador), Transcripción y subtitulación(22), Archivo (catch-all definitivo),Favorites(158), Scooter(11), Lumbalgia si dudaste, Curso de Android con Kotlin(65), Curso de Dart y Flutter(11), Curso REST APIs(16), Testing REST APIs(5), DevOps(10), Azure/ACA(6), Bursatil/IBKR

## Totales

- Paso 0: 8 borrados | Pasos 1-16: ≈145 fusiones/borrados → **257 → ~105 listas**. Objetivo <150 cumplido con margen.
- Un único destino por línea; ninguna línea depende de otra salvo la indicada (Sonido, DNS, Profesorado, Piojita).

## Reglas fijas

1. La lista ORIGEN se borra SOLO después de verificar el conteo del destino (suma correcta).
2. WL, Liked videos, Favorites y Archivo nunca se borran.
3. Cualquier lista que aparezca nueva en el futuro va primero a `Archivo` y entra al próximo lint.
4. Las fusiones son manuales (nativo o `doc/fusionar-playlists.js`); este doc NO se ejecuta solo.

## Estado

- 2026-11-28: censo regenerado (257 propias + WL/Liked). Plan reescrito como camino explícito. **Ejecución: 0%** — nada fusionado todavía bajo este plan.
- Pendiente de decisión rápida (opcional): confirmar los renombrados «Musica/Baygon», «Musica/Aspen», «Desarrollo», «Deportes» (el plan asume que sí).
