# Revisión de diseño — llm-wiki (ronda 2026-12-27)

Revisión **read-only** del código de este proyecto (`llm-wiki`, rama `master`) usando como
lista de especificaciones las dimensiones y el formato de
`d:\Desarrollo\apd-scrap\docs\PLAN_REVISION_DISENO.md` (SOLID/GRASP, arquitectura y
acoplamiento, manejo de errores, testabilidad, consistencia). No se modificó código,
tests ni configuración; esta nota es el único artefacto generado.

**Alcance de código revisado:** `site/scripts/{sync-content,pagefind-postbuild,check-links}.mjs`,
`scripts/ideacion-canal.py`, `.github/workflows/deploy-pages.yml`, `site/package.json`,
`site/quartz.config.ts`, `doc/{fusionar-playlists,vaciar-ver-mas-tarde}.js`,
`.atl/{descarga_playlist,fetch_yt,fetch_yt_asr,descarga_playlist_8M,reingreso_lote,check_yt,busca_playlist_codist,test_descarga_v2}.py`,
`.atl/{loop-salud.sh,scratch/*.py}`. Se excluyeron `site/quartz/` (upstream Quartz) y
`.tools/` (herramientas de terceros).

**Nota de método:** los subagentes `gentle-ai-explore` estaban sin cuota (429) en la
sesión, así que el relevamiento se hizo inline con evidencia `path:line`.

---

## Hallazgos

### H1 — El código operativo de ingesta YouTube (`.atl/`) está fuera de control de versiones

- **Dimensión:** Arquitectura / Entrega
- **Impacto:** Alta
- **Evidencia:** `.atl/.gitignore:1` (`*`); `git check-ignore -v .atl/descarga_playlist.py .atl/fetch_yt.py .atl/test_descarga_v2.py` → ignorados; único archivo `.atl` trackeado: `.atl/scratch/playlist-ver-mas-tarde.json` (`git ls-files .atl`); `protocolo-ingesta-youtube.md:37-38` documenta y ordena usar `.atl/descarga_playlist.py`, `.atl/fetch_yt.py` y `python .atl/test_descarga_v2.py`.
- **Problema:** El protocolo versionado depende de scripts que no están en el repo (por `.atl/.gitignore` con `*`): runner de descarga, extractor, fallback ASR, tests offline, scripts de reingreso.
- **Riesgo / consecuencia:** Pérdida de herramientas y protocolo no reproducible al limpiar el disco o clonar en otra máquina; los tests offline no pueden correr en CI; cambios sin historial.
- **Disposición:** Implementar
- **Justificación:** Evidencia directa; corrección acotada con allowlist (versionar solo código: `descarga_playlist.py`, `fetch_yt.py`, `test_descarga_v2.py`, etc.) manteniendo ignorados cookies, logs y scratch.
- **Etapa sugerida:** E1
- **Verificación:** `git ls-files .atl` lista los scripts operativos; `python .atl/test_descarga_v2.py` pasa en un checkout limpio; `cookies.txt`/logs siguen ignorados.

### H2 — `scripts/ideacion-canal.py` descarta silenciosamente las filas con dominio con `/`

- **Dimensión:** Errores / Consistencia
- **Impacto:** Media
- **Evidencia:** `scripts/ideacion-canal.py:25` (`FILA = re.compile(... | ([a-z-]+) \|)`), `:29-38` (`leer_fuentes` salta filas sin match), `:4` (docstring dice que cruza `wiki/dominios.md`, pero el script nunca lo lee); medido en `index.md`: 1.685 filas de catálogo, 110 con `/` en la columna dominio, 1.577 fuentes parseadas por el script (108 omitidas; p. ej. `| argentina/economia |`).
- **Problema:** El regex de dominio no acepta `/`, así que todas las filas de subdominio quedan fuera sin aviso; la docstring promete cruce con `dominios.md` que no existe en el código.
- **Riesgo / consecuencia:** El reporte de ideación subestima dominios y fuentes (108 filas menos) y no refleja el catálogo real; error-vs-vacío silencioso.
- **Disposición:** Implementar
- **Justificación:** Bug verificable con impacto directo en una herramienta de consulta; corrección mínima y testeable.
- **Etapa sugerida:** E2
- **Verificación:** Test que `leer_fuentes()` devuelve la misma cantidad de filas `^\| \[` que `index.md` (1.685/1.685) e incluye dominios con `/`; salida sin mojibake (ver H12).

