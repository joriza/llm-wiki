# Xavier Mitjana

- **Tipo**: página de entidad (persona/creador de contenido).
- **Dominio**: `ia-uso-practico/`.
- **Actualizado**: 2026-11-11.
- **Fuentes**: 5 resúmenes de la playlist «IA-Recursos» (2025-06-27 a 2026-09-27).

## Identidad

Creador de contenido español especializado en **IA gratuita, local y open source** (canal principal «Xavier Mitjana» y sub-canal técnico «Xavier Mitjana - Lab»). Su eje reivindicativo constante: ejecutar modelos en el propio ordenador — «privacidad total, personalización e independencia», al nivel de las herramientas de pago. Argumento distintivo: la **privacidad legal**, no solo la preferencia — citando a Sam Altman, advierte que las conversaciones en la nube «no están protegidas por ninguna ley» y pueden entregarse judicialmente (resumen-todas-las-herramientas).

## Temas recurrentes

1. **IA local completa** (LM Studio, Ollama, ComfyUI; Gemma, Qwen, FLUX, Wan): transcripción de documentos, generación de imagen con texto legible, RAG sobre documentos largos, razonamiento con validación por juez externo, vibe coding con Qwen3-Coder (resumen-todas-las-herramientas).
2. **Modelos de imagen abiertos y su fine-tuning**: coberturas de los pesos abiertos de FLUX.1 Kontext Dev (edición por instrucciones, LoRAs de acción entrenados con pares entrada→salida) (resumen-automatiza-tareas, Lab) y de Ideogram (LoRA de identidad con ~20-30 fotos propias vía Ostris AI Toolkit) y LTX 2.3 (vídeo con hoja de referencias) (resumen-entrena-tu-propia-ia).
3. **Novedades Google** desde su ángulo de productividad: NotebookLM vinculado a Gemini y Gems, tablas exportables a Sheets, Gemini 3 Flash en visión y como agente navegador en Antigravity (resumen-google-dispara).
4. **Tesis de la especialización**: «un modelo especializado puede rendir mejor que uno mucho más grande» (MedGemma 4B 80 % vs. GPT-4 69 % en diagnóstico por imagen) — antes que pelearse con el modelo mayor, entrenar uno pequeño para tu tarea (resumen-entrena-tu-propia-ia).
5. **Del prompt al método de uso** (2026): el prompt es «la parte menos importante»; lo que decide la calidad es el contexto, el criterio comprobable y el nivel de automatización. Escalera de tres niveles (herramienta → encargo con contexto persistente en Projects/Gems → sistemas proactivos como el agente Spark de Gemini, que cruza 42 documentos de Drive y produce informe y cuadro de mando solo), más la idea de la **LLM wiki** de Karpathy (la IA se monta su propia Wikipedia privada en Obsidian) (resumen-asi-se-usa-la-ia-en-2026). Curiosidad: aquí recomienda probar una herramienta **de pago** al menos un mes — el punto donde su tesis gratuita cede ante la calidad (divergencia interna de su propio discurso).

## Prácticas declaradas en sus fuentes

- Valida respuestas de modelos locales con **un LLM juez externo** (GPT-5 evaluando «precisión, no estilo») (resumen-todas-las-herramientas); en 2026 lo generaliza como **criterio comprobable**: condiciones verificables (longitud, fecha, prohibiciones) que el modelo audita solo, dejando lo subjetivo (tono) al humano — «la versión no programador del spec-driven development» (resumen-asi-se-usa-la-ia-en-2026). Ver [[evaluacion-de-llms]].
- Regla de dataset para LoRAs: «basura dentro, basura fuera» — pocas fotos malas arruinan el entrenamiento (resumen-entrena-tu-propia-ia).
- Sus guías excluyen de la síntesis los patrocinios recurrentes (HP, Freepik, HubSpot, Nexos.ai, Hostinger), registrados como tales en cada resumen.

## Fuentes procesadas en la wiki de este autor

- [[resumen-todas-las-herramientas-ia-gratis-ilimitadas-xavier-mitjana]] (2025-09-07, canal principal).
- [[resumen-automatiza-tareas-edicion-imagenes-flux-kontext-dev-xavier-mitjana-lab]] (2025-06-27, sub-canal Lab).
- [[resumen-google-dispara-tu-productividad-novedad-xavier-mitjana]] (2025-12-21).
- [[resumen-entrena-tu-propia-ia-gratis-xavier-mitjana]] (2026-06-28).
- [[resumen-asi-se-usa-la-ia-en-2026-olvida-los-prompts-xavier-mitjana]] (2026-09-27).

## Véase también

- [[generacion-local-de-imagenes]] — el hilo técnico donde más fuentes de este autor se cruzan.
- [[agentes-de-codigo]] — su demo de vibe coding local con Qwen3-Coder y el agente Spark como nivel 3 de su escalera.
- [[evaluacion-de-llms]] — el LLM juez y el criterio comprobable que sus guías aplican.
**Actualización 2026-11-16 (consolidación T61)**: WL-349 ([[resumen-WL349-gemini-profesor-ia-xavier-mitjana]], ia-uso-practico/ — demo de tutor Gemini por voz (nombre de modelo según ASR, no verificado): deberes, app de un prompt con infografías, mini-apps en caliente y tutor dentro de Premiere con corrección de ruta en vivo; patrocinio Manus excluido). Consistente con su registro de demo-first; cruces WL-299 y [[delegacion-cognitiva-ia]].

**Actualización 2026-11-28 (consolidación T37 — tramo 110, WL-786, 3.ª fuente WL)**: [[resumen-WL786-usos-ia-2027-xavier-mitjana]] (ia-uso-practico/) — 15 casos reales en 3 niveles (imaginar → entender → construir) con honestidad inusual para el formato: tres matices declarados (el coste real: 8 h de Fable ≈ 550 $ a precio API; el ojo del oficio que ve fallos que tú no ves; comprobar en el mundo real) y la salvedad de los mecánicos sobre el Jeep de Zulali (Claude Code + Arduino de 3 $: aprobar la ITV ≠ arreglar el motor). Caso bisagra: el profesor Daniel, no programador, con su web de proyecciones cartográficas — «lo difícil ya no es saber hacerlo, es tener la idea relevante para tu trabajo». Continúa la línea 2026 del autor (del prompt al método, demo-first, agentes) y cruza [[agentes-de-codigo]] (Claude Code/Codex, Whiteboards/Meetings) y [[delegacion-cognitiva-ia]]. Título clickbait declarado con contenido real; patrocinio Mammoth excluido.

## Actualización 2026-12-05 (consolidación T66 relevo 3 — tramo 109, WL-771/772, 4.ª y 5.ª fuentes WL)

WL-771 ([[resumen-WL771-agente-carpeta-15-minutos-xavier-mitjana]], agentes-de-codigo/): agente de carpetas en 15 minutos sin programar — el mismo demo-first del canal, ahora en el territorio agentes-carpetas (organización de archivos por reglas). WL-772 ([[resumen-WL772-anthropic-skills-seis-niveles-xavier-mitjana]], agentes-de-codigo/): los ingenieros de Anthropic «ya no crean agentes, hacen esto» — Skills en seis niveles de capacidad. El canal entra de lleno en [[agentes-de-codigo]] (par agentes-carpetas ×2 con WL-772, afín a [[llm-wiki]] y [[agentes-de-codigo]]).
