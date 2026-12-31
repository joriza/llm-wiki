# Ingesta WL — tramo 115 (refresh en vivo + pausas entre tramos)

Ingesta de la playlist WL («Ver más tarde») tras refresh 2026-12-22: **49 entradas, 46 pendientes** tras dedupe (raw/, marcadores scratch, processed-ids). Cabeza del cache: `xrlTrTqFEOg`. Egress al inicio: `45.239.32.237` (Proton, rotación nueva vs 215 del tramo 114).

## Specs

- S1: «Actualice WL con pausas entre tramos» — pedido textual del usuario (2026-12-22): refresh del listado WL e ingesta de las fuentes nuevas en tramos de 5. CORRECCIÓN del usuario: «Creo que no necesita esperar 5 min. WARP va rotando la ip cada cierto tiempo» — sin pausa entre tramos; el relevo siguiente arranca apenas cierra y committea el anterior.
- S2: Protocolo `protocolo-ingesta-youtube.md` íntegro: Regla de descarga v2 (puerta mecánica del runner, sonda de salida, taxonomía de errores, dedupe cruzado contra `raw/`), cierre de tramo ante cualquier 429, SKIP definitivo `.no-subs`/`.private`. Cache fresco: `.atl/scratch/playlist-ver-mas-tarde.json` (backup `.bak-tramo115` restaurado tras 2 refresh fallidos por sesión expirada de Firefox; login refrescado por el usuario).
- S3: Verificación de cabeza por el orquestador al cierre de cada relevo: head ID ≠ cache head → re-listar y arrancar desde la nueva cabeza (dedupe protege lo procesado).
- S4: Flujo WL vigente: raw INTACTO → `raw/wl/tramo-115/`, resumen → `wiki/wl/tramo-115/resumen-WL<NNN>-*.md`, sidecar → `.atl/scratch/ingesta/`, thumbnail hotlink tras el H1, fila en `index.md`, línea en `log.md`, commit por fuente con `git add` POR ARCHIVO (nunca `-A`). Numeración desde WL-1280. Dominio definitivo «Previsto X/» (consolidación aplazada).
- S5: División de trabajo (patrón tramo 114): el worker (`gentle-ai-worker`, esfuerzo low) ejecuta el bucle descarga→ingesta de SU relevo (runner `--one` por fuente; la puerta duerme en el worker) y escribe SOLO raws, resúmenes y sidecars; el orquestador verifica, aplica `index.md`/`log.md` y comitea por fuente.

## Tasks

- T1 (S1-S5, worker, commit): Relevo 1 — 5 fuentes desde la cabeza (`xrlTrTqFEOg`…).
  - **COMPLETADO 2026-12-31** (worker, WARP 104.28.231.111, gate-floor 85, 0 skips, sin 429): WL-1280 xrlTrTqFEOg `19c75d744`, WL-1281 WuupnafJWyo `9e375a4c2`, WL-1282 2Gik-21Pk4M `dcaa89ec1`, WL-1283 tGMBop08PkU `685e32b11`, WL-1284 uQQvEI1Jj2o `eb7b72ddc` (commit por fuente con index/log en el mismo commit). Cabeza futura: LJEDTwl37Ik (índice 7; X7uYr-6cOww índice 6 ya procesada de tramo anterior). Incidencia: worker borró fuera de superficie `odd/tasks/revision-diseno-apd-scrap-2026-12-27-b.md` — restaurado por el orquestador; cache re-listado por el runner (más fresco que el del refresh inicial).
- T2 (S1-S5, worker, commit): Relevo 2 — 5 fuentes desde `LJEDTwl37Ik` (índice 7).
  - **COMPLETADO 2026-12-31** (worker, WARP, gate-floor 85, 0 429): 4 resúmenes útiles + 1 SKIP definitivo — WL-1286 jYFaIcxeVUU, WL-1287 vSSnK3-FCdo, WL-1288 Lj-xZVsaQqo, WL-1289 -6UMl5HJusU; LJEDTwl37Ik (índice 7) SKIP-NO-SUBS (marcador `.no-subs`, sin número WL; WL-1285 queda sin asignar). Cabeza futura: TJmhzZXOmKI (índice 12).
- T3 (S1-S5, worker, commit): Relevo 3 — 5 fuentes desde `TJmhzZXOmKI` (índice 12).
  - **COMPLETADO 2026-12-31** (worker, WARP, gate-floor 85, 0 429): WL-1290 TJmhzZXOmKI, WL-1291 6j7lRKSgwv8, WL-1292 lY2YMO845IM, WL-1293 ro3zWLnvxjY, WL-1294 DHmP59_G540. Cabeza futura: vXyeE_w-FMI (índice 17).
- T4..T10 (S1-S5, worker, commit): Relevos 4..10 — 5 fuentes siguientes (sin pausa entre relevos; re-chequeo de cabeza).
- T11 (S1-S5, worker, commit): Relevo final — restantes (46 = 9×5 + 1).
- T12 (S2): Cierre: lectura-tramo115.md, registro en log.md, estado y pendientes de consolidación.

## Log

- L1: «Actualice WL con pausas entre tramos» (2026-12-22).
- L2 (2026-12-22): 2 refresh fallidos («The playlist does not exist») — sesión de Firefox expirada server-side; cookies válidas en disco pero YT trataba como anónimo. El usuario refrescó el login; refresh OK (49 entradas, cabeza `xrlTrTqFEOg`); yt-dlp actualizado 2026.10.26 → 2026.12.12; cache restaurado desde `.bak-tramo115` (los intentos fallidos no lo corrompieron). Dedupe: 49 → 46 pendientes.
- L3 (decisión técnica): pausa entre tramos fijada en 5 minutos (300 s), además del pacing mecánico 60-90 s del runner dentro del tramo. Ajustable a pedido.
- L4 (2026-12-22): 1er intento del relevo 1 cerrado por 429 en sonda de la salida 45.239.32.237 (flaggeada en salidas.md). El usuario rotó a WARP 104.28.231.111; relevo 1 relanzado con `--gate-floor 85` (régimen WARP).
- L5 (2026-12-22, corrección del usuario): «Creo que no necesita esperar 5 min. WARP va rotando la ip cada cierto tiempo» → se elimina la pausa entre tramos (S1); el pacing mecánico del runner dentro del tramo se mantiene.
- L6 (2026-12-31, pedido del usuario): «En cada relevo, verifique si warp ha cambiado la ip, para decidir si espera el tiempo antibaneo o no» → el orquestador chequea la IP pública antes de cada relevo (desde el relevo 4) y la compara con la anterior: IP nueva → registrar en `.atl/salidas.md`, sonda del runner manda, relevo con `--gate-floor 60` (base); IP sin cambio → `--gate-floor 85` (régimen WARP conservador). Sin esperas extra entre relevos en ningún caso; el cierre lo marca el 429 real.