### H3 — Scripts YouTube apuntan a un venv eliminado y fechas hardcodeadas

- **Dimensión:** Consistencia / Errores
- **Impacto:** Media
- **Evidencia:** `.atl/fetch_yt_asr.py:17-18` (`YTDLP = r"C:\Users\USER\AppData\Local\hermes\hermes-agent\venv\Scripts\yt-dlp"`, `PYVENV = ...`), `.atl/fetch_yt_asr.py:135` (`"- **Recopilado**: 2026-11-11"` fijo); `.atl/descarga_playlist_8M.py:22` (`PY = r"C:\Users\USER\AppData\Local\hermes\...\python.exe"`); contraste con `.atl/fetch_yt.py:21` (`YTDLP = sys.executable # antes: ejecutable del venv hermes (eliminado)`).
- **Problema:** Dos scripts conservan la ruta absoluta de Windows del venv hermes que ya no existe; `fetch_yt_asr.py` además escribe siempre la fecha de recopilación 2026-11-11 en vez de la fecha real.
- **Riesgo / consecuencia:** Los fallbacks de transcripción por audio/ASR y los scripts legacy fallan al invocarse; si llegaran a correr, los raws quedan con fecha incorrecta.
- **Disposición:** Implementar
- **Justificación:** Deuda concreta y acotada; primero decidir si `fetch_yt_asr.py` sigue vigente (si sí, usar `sys.executable -m yt_dlp` y `date.today()`; si no, retirar el archivo junto con `descarga_playlist_8M.py`/`reingreso_lote.py` obsoletos).
- **Etapa sugerida:** E2
- **Verificación:** Grep sin rutas `C:\Users\...\hermes`; smoke test de `fetch_yt_asr.py --help`/import sin error de ruta; test de que la fecha de recopilación es la del día.

### H4 — CI no reacciona a cambios de `index.md` y no ejecuta validaciones

- **Dimensión:** Testabilidad / Entrega
- **Impacto:** Media
- **Evidencia:** `.github/workflows/deploy-pages.yml:6-9` (paths: `wiki/**`, `site/**`, workflow), `:24-44` (solo `npm ci`, sync, build, audit anti-fuga); `site/scripts/sync-content.mjs:45-66` lee `index.md` raíz para descripciones; `site/scripts/check-links.mjs:33-35` imprime rotos sin `process.exit(1)` y depende de cwd `"public"` (`:5`); `site/package.json:17,19` define `check` (tsc+prettier) y `test` (tsx) pero el workflow no los invoca; `.atl/test_descarga_v2.py` tampoco corre en CI.
- **Problema:** Un cambio solo en `index.md` (descripciones de portada/búsqueda) no dispara rebuild; además el CI no corre chequeos disponibles ni falla por enlaces rotos.
- **Riesgo / consecuencia:** Deploy con descripciones viejas; regresiones de scripts/config pasan sin detectarse; `check-links.mjs` es código muerto en la práctica.
- **Disposición:** Implementar
- **Justificación:** Contrato de despliegue y red de regresión; cambios acotados en workflow y script.
- **Etapa sugerida:** E3
- **Verificación:** `check-links.mjs` devuelve exit 1 con un enlace roto inyectado en un dir temporal y 0 sin rotos; workflow incluye `index.md`, `npm run check`, `npm test`, `node scripts/check-links.mjs` (con dependencia del build) y el test offline de descarga cuando H1 esté versionado.

### H5 — `pagefind-postbuild.mjs` descarga Pagefind sin fijar versión y adivina `baseUrl` por regex

- **Dimensión:** Consistencia / Entrega
- **Impacto:** Media
- **Evidencia:** `site/scripts/pagefind-postbuild.mjs:51` (`execSync("npx --yes pagefind --site public", ...)`), `:55-56` (`config.match(/baseUrl:\s*"([^"]+)"/)`, fallback silencioso `BASE = "/"`); `site/package.json` no declara `pagefind` en dependencias ni script.
- **Problema:** El build baja la última versión de Pagefind por `npx` (fuera de `package-lock.json`) y el `baseUrl` del sitio se extrae con regex del fuente TypeScript con degradación silenciosa a raíz.
- **Riesgo / consecuencia:** Builds no reproducibles y dependientes de red/registro; si cambia el formato de `quartz.config.ts`, la búsqueda queda apuntando a `/pagefind/pagefind.js` y se rompe sin error de build.
- **Disposición:** Implementar
- **Justificación:** Dos acoplamientos frágiles con corrección acotada.
- **Etapa sugerida:** E4
- **Verificación:** `pagefind` fijado en `devDependencies`/lock y ejecutado desde `node_modules/.bin`; si no se puede resolver `baseUrl`, el script falla con mensaje explícito en vez de usar `/`.

