# WL-804 — Unstructured vs Docling vs LlamaParse: comparativa real para procesar documentos con IA
![Thumbnail](https://i.ytimg.com/vi/N2vUe7LCRXs/hqdefault.jpg)

- **Fuente original (raw)**: `raw/ia-uso-practico/2025-10-24-unstructured-vs-docling-vs-llamaparse-comparativa-real-para-procesar-documentos-.md`
- **Video**: https://www.youtube.com/watch?v=N2vUe7LCRXs
- **Canal**: Aritz Jaber (1.ª fuente del canal)
- **Publicado**: 2025-10-24 · **Duración**: 13:01 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: ia-uso-practico/ (RAG/procesamiento de documentos)

## Qué trata

Comparativa práctica de 3 librerías de parsing de documentos (el «primer paso crítico» de un RAG o chatbot empresarial: si el modelo no entiende el documento, falla todo), probadas sobre 2 casos de prueba — un PDF «con de todo» (fotos, títulos, logos) y una foto de un albarán con tablas.

## Contenido

- **Unstructured** (la más madura y simple): 3 modalidades — `pip install` local, Docker y API de pago en la nube. Soporta un buen puñado de formatos (los de vídeo/audio solo en la API de pago). Resultado: PDF de 6 páginas → poco texto extraído; foto del albarán → pobre. Exporta a JSON y Markdown (`elements_to_md`). Contras declarados: lento con PDFs grandes y la peor calidad de las tres — aunque siempre mejor que un extractor de texto a mano.
- **Docling** (impulsada por la comunidad de Hugging Face; ASR «Hacking Face»): local y gratuita; soporta más formatos, incluido audio nativo sin API externa; interpreta jerarquía de texto, fórmulas y código de programación; exporta a Markdown/HTML/etc. Resultado: extrae más texto y con más sentido; detecta la tabla del albarán y la reconstruye (con ruido: «un montón de líneas» de más). Más rica pero «más pesada».
- **LlamaParse** (el parser de LlamaIndex): enfoque distinto — no solo heurística/visión, sino un LLM que reconstruye contenido y estructura con comprensión real del documento; permite definir la estructura esperada del documento; clientes «tochos» citados (Michelin, Pepsi, Salesforce, Intel). **Sin versión gratuita** — solo pago. Resultado: «una brutalidad» — con el LLM de visión + reestructurador, la mejor salida de la comparativa (tabla y foto bien resueltas).
- **Veredicto final del autor**: rápido y sencillo → Unstructured; buena calidad sin pagar → **Docling** (ganadora por relación calidad/precio); la máxima calidad sin mirar coste → LlamaParse.

## Notas críticas

- Comparativa con demos en vivo (errores de copia-paste incluidos); veredicto matizado por caso de uso — honesto. Sin patrocinios de terceros; el ASR «Hacking Face»=Hugging Face normalizado solo aquí.

## Cruces

- Cruza el dominio `ia-uso-practico` (RAG, parsing), el hub de agentes ([[agentes-de-codigo]] — parsing como tool de ingesta para agentes) y [[delegacion-cognitiva-ia]] tangencial; Docling/Unstructured como piezas self-hosted afines al hilo IA local. Candidata para consolidación: «parsing de documentos para RAG» (×1).
