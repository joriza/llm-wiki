# WL-793 — Python + Excel: el combo que puede pagar $80/hora en consultoría
![Thumbnail](https://i.ytimg.com/vi/Y2HxIerdLAQ/hqdefault.jpg)

- **Fuente original (raw)**: `raw/futuro-programacion/2026-02-24-python-excel-el-combo-que-puede-pagar-80-hora-en-consultoria.md`
- **Video**: https://www.youtube.com/watch?v=Y2HxIerdLAQ
- **Canal**: Código Espinoza - Automatiza tu Vida (2.ª fuente — WL-778 PyWebView)
- **Publicado**: 2026-02-24 · **Duración**: 15:34 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: futuro-programacion/ (mercado/carrera técnica)

## Qué trata

Argumento de mercado: la automatización de Excel con Python como nicho freelance/consultoría bien pagado, con historias de desastres reales de hojas de cálculo, tarifas de referencia y ruta de entrada.

## Contenido

- **Desastres reales de Excel** (el «por qué» del nicho): JP Morgan 2012 — una fórmula copiada y pegada mal (división por suma en vez de promedio) costó ~6.200 M$ (caso London Whale); NHS — límite de 65.000 filas, 15.841 casos COVID desaparecidos sin rastreo; Reinhart-Rogoff — fórmula no arrastrada suficiente en el estudio de austeridad que justificó recortes en EE. UU./Europa, descubierto 3 años después por un estudiante. Anécdota personal del autor (columna mal referenciada → correo «¿qué pasó acá?»).
- **El mercado no muere**: ~1.500 millones de personas usan Excel a diario; cuando las empresas compran software alternativo, ~80 % vuelve a Excel («como intentar dejar de fumar»). El caso tipo: «Valentina» en finanzas retail de Bogotá consolida 7 archivos a mano cada lunes (4 h) → con Python, 3 segundos.
- **Tarifas** (defensa del título contra el clickbait): solo-Excel ~70.000/año vs. Python+Excel 40-80 % más; 80 $/h como punto medio del rango en plataformas (Toptal hasta 100-200 $/h); Latam con clientes internacionales: 25-70 $/h. Dato citado: uso de Python entre consultores técnicos pasó de 9 % al 20 % en 2025. Casos: consolidación trimestral de semanas a horas; cadena de 15 tiendas.
- **Kit de 4 librerías**: Pandas (o Polars) para leer/limpiar/transformar/exportar; openpyxl para modificar Excel existente (formato, celdas); xlsxwriter (?); y Excel de solo lectura rápido. Demo mínima: pandas lee tabla → dataframe → describe.
- **Python en Excel no mata el nicho**: lo que Microsoft hizo fue mostrarles a millones de analistas que Python existe — más demanda conocida, oferta escasa, precio al alza. Con Claude/ChatGPT generando scripts (vibe coding), el consultor entrega en horas lo que tomaba semanas: «tu precio no baja, tu capacidad sube».
- **Ruta de entrada (5 pasos)**: 1) esencial en 10-20 h (pandas/openpyxl); 2) tres proyectos de portafolio (limpiador de datos, generador de reportes); 3) primeras reseñas 5★ en Upwork/Fiverr/Toptal/Workana («inversión en reputación»); 4) contenido que muestre resultados; 5) especializarse por sector (finanzas, salud, manufactura) — «los especialistas cobran el doble». Cierre realista: 4-6 meses para los primeros 1.000-3.000 $/mes; caso del freelancer Diego: 3 líneas de Python convirtiendo CSV→Excel semanal cobradas 15-20 $; LinkedIn como canal preferido.

## Notas críticas

- Título de tarifas defendido dentro del video con rangos verificables (defensa explícita contra clickbait); cifras de mercado y encuestas citadas sin fuente exacta — 2.ª mano señalada. Marco promocional de consultoría propia presente pero moderado.
- Garbiñeos normalizados solo aquí: «Cloud»=Claude, «Open AI»=openpyxl, «AdWords»=Upwork, «byco»≈vibe coding (incierto, señalado), «PI»=botón de Python en Excel.

## Cruces

- Par directo con WL-778 (mismo canal, PyWebView — «Python para resolver el problema del cliente»); cruza [[codigo-espinoza]] (entidad del canal, actualizada a 11 fuentes), [[brecha-junior-ia]] (revalorización por IA) y el hilo Python ecosistema (WL-748, DuckDB/Polars); micro-hilo «Excel como infraestructura crítica oculta» ya registrado en WL-729 — candidata a consolidación (WL-729+793+799, ×3 — página nueva [[excel-infraestructura-critica]] creada en relevo 3 del tramo 111).