### H6 — Reglas anti-fuga duplicadas e inconsistentes en `sync-content.mjs`

- **Dimensión:** Errores / Seguridad (frontera de publicación)
- **Impacto:** Media
- **Evidencia:** `site/scripts/sync-content.mjs:22-29` (`isForbidden`: segmentos `raw`, `.atl`, `odd` y archivo `log.md`), `:75-82` (`sanitizeRawLinks`: regex propia para `raw/`, `.atl/`, `odd/`, sin `log.md`), `:257-270` (auditoría: href/src con regex propia sin `log.md`; texto sólo busca `raw/` y no `odd/`, `.atl/` ni `log.md`).
- **Problema:** La regla dura anti-fuga está implementada tres veces con criterios distintos; `log.md` se excluye al copiar pero no se neutraliza ni audita en referencias.
- **Riesgo / consecuencia:** Deriva de reglas = fuga potencial de `log.md` o texto de rutas internas (`odd/`, `.atl/`) sin que la auditoría la detecte; el test de fuga no prueba todos los casos.
- **Disposición:** Implementar
- **Justificación:** Frontera de privacidad crítica del sitio público; unificar en un helper y tests evita regresiones.
- **Etapa sugerida:** E4
- **Verificación:** Tests de `isForbiddenReference` para `raw/`, `.atl/`, `odd/`, `log.md` (enlaces y texto); `audit` falla si se cuela cualquiera de ellos.

### H7 — Política de errores opuesta en `sync-content.mjs` (descripciones silenciosas vs crash)

- **Dimensión:** Errores
- **Impacto:** Media
- **Evidencia:** `site/scripts/sync-content.mjs:45-56` (`parseIndexDescriptions`: `catch { return map }` con comentario "degradación silenciosa"), `:107-110` (`buildIndex`: `fs.readFileSync(WIKI/dominios.md)` sin try/catch).
- **Problema:** Si falta o no se puede leer `index.md`, el build sigue con 0 descripciones; si falta `wiki/dominios.md`, el build explota con excepción cruda de Node.
- **Riesgo / consecuencia:** El catálogo de descripciones (usado por búsqueda y portada) puede desaparecer sin señal; falla en el otro archivo da un error poco claro.
- **Disposición:** Implementar
- **Justificación:** Error-vs-vacío inconsistente en el mismo script de build; corrección mínima.
- **Etapa sugerida:** E4
- **Verificación:** Test con `index.md` ausente/vacío que falla con mensaje explícito (o warning fatal según decisión) y con `dominios.md` ausente con error legible.

### H8 — Runner `.atl/descarga_playlist.py`: parser manual frágil y logger global

- **Dimensión:** Errores / Testabilidad
- **Impacto:** Media
- **Evidencia:** `.atl/descarga_playlist.py:94-113` (`parse_args`: flags desconocidos entran como posicionales; en `--budget` sin valor, `v = argv[i]` en `:106` lanza `IndexError` y no devuelve uso/exit 9 documentado), `:79-84` (`log()` usa global `logf`), `:312-318` (`main()` abre `logf` y concentra ~270 líneas con múltiples `sys.exit`).
- **Problema:** Validación de CLI incompleta y estado global de logging; la lógica sólo se puede probar mediante subprocesos (lo que ya hace `test_descarga_v2.py`).
- **Riesgo / consecuencia:** Errores de invocación confusos (stacktrace en vez de ayuda); tests unitarios difíciles; el script es el núcleo del protocolo de ingesta.
- **Disposición:** Implementar
- **Justificación:** Acotado: validar opciones/valores faltantes y pasar logger/estado explícitamente o extraer funciones puras; preservar códigos de salida documentados.
- **Etapa sugerida:** E5
- **Verificación:** `python .atl/descarga_playlist.py --budget` falla con uso/exit 9 y sin traceback; flag desconocido rechazado; `test_descarga_v2.py` sigue 18/18.

### H9 — Duplicación de lógica de ingesta YouTube entre scripts `.atl`

