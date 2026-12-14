# llm-wiki — wiki de conocimiento personal

Wiki de conocimiento construida con el patrón **LLM Wiki** (estilo Karpathy): un corpus de fuentes
(videos de YouTube, artículos, notas) que un LLM procesa en resúmenes estructurados, páginas de
concepto, entidades y mapas de conocimiento. El resultado es una base acumulativa que el propio
usuario consulta y que crece con cada ingesta.

**Sitio público**: https://joriza.github.io/llm-wiki/ — construido con [Quartz 4](https://quartz.jzhao.xyz/),
con búsqueda, grafo, backlinks y navegación por dominios.

## Organización

| Carpeta | Contenido |
|---|---|
| `raw/` | Fuentes originales (transcripciones, notas). **Fuente de verdad — nunca se modifica ni se publica.** |
| `wiki/` | Páginas Markdown mantenidas por el agente: un resumen por fuente (`resumen-*.md`), páginas de concepto, entidades, hubs y mapas. |
| `wiki/<dominio>/` | Un dominio = un tema emergente de las fuentes (30 dominios: `ia-local/`, `agentes-de-codigo/`, `electromecanica/`, `historia-global/`, …). |
| `wiki/hubs/`, `wiki/entidades/`, `wiki/mapas/` | Páginas de aterrizaje y ejes transversales. |
| `index.md` | Catálogo completo: una fila por fuente (título + descripción + dominio). |
| `site/` | Sitio Quartz 4 (sincroniza `wiki/` → `site/content/` vía `site/scripts/sync-content.mjs`). |
| `odd/` | Documentos de seguimiento del flujo de trabajo del agente (no se publica). |

## Números actuales

- **~1.469 fuentes procesadas** en **30 dominios**, más páginas de concepto, entidades, hubs y mapas.
- Cada resumen cita su archivo original de `raw/` (la cita viaja como texto; el sitio nunca expone `raw/`).

## Cómo se alimenta la wiki

1. **Ingesta** (una fuente por vez, o por lotes bajo orden expresa): se lee la fuente de `raw/`,
   se escribe el resumen en `wiki/<dominio>/`, se actualiza `index.md` y `log.md`, y se comitea.
2. **Consolidación** (tras lotes): páginas de concepto/entidad, referencias cruzadas, contradicciones.
3. **Consulta**: las respuestas salen solo de las páginas de `wiki/` e `index.md` — el LLM no
   relee fuentes crudas ni rellena con conocimiento general.
4. **Lint**: contradicciones, huérfanos, enlaces rotos y taxonomía de dominios (unión/división).

Los dominios **no** están predefinidos: surgen de las fuentes y se registran en `wiki/dominios.md`.
Los videos de YouTube se ingestan bajo un protocolo propio (`protocolo-ingesta-youtube.md`).

## Publicación

Push a `master` → GitHub Actions (`site/.github/../../.github/workflows/deploy-pages.yml`):
sincroniza contenido, compila Quartz, ejecuta una auditoría anti-fuga (garantiza que `raw/`,
`log.md` y archivos internos no se publiquen) y despliega a GitHub Pages.

---
Todo el contenido de `wiki/` es un aporte de resúmenes e intereses personales al público en general.
