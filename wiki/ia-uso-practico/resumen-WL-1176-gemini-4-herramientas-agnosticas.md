# WL-1176 — Google Gemini ya no es solo un Chatbot: 4 herramientas que lo cambian todo (Patricia Palazón | IA)
![Thumbnail](https://i.ytimg.com/vi/ds6DUWA9DDM/hqdefault.jpg)

- **Fuente original**: raw/ia-uso-practico/2026-09-05-google-gemini-ya-no-es-solo-un-chatbot-4-herramientas-que-lo-cambian-todo.md (YouTube ds6DUWA9DDM, canal Patricia Palazón | IA, 2026-09-05, ES con subs automáticos, 15:22).
- **Dominio**: `ia-uso-practico/`

## Qué es

Demo práctica en pantalla de **cuatro capas del ecosistema agéntico de Google** (sept. 2026), con cuatro casos reales ejecutados paso a paso. Tesis central: la IA dejó de ser un chat reactivo (preguntar-responderr-copiar) y pasó a **agentes asíncronos que trabajan en la nube mientras el usuario tiene el ordenador apagado**.

## Conceptos clave

- **Gemini Spark** (agente asíncrono y persistente en la nube de Google): recibe una orden (investigar precios de 3 plataformas de software, saltar banners de cookies, extraer tarifas, redactar informe en Google Docs y agendar reunión desde Google Calendar) y ejecuta en una **máquina virtual de Chrome en servidores de Google** — el usuario no toca teclado ni ratón, puede cerrar el equipo y el agente sigue. Integra apps (Calendar, Airtable, Canva) previa concesión de permisos. **No disponible en Europa por regulación**: el video lo usó con VPN a EE. UU.
- **Google AI Studio + Gemini Flash**: desarrollo interactivo gratuito; demo de un **simulador de hipotecas** con tablas de amortización dinámicas y sliders reactivos generados en minutos, exportable a HTML autónomo, zip o GitHub. Detalle técnico: el nivel de "pensamiento" asigna un **presupuesto de tokens para reflexionar antes de generar** la respuesta.
- **Gemini Notebook**: mucho más que lector de PDFs — demo de **auditoría contable**: indexa comprobantes (luz, agua, suministros), actúa como auditor que cruza importes, base e IVA por proveedor, detecta duplicidades y devuelve un **Excel con fórmulas reales** (no texto pegado del chat). Su motor "procesa millones de tokens con fidelidad estricta a las fuentes": no inventa lo que no está en los documentos.
- **Google Antigravity** (gratuito, instalación local): **jerarquías agénticas** — un agente director invoca tres subagentes independientes (investigador → desarrollador front-end → auditor). El auditor rechaza entregas con errores y las devuelve al desarrollador; solo notifica al humano cuando el producto cumple el estándar. Elimina al humano como cuello de botella entre modelos.
- **Conclusión**: la competencia ya no es "qué modelo redacta mejor" sino **capacidad de ejecución y autonomía**; el flujo 2026 combina las cuatro capas según la tarea (prototipos, documentos, investigación web, equipos agénticos).

## Relacionado

- Par con [[argentina/resumen-WL-1175-macri-gastito-chatbot-ia|resumen-WL-1175]] (adopción crítica de IA en el Estado argentino): mismo fenómeno con signo opuesto.
- Cruza con `agentes-de-codigo/` (Antigravity es el equivalente multiagente de Claude Code/Antigravity-style workflows) y con fuentes de NotebookLM del dominio `ia-uso-practico/`.
