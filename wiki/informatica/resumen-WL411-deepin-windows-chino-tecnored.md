# WL-411 — Probé el «Windows Chino» en una PC Antigua… y Realmente me Sorprendió
![Thumbnail](https://i.ytimg.com/vi/GiSBK-fK1b8/hqdefault.jpg)

- **Fuente**: `raw/informatica/2026-09-05-probe-el-windows-chino-en-una-pc-antigua-y-realmente-me-sorprendio.md` (`GiSBK-fK1b8`, https://www.youtube.com/watch?v=GiSBK-fK1b8)
- **Canal**: TecnoRed (1.ª fuente WL)
- **Publicado**: 2026-09-05 · **Duración**: 10:57 · **Idioma**: es (subtítulos automáticos)
- **Dominio previsto**: informatica o ia-uso-practico (tutorial de sistema operativo — resurrección de PC antiguas)
- **Tramo**: 67 (relevo 7 de 12 del pedido L34)

## Qué trata

Tutorial de instalación y primera impresión de **Deepin 25.2** (distribución Linux china de estética cuidada, apodada «Windows chino») como alternativa para PCs que funcionan pero no cumplen los requisitos de Windows 11 (TPM 2.0, lista de CPU aprobadas):

- **Instalación paso a paso**: ISO de 6,5 GB (x86_64) desde la web oficial → USB booteable con Rufus (modo dual Alt+E para compatibilidad) → arranque por BIOS/boot menú → modo live para probar sin instalar → instalador con disco completo, partición específica o junto a Windows; detección automática del driver Nvidia. Primer inicio: cuenta, teclado, zona horaria.
- **La experiencia**: interfaz deliberadamente familiar para migrantes de Windows 11 (barra inferior con dock, bandeja y controles rápidos, menú limpio, transparencias/animaciones/esquinas redondeadas), explorador con pestañas y partición de datos separada, centro de control categorizado — «una de las partes mejor logradas: incluso si nunca usaste Linux encontrás todo». Tienda de aplicaciones gráfica (sin terminal — el punto que más intimida a novatos) y ecosistema propio desde el primer arranque (navegador, multimedia, LibreOffice).
- **IA integrada**: asistente de Deepin para resumir, traducir, trabajar con texto y buscar archivos por lenguaje natural, con **modelos locales** en determinados escenarios para uso sin conexión.
- **Límite honesto**: no convierte cualquier PC antigua en rápida — la documentación recomienda 8 GB RAM, 64 GB de disco y SSD para fluidez; la ventaja real es no necesitar TPM 2.0 ni CPU aprobada por Microsoft.

## Señales de calidad

- Demo de 1.ª mano verificable (instalación completa en pantalla); afirmaciones modestas y consistentes con la documentación oficial (requisitos citados).
- ASR leve; normalización mínima solo aquí.
- **Patrocinio excluido**: segmento de publicidad de vipcdkeys.com («claves 100 % legales», clave OEM Windows 11 Pro 35 USD con código del canal) — marketplace grey-market cuya legalidad/licenciamiento es cuestionable; excluido de la síntesis y señalado.

## Cruces (consolidación diferida, L12)

- Tema resurrección de hardware: continúa la línea de actualización/vida extendida de PCs (cluster general/informatica-teoria; cruce con software libre WL-296).
- IA local en el SO de escritorio: cruce con [[inferencia-local]] (asistente con modelos locales offline — la misma tesis de WL-283/295/343 bajada al SO).
- Contraste de adopción por familiaridad de interfaz: la estrategia de Deepin (clonar la metáfora de Windows) vs la de Proxmox (WL-407) que crece por coste/soberanía.
- TecnoRed candidato a entidad (1.ª fuente).

## Consolidación (relevo 2 del pedido L35, 2026-11-16)

Consolidado en `general/` (tutorial SO; primera opción registrada). Cruce [[inferencia-local]] (IA local en el SO). Canal a texto plano por umbral <2: TecnoRed.
