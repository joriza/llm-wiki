# El Bit Informado

- **Tipo**: página de entidad (canal).
- **Dominio**: `informatica-teoria`.
- **Creada**: 2026-11-14 (consolidación diferida de los tramos 4-7 del backlog «Ver más tarde»; 2 fuentes en el corpus con ≥2 apariciones).
- **Fuentes**: [[resumen-WL055-gus-lenguaje-sin-heap]] (WL-55 — Gus, el lenguaje sin heap/GC/lifetimes de van Oortmerssen) · [[resumen-WL092-microsoft-azure-linux]] (WL-92 — Azure Linux 4.0 basado en Fedora y Coreutils-Rust sobre uutils) · [[resumen-WL315-mdm-vs-idm-ia-ingenieria-inversa-el-bit-informado]] (WL-315 — declive de IDM ante MDM y la ingeniería inversa asistida por IA; añadida en T53, 2026-11-16, 3.ª fuente) · [[resumen-WL756-linux-mint-abandona-gnome-el-bit-informado]] (WL-756 — Linux Mint 27 y el reemplazo planificado de las apps GNOME: Clockenstein/Superlight/Velocity; 4.ª fuente, 2026-11-24).
- **Ver también**: [[lenguaje-rust]] · [[historia-lenguajes-programacion]] · [[reglas-cableadas-vs-programadas]].

## El canal

Canal divulgativo en español de **noticias y análisis técnico de software de sistemas** (lenguajes, motores, plataformas, licencias), con reacción rápida a anuncios de la semana y cruces sistemáticos entre fuentes (WL-92 cruza a WL-55 por el hilo uutils/Rust/GPL-vs-MIT y la memoria institucional de EEE). Con WL-315 amplía el foco al **software de consumo y su economía** (el foso del software de pago ante la IA), manteniendo el patrón de distinguir lo afirmado sin prueba (caso Reddit), lo autocreportado (benchmarks de MDM) y lo documentado (GitHub de MDM).

## Notas de fiabilidad (WL-315)

- ASR distorsiona sistemáticamente «IBM» por IDM en todo el raw; «libtorrent escrita en Rust» es dudosa (la clásica es C++ — verificar contra el repo de MDM antes de citar). Benchmarks autopublicados del proyecto, señalados como tales; precios y versiones de 2.ª mano sin cita concreta.

## Notas de fiabilidad

- **WL-55**: el mejor video técnico del tramo 4 — números con matices (el proyecto publica sus derrotas: 3,3× vs C++ idiomático, 1,12-1,26× vs optimizado/Rust); compilador ~30k líneas C++ escrito casi entero por IA «Fable» sobre diseño humano.
- **WL-92**: datos 2026 sin fuente primaria — verificar antes de citar (GA pendiente, FIPS 140-3); historia cáncer→nube documentada.
- Patrón compartido con WL-87/WL-88 registrado en WL-92: «la percepción y la historia institucional pesan más que el hecho».

**Actualización 2026-12-05 (consolidación T63 relevo 1, tramo 112 — total 5 fuentes WL)**: [[resumen-WL847-haiku-os-historia-bit-informado]] (WL-847, informatica/) — Haiku OS de BeOS a la beta 6 (ago 2026, Firefox 155 oficial en Haiku Depot): la historia con la contrafactual Apple/NeXT ($120M vs $429M — «si Gassée hubiera aceptado, quizá no habría iPhone»), BFS de Giampaolo → Spotlight/APFS («Apple no compró BeOS, pero una parte de sus ideas acabó dentro»), boicot OEM de Microsoft ($23M sin admisión), política anti-código-IA (port ARM sin integrar, fork PowerPC), drivers prestados FreeBSD 15/OpenBSD y el veredicto Proven «SO herramienta vs servicio». De las sólidas del canal (calidad heterogénea): historia documentada con cifras, espejo de WL-776 (Mint). Refuerza [[historia-software-corporativa]] y [[soberania-computacional]].
