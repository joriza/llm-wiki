# Arneses de agentes (harness): el valor alrededor del modelo

- **Tipo**: página de concepto (transversal: agentes-de-codigo).
- **Creada**: 2026-12-19 (consolidación tramo 114).

## La idea

El hallazgo central del tramo: **el mismo modelo puntúa distinto según el arnés** — DeepSeek V4.1 pasa de 65,6% a 74,2% cambiando solo de harness, casi 9 puntos sin reentrenar ([[resumen-WL-1220-deepseek-harness-arnes-agentes]]). El arnés (prompt, guardrails, memoria, tools, subagentes, flujo) es una capa de valor que se mueve y disputa:

- **Arneses que aprenden**: Harness² de Google — agentes que reescriben sus 8 piezas con el modelo congelado, bucle propose-probe-compose (+11,5 pts WorkBench) ([[resumen-WL-1200-google-harness-2-agentes-que-aprenden-solos]]).
- **Arneses de uso**: Pi (minimalista, ~40 APIs, todo con extensiones TS) ([[resumen-WL-1186-agente-codigo-medida-pi-fazt]]), Kimchi (multi-modelo con enrutado barato-planear/caro-codear) ([[resumen-WL-1189-vibecoding-kimchi-kimi-glm-minimax-pelado-nerd]]), Gentle Shell (ODD con specs, 3 roles en background, verify solo-lectura) ([[resumen-WL-1247-vod-gentle-shell-novedades]]), RSC como metarnés instalable sobre cualquier agente ([[resumen-WL-1098-programar-agentes-ia-2026-rsc]]).
- **El stack diario** que combina harnesses, skills y MCPs como infraestructura de trabajo ([[resumen-WL-999-stack-ia-programar-fazt]]) y el dato de mercado: empresa-de-una-persona de 4% a 10,5% vía agentes ([[resumen-WL-1193-stack-overflow-2026-devs]]).

## Contraste en el corpus

La voz crítica del mismo tramo: harness engineering como posible procrastinación disfrazada — percepción de +20% de velocidad vs −19% medido con 16 devs; borrar toda personalización cada 6 meses ([[resumen-WL-964-sobreingenieria-ia]]). El arnés importa, pero la medición manda.

## Cruces

- Página matriz del tema: [[agentes-de-codigo]]; el caso DeepSeek en [[deepseek-harness]]; multiplexores en [[multiplexores-agentes]].
- Metodologías que viven dentro del arnés: [[odd-metodologia]], [[spec-driven-development]].
- El costo del contexto como límite físico del arnés: [[memoria-jerarquica-inferencia]].
