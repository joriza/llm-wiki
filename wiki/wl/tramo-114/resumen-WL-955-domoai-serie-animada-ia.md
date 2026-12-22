# WL-955 — La IA que hace tu SERIE de dibujos animados (DomoAI) (Javier Amblar: Estrategia · IA · Negocio)

![Thumbnail](https://i.ytimg.com/vi/hhQaeBhTsgo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-31-la-ia-que-hace-tu-serie-de-dibujos-animados-domoai.md (YouTube hhQaeBhTsgo, canal Javier Amblar: Estrategia · IA · Negocio, 2026-08-31, ES con subs automáticos, 23:01).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto ia-media-generativa/** — tutorial de producción de series animadas con IA (personajes consistentes, escenas, voz).

## Qué es

Tutorial práctico de creación de una serie animada educativa (profesor que explica cómo se construyeron las pirámides de Egipto) usando **DomoAI**: de los character sheets a las escenas con voz, mostrando costes de créditos y trucos de flujo de trabajo.

## Conceptos clave

- **Character reference**: se sube el personaje una vez y se mantiene idéntico en todas las generaciones — la clave para que el resultado «se vea como serie» (el mismo profesor en todos los episodios). DomoAI además está especializado en estilos de animación (varios de anime, «fusion» hiperrealista) y permite convertir vídeo propio en animación.
- **Flujo de producción**: 1) character sheets de todos los personajes (profesor, faraón, obrero, capataz); 2) escenarios sin personas (si se mezclan, el modelo «forma un escándalo»); 3) imágenes intermedias combinando personaje + escenario; 4) vídeo con **Omni Reference** (hasta 50 referencias: imágenes, audios, vídeos) sobre el modelo de vídeo Sidans 2.5.
- **Economía de créditos — «prueba en barato, genera en caro»**: iterar en imágenes (barato) antes que regenerar vídeo (530 créditos por escena a 720p, 250 a 480p); el audio se genera aparte para no repetir la escena por una letra mal dicha. El **modo relax** (cola gratuita, disponible en planes estándar y pro) permite generar mucho gratis a cambio de tiempo; no siempre aparece disponible.
- **Detalles operativos**: generación de imagen ~10 min por lote de 4; vídeo 4–5 min por escena de 17–18 s; el audio admite **emociones** (alegre, enojado, «emocionado, aguantando las lágrimas pero firme») que enriquecen la interpretación; se puede escanear la propia voz para generar la de los personajes; upscale a 4K al final.
- **Usos**: vídeos educativos infantiles, historia, Biblia, ciencia — un nicho de negocio ya activo en YouTube; las escenas se encadenan «casi infinitamente» para hacer episodios largos.

## Relacionado

- Par con WL-954 (Minimax H3 / streaming infinito): la misma tecnología de vídeo generativo en modo producción bajo demanda vs. emisión continua.
- Cruza con ia-uso-practico: prompts redactados con Claude y en inglés «por cómo están entrenados los modelos».
