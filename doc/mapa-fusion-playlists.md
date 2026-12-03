# Plan de fusión de playlists — camino de ejecución explícito

Censo 2026-11-29 (regenerado en vivo con yt-dlp, conteos reales por lista en `.atl/scratch/playlists-censo-conteo-2026-11-29.json`): **139 listas propias** en el feed (WL y «Liked videos» no cuentan: no se fusionan ni se borran). La mayoría de los pasos del plan del 2026-11-28 **ya fueron ejecutados**; este mapa queda solo con lo pendiente.
Objetivo original (<150) ya cumplido; quedan ~46 fusiones pendientes → **~93 listas** al terminar.
Método (en cada línea): abrir la lista ORIGEN → **⋮ → «Agregar todas a…»** → elegir DESTINO → verificar el conteo del destino → **borrar la origen a mano**. O usar `doc/fusionar-playlists.js` (una pegada por par).
Lo marcado `[REVISAR 1 VEZ]` exige mirar el contenido antes de mover; lo marcado `[BORRAR]` no requiere fusionar nada.

## Pasos ya completados (verificado contra censo 2026-11-29)

- Paso 0: vacías y feeds de canal borrados (excepto «Tutoriales de Isadora»(11) y «Aprende ahora! Cursos gratuitos»(23), que siguen en el feed — ver pendientes).
- Paso 1: 10 de 13 colas ≤2 absorbidas (quedan Boludeces Sociales, Feminismo Desmentido, Merlo).
- Pasos 2 (salvo IA-Clasificar), 4 (salvo Bursatil-2), 8, 9, 10, 13: completos.
- Paso 5: Home Server absorbido en gran parte (quedan Docker Apps, IOT, Antena, Modem Huawei); NAS duplicado y Proxmox cerrados.
- Paso 7: Flask/curso Flask ya absorbidos; quedan 6 colas Python.
- Paso 11: duplicados de Hardware y Productividad cerrados; quedan Humor×2/Humor2, Moto×2/Ciclomotor y Docencia - a alumnos.
- Paso 12: JS-Examples cerrado; falta renombrar Developing y fusionar Desarrollo, y .Net ← Desarrollo/c#.
- Pasos 14 y 15: parciales (ver detalle abajo).
- Paso 16: Libros/AudioLibros ← e-reader cerrado; quedan Multas Transito y Futbol→Deportes.

## Pendiente — Colas ≤2 (3 fusiones)

- Boludeces Sociales(2) → Humor
- Feminismo Desmentido(2) → Sociedad
- Merlo(2) → Calles Merlo

## Pendiente — Familia IA (1)

- IA-Clasificar(44): `[REVISAR 1 VEZ]` — cola de clasificación. Una sola pasada moviendo cada video a IA-Local / IA-Modelos / IA-Docencia / IA-Social; al quedar vacía, borrar. IA-Recursos(57) sigue intacta a propósito.

## Pendiente — Música (2 renombrados + 16 fusiones)

- Renombrar «Baygon Naranja»(123) → **«Musica/Baygon»**, luego: Baygoncito(37) y Baygon(17) → Musica/Baygon
- Musica/80s - Varios(141) ← 80's 12inch remix(553), Versiones 12'pulgadas.(57)
- Renombrar «Musica/Aspen Night»(90) → **«Musica/Aspen»**, luego: Musica/Aspen Medio(64), Musica/Aspen Clasic(36), Musica/Aspen Club(34) → Musica/Aspen
- Musica(14) ← M_Guasones(17), M_Laura Pausini(15), Enganchados(14), Buenas Voces(12), Pump It Up(12), Musica para programar(6), Vocalizacion(6), Baile(5), Mix Music Create(3)

## Pendiente — Trading (1)

- Bursatil(197) ← Bursatil-2(6). Bursatil/IBKR(20) queda intacta.

## Pendiente — Infraestructura (4)

- Home Server(99) ← Docker Apps(21), IOT(10), Antena(7), Modem Huawei HG8145V5(3)

## Pendiente — Casa (9)

- Casa(179) ← Ladrillos Caseros(27), Lavarropas Drean(23), Impermeabilizar(6), Velas(6), Electrodomesticos(5), Aire Acondicionado(4), Porton Corredizo(4), Cerco Premoldeado(3), Salamandra casera(3)
- Quedan intactas: Receta Cocina(21), Cocina/Carnicero(6), Mosquitos(33)

## Pendiente — Python (6)