- **Dimensión:** Consistencia / SOLID
- **Impacto:** Media
- **Evidencia:** `slugify` duplicado en `.atl/descarga_playlist.py:89`, `.atl/descarga_playlist_8M.py:35`, `.atl/reingreso_lote.py:24`; `fmt_ts` y `blockify` casi idénticos en `.atl/fetch_yt.py:156-198` y `.atl/fetch_yt_asr.py:57-90`; encabezado/markdown de raw duplicado en `fetch_yt.py:212-236` y `fetch_yt_asr.py:118-137`.
- **Problema:** Reglas de agrupación de transcripción, slugs y cabecera de raw viven en copias separadas; además conviven scripts legacy (`descarga_playlist_8M.py`, `reingreso_lote.py`, `busca_playlist_codist.py`) superpuestos con el runner v2.
- **Riesgo / consecuencia:** Cambios de formato de raw o de agrupación [mm:ss] aplicados en un script no llegan al otro; mantenimiento x3.
- **Disposición:** Implementar
- **Justificación:** Extracción a módulo común acotada, una vez versionados los scripts (H1); retirar legacy que ya no use el protocolo.
- **Etapa sugerida:** E5
- **Verificación:** Un solo `slugify`, `fmt_ts`, `blockify` importados; `test_descarga_v2.py` verde y test de `blockify` sobre fixtures existentes.

### H10 — Restos muertos en `.atl/fetch_yt.py`

- **Dimensión:** Consistencia
- **Impacto:** Baja
- **Evidencia:** `.atl/fetch_yt.py:179` (`for sn in fetched if False else snippets:` — expresión con rama muerta), `:48-51` (`try: cmd += [...] except Exception: pass` sobre un append que no lanza), `:95-118`/`:216` (`ytdata` se parsea en `get_player_response` y no se usa).
- **Problema:** Código de depuración/legado que confunde la lectura y sugiere comportamiento inexistente.
- **Riesgo / consecuencia:** Mantenimiento; sin efecto funcional hoy.
- **Disposición:** Implementar (limpieza junto con E5)
- **Justificación:** Bajo riesgo, mismo módulo de la etapa de consolidación.
- **Etapa sugerida:** E5
- **Verificación:** Suite offline y smoke de `fetch_yt.py --out` con stub pasan tras la limpieza.

### H11 — `doc/vaciar-ver-mas-tarde.js` cuenta como removidos los elementos salteados

- **Dimensión:** Errores
- **Impacto:** Baja
- **Evidencia:** `doc/vaciar-ver-mas-tarde.js:113-121` (`removeResilient` devuelve `false` para el ítem problemático), `:149-152` (`if (ok === null) ...` nunca contempla `false` y luego `removed += batch.length`).
- **Problema:** Ante un ítem que falla y se saltea, el contador `removed` igual suma el lote completo; el resultado final reportado sobreestima lo removido.
- **Riesgo / consecuencia:** Reporte engañoso en una herramienta de consola manual; la UI/F5 es la verificación real declarada por el propio script.
- **Disposición:** Solo documentar
- **Justificación:** Script de consola de uso puntual (vaciado WL ya ejecutado, `protocolo-ingesta-youtube.md:118`); el costo de tocarlo no se justifica hasta que se reutilice.
- **Etapa sugerida:** N/A
- **Verificación:** N/A

### H12 — Salida UTF-8 sin guard en `scripts/ideacion-canal.py` (Windows)

- **Dimensión:** Consistencia
- **Impacto:** Baja
- **Evidencia:** `scripts/ideacion-canal.py:83-99` imprime títulos con acentos directamente; ejecución observada en Windows mostró mojibake (`ingenier�a`, `As� se programa`). Contraste: `.atl/fetch_yt.py:17-18` y `.atl/descarga_playlist.py:84-88` sí reconfiguran stdout/fallback ASCII.
- **Problema:** El script no normaliza la codificación de salida en consolas Windows.
- **Riesgo / consecuencia:** Títulos ilegibles en la salida del reporte.
- **Disposición:** Implementar (junto con H2)
- **Justificación:** Corrección de una línea y consistente con el resto de los scripts.
- **Etapa sugerida:** E2
- **Verificación:** Ejecución con `PYTHONIOENCODING=cp1252` no lanza excepción y muestra texto legible/escapado.

---

## Matriz resumen

