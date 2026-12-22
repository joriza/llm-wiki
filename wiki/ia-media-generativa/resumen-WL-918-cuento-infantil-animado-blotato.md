# WL-918 — Tu cuento infantil animado en 3 minutos sin grabar (Blotato) (Javier Amblar)
![Thumbnail](https://i.ytimg.com/vi/M9fsioOI5O4/hqdefault.jpg)

- **Fuente original**: raw/ia-media-generativa/2025-03-25-tu-cuento-infantil-animado-en-3-minutos-sin-grabar-blotato.md (YouTube M9fsioOI5O4, canal Javier Amblar: Estrategia · IA · Negocio, 2025-03-25, es con subs automáticos, 16:25).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-media-generativa/**

## Qué es

Demo completa de **Blotato**, plataforma SaaS de creación y publicación automatizada de contenido para redes sin rostro (faceless): genera guion, imágenes, vídeo, voz y publica programado en varias redes. El presentador construye de cero un cuento infantil animado («príncipe conoce a princesa», gancho «dos personas de pueblos en guerra se enamoran», estilo barroco) y lo exporta en ~3 minutos.

## Conceptos clave

- **Pipeline en un solo producto**: prompt → **guion generado por IA** (con campos de estilo y gancho, tipo «CTA de 30 segundos») → **borrador/esqueleto** de línea de tiempo → escenas con imagen + texto + voz → render y descarga. Todo dentro de la web, sin herramientas externas.
- **Generación de imágenes con elección de modelo**: regenerar escena individual ofrece **Flux (Pro Ultra), Recraft, Ideogram y Luma**; cambiar de modelo cambia el estilo visual del resultado (demostrado con la misma escena barroca). También animación de entrada/salida por escena (fade, slide, escala) y biblioteca de stock (imágenes y vídeos buscables, p. ej. «gatos») para sustituir escenas.
- **Vídeo generativo**: además de imágenes estáticas, se puede generar vídeo por escena reutilizando el prompt de la imagen — ejemplo: escena de baile del cuento convertida en clip.
- **Voz**: catálogo de voces de **ElevenLabs** integrado, con controles de estabilidad, similaridad y exageración de estilo; genera el voice-over completo del guion.
- **Distribución automatizada**: pestañas de **remezcla** (adaptar un contenido al formato de Instagram/LinkedIn/Facebook — cada red con su estilo), **inspiración** (contenidos virales de referencia), **plantillas** de estilos virales prevalidados, y **calendario de publicación** programada conectado a las redes propias. El punto de venta: «no solo crea, publica».
- **Posicionamiento y precio**: creada por una creadora viral (la plataforma presume de estudiar las variables de viralidad); plan de entrada **$9/mes con recursos «ilimitados»** en 58 idiomas, prueba gratuita de 7 días.
- **Consejo transversal del canal**: si el objetivo es monetizar, no usar capas gratuitas en producción — el costo de calidad se traslada al producto final y la falla del proveedor barato se paga con la audiencia.

## Relacionado

- Par con el stack DIY de la wiki: donde FAV-419 arma RAG con piezas separadas, aquí todo está empaquetado — el eje open-source/SaaS repartido en [[resumen-FAV-419-rag-documentos-ollama-langchain-tutechguy]].
- Cruza con fuentes de ia-media-generativa sobre ElevenLabs, Flux y generación de imágenes/vídeo (la plataforma es agregadora de esos modelos).
- Tema «canal faceless con IA» típico del contenido de automatización de redes — candidata a cruzar en consolidación con cualquier fuente de growth/automatización de contenido.