- Python(37) ← Python Framework(9), Python async(8), Expresiones Regulares(8), Python Despliegue Azure(5), PythonWeb(4), Python Compilador(4)
- Queda intacta: Python Librerias(8)

## Pendiente — Duplicados y Docencia (5)

- Humor(143) ← Humor2(21), Humor(21) [segunda «Humor»]
- Moto(21) ← Moto(3) [segunda], Moto/Ciclomotor(4)
- Docencia(91) ← Docencia - a alumnos(46)

## Pendiente — Desarrollo / código (1 renombrado + 2)

- Renombrar «Developing»(123) → **«Desarrollo»** y fusionar con Desarrollo(41)
- .Net(28) ← Desarrollo/c# Imagenes y Hardware(27)
- Quedan intactas: Trucos Vs(22), JS-Examples(5)

## Pendiente — Archivo (5; `[REVISAR 1 VEZ]` opcional: mirarlas antes de volcarlas)

- Archivo(110) ← Tato(18), 50 Años(6), falopa(4), Lili(3), Base de Datos(3)

## Pendiente — Sociedad, economía y salud (7)

- Sociedad(45) ← Chorros(5), No Hay Plata(9), Mujeres(4), Politica 2025(4), Denuncias Falsas(3)
- Salud(17) ← Lumbalgia(14) (ya sin Piojita: fue a Música o Archivo)
- Habilidad(26) ← Crecimiento Profesional(25)
- Economia(12): cerrado; queda intacta

## Pendiente — Resto chico (2 + 1 renombrado)

- Politica ok(10) ← Multas Transito(4)
- Renombrar «Futbol»(61) → **«Deportes»**, luego: Voley(4) → Deportes
- Redes IRI(40): IRI ya no aparece en el feed (¿absorbida?); verificar y cerrar la línea
- Quedan intactas a propósito: Inglés(31), Nudos(16), Emigrar(48), Historia Argentina(9), Historia Informatica(16), Informatica-Teoria(20), Trenes(6), Calles Merlo(6), Juegos(3), Curiosidades(4), DevOps(10), Azure/ACA(6), Bursatil/IBKR(20), Favorites, Archivo

## Nuevas en el feed, sin decisión (regla 3: van a Archivo o dominio propio — decidir en la pasada)

- Ecovalores(68), #MiercolesDePadua(23), Herreria(21), Peliculas(20), Milei(16), CYA(8), RepararPC(7), PWD(7), Escritorios caseros(6), Tapiceria(4), Android en pc(3)
- Feeds de canal pendientes del paso 0: Tutoriales de Isadora en español(11), Aprende ahora! Cursos gratuitos(23) — `[BORRAR]`

## Totales

- Pendiente: ~46 fusiones + 4 renombrados (Baygon, Aspen, Developing, Futbol) → **139 → ~93 listas**.
- Un único destino por línea; ninguna línea depende de otra salvo las indicadas (renombrados).

## Reglas fijas

1. La lista ORIGEN se borra SOLO después de verificar el conteo del destino (suma correcta).
2. WL, Liked videos, Favorites y Archivo nunca se borran.
3. Cualquier lista que aparezca nueva en el futuro va primero a `Archivo` y entra al próximo lint.
4. Las fusiones son manuales (nativo o `doc/fusionar-playlists.js`); este doc NO se ejecuta solo.

## Estado

- **2026-11-29 (cierre)**: el problema original («Guardar en…» no muestra/aparece) se resolvió con la extensión **YouTube Playlist Search** (codyhxyz): buscador sobre TODAS las listas, sin el tope de 200 del diálogo nativo. Causa real: el diálogo nativo es defectuoso por diseño (sin búsqueda, tope 200 recientes), NO por cantidad de listas — el objetivo <150 era innecesario para eso. Lección: antes de reorganización masiva manual, verificar el límite real de la herramienta. Las fusiones restantes quedan como mejora de organización opcional, no urgentes.
- 2026-11-28: censo 257 propias; plan original de 16 pasos.
- 2026-11-29: censo regenerado (139 propias + WL/Liked). **Ejecución ~65%** — la mayoría de los pasos 0-16 ya aplicada. Mapa reescrito solo con lo pendiente (~46 fusiones + 4 renombrados). Censo: `.atl/scratch/playlists-censo-conteo-2026-11-29.json`.
- Pendiente de decisión rápida (opcional): confirmar los renombrados «Musica/Baygon», «Musica/Aspen», «Desarrollo», «Deportes» (el plan asume que sí) y el destino de las 11 listas nuevas (Archivo vs dominio propio).