| ID | Hallazgo | Dimensión | Impacto | Disposición | Etapa |
| --- | --- | --- | --- | --- | --- |
| H1 | Scripts operativos `.atl/` fuera de Git | Arquitectura/Entrega | Alta | Implementar | E1 |
| H2 | `ideacion-canal.py` omite dominios con `/` (108 filas) | Errores | Media | Implementar | E2 |
| H3 | `fetch_yt_asr.py`/`8M` con venv hermes eliminado y fecha fija | Consistencia/Errores | Media | Implementar | E2 |
| H4 | CI no dispara con `index.md` ni corre check/tests/links | Testabilidad/Entrega | Media | Implementar | E3 |
| H5 | `pagefind` sin versión fijada y `baseUrl` por regex con fallback `/` | Consistencia/Entrega | Media | Implementar | E4 |
| H6 | Reglas anti-fuga duplicadas e inconsistentes | Errores/Seguridad | Media | Implementar | E4 |
| H7 | `sync-content.mjs`: descripciones silenciosas vs crash de dominios | Errores | Media | Implementar | E4 |
| H8 | Parser manual frágil y logger global en runner de descarga | Errores/Testabilidad | Media | Implementar | E5 |
| H9 | Duplicación `slugify`/`fmt_ts`/`blockify` entre scripts `.atl` | Consistencia/SOLID | Media | Implementar | E5 |
| H10 | Código muerto en `fetch_yt.py` | Consistencia | Baja | Implementar | E5 |
| H11 | Conteo engañoso en `vaciar-ver-mas-tarde.js` | Errores | Baja | Solo documentar | N/A |
| H12 | Salida UTF-8 sin guard en `ideacion-canal.py` | Consistencia | Baja | Implementar | E2 |

Dimensiones sin hallazgos nuevos: los scripts del sitio están razonablemente separados
(`sync-content`, `pagefind-postbuild`, `check-links`); `check-links.mjs` y
`test_descarga_v2.py` existen como red de verificación (aunque no estén cableados al CI,
ver H4); el workflow tiene permisos mínimos (`contents: read`, `pages: write`,
`id-token: write`) y concurrencia configurada.

---

## Plan de etapas propuesto (pendiente de confirmación)

Cada etapa se cierra con verificación observada, informe y pausa hasta nueva confirmación.

1. **E1 — Versionar el código operativo de ingesta:** H1. Archivos: `.atl/.gitignore` (allowlist de scripts), alta en git de `.atl/*.py` operativos y `.atl/loop-salud.sh` si se conserva. Verificación: `git ls-files .atl`, `python .atl/test_descarga_v2.py` desde checkout limpio; runtime (cookies, logs, scratch grande) sigue ignorado.
2. **E2 — Herramientas Python sanas:** H2, H3, H12. Archivos: `scripts/ideacion-canal.py`, `.atl/fetch_yt_asr.py`, `.atl/descarga_playlist_8M.py` (corregir o retirar). Verificación: test de conteo 1685/1685 filas y dominios con `/`, grep sin rutas hermes, salida UTF-8 en Windows.
3. **E3 — CI útil:** H4. Archivos: `.github/workflows/deploy-pages.yml`, `site/scripts/check-links.mjs`. Verificación: check-links con exit 1 ante enlace roto inyectado y 0 limpio; workflow incluye `index.md`, `npm run check`, `npm test`, check-links y test offline.
4. **E4 — Build del sitio robusto:** H5, H6, H7. Archivos: `site/scripts/sync-content.mjs`, `site/scripts/pagefind-postbuild.mjs`, `site/package.json`. Verificación: Pagefind fijado y offline; matcher único anti-fuga con tests de `raw/`, `.atl/`, `odd/`, `log.md`; error explícito ante `index.md`/`dominios.md` faltantes.
5. **E5 — Consolidar scripts `.atl`:** H8, H9, H10. Archivos: `.atl/descarga_playlist.py`, `.atl/fetch_yt.py`, `.atl/fetch_yt_asr.py`, módulo común nuevo. Verificación: `test_descarga_v2.py` verde; parser valida flags/valores faltantes; un solo `slugify`/`fmt_ts`/`blockify`; sin código muerto.

## Estado

- Revisión: **completa** (read-only; sin cambios de código).
- Implementación: **no iniciada**; requiere confirmación de etapas.
- Próximo paso: confirmar etapas (o descartar/mover a solo documentar hallazgos) para ejecutar E1–E5 con pausa entre cada una.
