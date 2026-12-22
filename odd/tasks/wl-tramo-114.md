# Ingesta WL — tramo 114 (backlog scratch 2021–2025)

Ingesta de la cola vieja de la playlist WL («Ver más tarde»): 377 raws ya descargados en
`.atl/scratch/ver-mas-tarde/` (dedupe aplicado), pendientes de ingesta. Tramos 79–113 cerrados.

## Specs

- S1: «relice ingesta de WL. Realice lo mas posible en sub agentes para preservar contexto principal» — modo subagentes, orquestador delgado.
- S2: Protocolo `protocolo-ingesta-youtube.md` §Ingesta: raw INTACTO (nunca editar `raw/`), resumen (ASR normalizado SOLO en el resumen, patrocinios excluidos), fila en `index.md`, línea en `log.md`, commit por fuente con `git add` POR ARCHIVO (nunca `-A`, nunca `.obsidian/`).
- S3: Thumbnail hotlink en todo resumen nuevo: `![Thumbnail](https://i.ytimg.com/vi/<ID>/hqdefault.jpg)` tras el H1 (regla vigente desde 2026-12-13).
- S4: Relevos de subagente de 5 fuentes; el worker escribe SOLO resúmenes (`wiki/wl/tramo-114/`) + sidecars (`.atl/scratch/ingesta/`); el orquestador aplica `index.md`/`log.md` y comitea.
- S5: Numeración WL continúa desde WL-906. Resúmenes en `wiki/wl/tramo-114/` (estación de triage); dominio definitivo se deja como «Previsto X/» para la consolidación.
- S6: Consolidación aplazada: conceptos, entidades, cruces y `lectura-tramo114.md` al cierre del tramo.

## Tasks

- T1 (S2-S5): COMPLETADO — 76 relevos, WL-906..1279 (374 fuentes), 0 pendientes en disco.
- T2 (S6): Cierre del tramo: lectura-tramo114.md, consolidación aplazada, registro en log.md.

## Log

- L1: «relice ingesta de WL. Realice lo mas posible en sub agentes para preservar contexto principal» (2026-12-19).
- L4 (2026-12-19, pausa por reinicio del equipo): 26 relevos completados (WL-906..1031, 126 fuentes). Procedimiento de reanudación: (1) verificar git log/status limpio; (2) los raws estageados en raw/wl/tramo-114/ ya procesados van hasta 2026-10-17 (fuentes 1-131: comprobar con `ls raw/wl/tramo-114 | wc -l` = 270 y grep en index.md); (3) mover desde `.atl/scratch/ver-mas-tarde/` el siguiente lote de 10 raws (`ls | grep -v lectura-... | sort | head -10`); (4) siguiente relevo = 27 con WL-1032 y raws desde 2026-10-30-juan-ona...; (5) mantuvo el bucle: worker (resúmenes+sidecars) → orquestador aplica INDEX/LOG y comitea por fuente. Pendiente al cierre del tramo (T2/S6): consolidación aplazada, lectura-tramo114.md, actualizar odd/tasks y Engram 1183.
- L3 (2026-12-19): INCIDENCIA relevo 2 — delegación errónea del orquestador (pasé los raws 2-6 en vez del 6-10): WL-911..914 duplicaron WL-907..910. Corregido: duplicados eliminados antes de aplicar (nunca se committearon); la fuente nueva (cableado oculto) renumerada WL-915→WL-911. WL-911 aplicado y committeado. Regla: el orquestador lista los raws de cada relevo verificando contra `git log --raw`/disc que son no procesados.
- L2: Inventario previo: 377 raws descargados sin ingestar en scratch; estado.json ver-mas-tarde con 749 downloaded / 4350 pending; tramos 79–113 consolidados. Primeros 10 raws movidos a `raw/wl/tramo-114/`.
- T2 (S6): Cierre ejecutado 2026-12-19: lectura-tramo114.md generada, registro de cierre en log.md commiteado. CONSOLIDACIÓN (migración a dominios, conceptos/entidades, cruces, overview/sintesis) queda como operación aparte bajo demanda; re-pass de WL-1060/1237 pendiente (requiere YouTube).
