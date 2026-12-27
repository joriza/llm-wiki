# Implementación revisión de diseño — llm-wiki (2026-12-27)

Implementa las etapas E1–E5 del plan `odd/tasks/revision-diseno-llm-wiki-2026-12-27.md` (H1–H12).
H11 queda solo documentado (sin cambio de código), según el plan.

## Specs

- S1 (H1): `git ls-files .atl` lista los scripts operativos; `python .atl/test_descarga_v2.py` pasa en un checkout limpio; `cookies.txt`/logs siguen ignorados.
- S2 (H2): Test que `leer_fuentes()` devuelve la misma cantidad de filas `^\| \[` que `index.md` (1.685/1.685) e incluye dominios con `/`.
- S3 (H12): Ejecución con `PYTHONIOENCODING=cp1252` no lanza excepción y muestra texto legible/escapado.
- S4 (H3): Grep sin rutas `C:\Users\...\hermes`; smoke test de `fetch_yt_asr.py --help`/import sin error de ruta; test de que la fecha de recopilación es la del día.
- S5 (H4): `check-links.mjs` devuelve exit 1 con un enlace roto inyectado en un dir temporal y 0 sin rotos; workflow incluye `index.md`, `npm run check`, `npm test`, `node scripts/check-links.mjs` (con dependencia del build) y el test offline de descarga cuando H1 esté versionado.
- S6 (H5): `pagefind` fijado en `devDependencies`/lock y ejecutado desde `node_modules/.bin`; si no se puede resolver `baseUrl`, el script falla con mensaje explícito en vez de usar `/`.
- S7 (H6): Tests de `isForbiddenReference` para `raw/`, `.atl/`, `odd/`, `log.md` (enlaces y texto); `audit` falla si se cuela cualquiera de ellos.
- S8 (H7): Test con `index.md` ausente/vacío que falla con mensaje explícito (o warning fatal según decisión) y con `dominios.md` ausente con error legible.
- S9 (H8): `python .atl/descarga_playlist.py --budget` falla con uso/exit 9 y sin traceback; flag desconocido rechazado; `test_descarga_v2.py` sigue 18/18.
- S10 (H9): Un solo `slugify`, `fmt_ts`, `blockify` importados; `test_descarga_v2.py` verde y test de `blockify` sobre fixtures existentes.
- S11 (H10): Suite offline y smoke de `fetch_yt.py --out` con stub pasan tras la limpieza.
- S12 (H11): Solo documentar: `doc/vaciar-ver-mas-tarde.js` cuenta como removidos los ítems salteados; no se modifica.

## Tasks

- T1 — S1 — E1 versionar código operativo `.atl/` — route inline — commit b9c48c3df
- T2 — S2,S3,S4 — E2 herramientas Python sanas — route worker — commit bc20c5018
- T3 — S5 — E3 CI útil — route worker — commit 37f2682c6 (+fixes posteriores)
- T4 — S6,S7,S8 — E4 build del sitio robusto — route worker — commit 74562f342 (+fixes posteriores)
- T5 — S9,S10,S11 — E5 consolidar scripts `.atl` — route worker (depende de T2) — commit adea11f88 (+fixes posteriores)

## Log

L1: realice las modificaciones del plan de diseño.
Realice todo lo posible en sub agentes para preservar el contexto principal

L2: T1 completada (b9c48c3df): `.atl/.gitignore` allowlist de 10 scripts + `bloqueo-ip-youtube.md`; cookies/logs/scratch siguen ignorados. Baseline de `python .atl/test_descarga_v2.py` en esta máquina antes de tocar scripts: 39 passed, 5 failed (T1 gate egress+used, T9 ROUTE-CHANGED exit/log, T12 PROBE-OK/probe-429), fallas preexistentes ajenas a E1.

L3: T2 completada por worker: ideacion-canal.py acepta dominios con `/` (1685/1685 filas), guard UTF-8 cp1252; fetch_yt_asr.py sin rutas hermes, fecha dinámica, --help; descarga_playlist_8M.py sin rutas hermes. Tests `scripts/test_ideacion_canal.py` 2/2 OK y `.atl/test_fetch_yt_asr.py` 4/4 OK.

L4: T3 (37f2682c6: workflow con index.md/check/test/check-links/test Python, check-links con exit 1 y arg dir), T4 (74562f342: pagefind 1.6.0 fijado y binario local, isForbiddenReference único, audit fatal, errores explícitos index.md/dominios.md; npm test 66/66 y npm run check OK) y T5 (adea11f88: yt_common con slugify/fmt_ts/blockify, parser estricto exit 9 sin traceback, limpieza fetch_yt, legacy reingreso_lote.py y busca_playlist_codist.py retirados; descarga_playlist_8M.py conservado porque test_fetch_yt_asr.py lo verifica). Verificación independiente gentle-ai-verify: S5-S8 MET con defectos D1 (test_descarga_v2 falla 5/43 sin requests), D2 (bypass codificado %2F/entidades), D4 (regex check-links pierde class antes de href), D5 (paths sin .atl/** ni scripts/**). Correcciones delegadas a tres workers.
