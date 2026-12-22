# Consolidación WL — tramo 114 (migración a dominios + re-pass)

Consolidación aplazada del tramo 114 (374 resúmenes en `wiki/wl/tramo-114/`, estación de
triage, con «Previsto X/» en index.md y en cada resumen) y re-pass de 2 raws defectuosos.
Procedimiento según registro de recuperación en `odd/tasks/wl-tramo-114.md` y precedentes
de migración de tramos 98–100 y 113 en `log.md` (2026-12-13).

## Specs

- S1: «realice lo pendiente» (2026-12-19) — ejecutar la consolidación aplazada del tramo 114 y el re-pass de WL-1060/WL-1237 registrados al cierre.
- S2 (re-pass): WL-1060 (`qYJmkOWvZ5c`, captura con subs vacíos) y WL-1237 (`Me4PCYNZZ-Y`, captura de 27 s): re-descargar raws con `.atl/fetch_yt.py` bajo puerta 60–90 s a `raw/wl/tramo-114/` y recompilar sus resúmenes (worker escribe resumen; orquestador aplica index/log y comitea por fuente).
- S3 (migración): mover por par con `git mv` (raw+resumen) de `raw/wl/tramo-114/`→`raw/<dominio>/` y `wiki/wl/tramo-114/`→`wiki/<dominio>/`; corregir cita «Fuente original» en cada resumen y la columna Dominio en `index.md` (sin dejar «Previsto X/» residual); commit por dominio.
- S4 (consolidación): crear/actualizar páginas de concepto y entidad; fusionar conceptos duplicados en páginas únicas; cablear cruces `[[...]]` entre dominios; señalar contradicciones entre fuentes.
- S5 (refresco): actualizar `overview.md` y `sintesis.md`; registrar toda la operación en `log.md` (entrada de consolidación con pendientes si quedan).
- S6: reglas generales — nunca editar `raw/` salvo el `git mv` (contenido intacto); commits por unidad con `git add` por archivo/ruta explícita; nunca `.obsidian/`.

## Tasks

- T1 (S2): Re-pass WL-1237: COMPLETADO (raw re-verificado: el Short dura realmente 27 s; resumen recompilado, index/log, commit b0a455994). WL-1060: raw recuperado vía pista ASR es (683 snippets/88 bloques; la pista manual está vacía en la fuente), commit 71a97b0da; recompilación del resumen en cola para cuando el worker de hardware libere wiki/electronica-practica/**.
- T2 (S3): COMPLETADO — migración de 374 fuentes a 29 dominios destino en 29 commits reorg(wl); 144 raws duplicados idénticos removidos (229 movidos); 0 «Previsto» residual en index y wiki; 0 links rotos en index; raws reconciliados en commit 4cb6fa4d4.
- T3 (S4): Fase A INTERRUMPIDA (rate-limit 429 del proveedor; workers cancelados por decisión de cierre de sesión). Trabajo parcial committeado como WIP (último commit wip(consolidacion)): grupos iniciados — argentina (40 resúmenes), ciencia-y-naturaleza (33), salud-fitness (12), naufragios-y-exploracion (7); 4 grupos nunca arrancaron (informatica+historia-informatica, frontera-ia+media-gen, agentes+future-prog, ia-local+uso+educacion, desarrollo+critica+estafas, informatica-teoria+hardware, general+hogar). PENDIENTE fase B: verificar targets de TODOS los links añadidos en el WIP, completar cruces de los 8 grupos restantes, propuestas de conceptos/entidades.
- T4 (S5): overview.md, sintesis.md, entrada de log.md, commit de cierre. PENDIENTE.
- T5 (S3): RESUELTO (2026-12-19, decisión del usuario): `electronica-y-energia` (3 fuentes) → plegar en `electronica-practica/`; `historia-y-archivo` (2) → plegar en `historia-informatica/`. Sin dominios nuevos.

## Recuperación / por las dudas (2026-12-22, cierre de sesión)

- **Estado**: árbol limpio tras commit WIP; TODO reproducible desde git. T1/T2 completados y committeados (ver arriba). T3 fase A parcial (commit wip), T4 pendiente.
- **Recompilación WL-1060 PENDIENTE (única escritura bloqueada por superficie)**: raw recuperado en raw/electronica-practica/2026-08-24-como-medir-componentes-en-una-placa-electronica-lo-que-ningun-tutorial-te-explic.md (ASR es, 88 bloques — la pista manual está vacía en la fuente). Resumen wiki/electronica-practica/resumen-WL-1060-medir-componentes-placa.md sigue con marca ⚠️ RAW DEFECTUOSO y su fila en index.md también: recompilar resumen (formato repo, thumbnail qYJmkOWvZ5c NO — thumbnail https://i.ytimg.com/vi/xTpWXWoR2FI/hqdefault.jpg), limpiar fila de index, entrada en log.md, commit. El worker de re-pass original dejó el resumen WL-1237 listo (commiteado en b0a455994).
- **Fase B (consolidación conceptual)**: relanzar los 8 grupos de workers con las mismas superficies disjuntas del feature doc (tareas 9 del histórico: grupos y conteos en el log de sesión). Instrucciones completas en el texto de las tareas anteriores: cruces [[resumen-WL-...]] reales en ## Relacionado (verificar existencia con ls — los dominios tienen subcarpetas temáticas, p. ej. wiki/argentina/sociedad/), reparar links rotos (a dominio a secas o truncados), NO crear páginas de concepto/entidad — devolver propuestas para creación centralizada.
- **Lecciones de esta sesión**: (1) IDs de re-pass: verificar el ID de YouTube contra log.md e index.md antes de descargar — la nota de recuperación del tramo 114 tenía el ID de WL-1060 equivocado (era xTpWXWoR2FI, no qYJmkOWvZ5c); (2) fetch_yt.py --out exige ruta de ARCHIVO completa, no directorio; (3) si la pista manual está vacía, listar pistas con YouTubeTranscriptApi().list() y usar la ASR (es generated) escribiendo el raw con nota «subtítulos automáticos»; (4) migración masiva: hacer el replace de la cita DESPUÉS de capturar la ruta del raw (el orden inverso dejó 373 raws sin mover, corregido en 4cb6fa4d4); (5) regex de títulos de index: usar (.*?) no ([^\]]+) — hay títulos con corchetes anidados ([Comparativa]); (6) fallback de fila por número WL: fn.split('-')[2], no [1]; (7) 9 workers en paralelo dispararon rate-limit 429 del proveedor — para fase B relanzar en tandas de 3-4, no 9.
- **Commit WIP fase A**: contiene 92 resúmenes tocados (argentina 40, ciencia-y-naturaleza 33, salud-fitness 12, naufragios-y-exploracion 7) con cruces añadidos en ## Relacionado — targets verificados por los workers contra disco (muestreado OK: subcarpetas wiki/argentina/sociedad/, conceptos en wiki/general/). Verificar en fase B igualmente.
- **Espejo Engram**: obs 1185 (topic odd/consolidacion-wl-tramo-114/tasks) — actualizar al reanudar.

## Log

- L1: «realice lo pendiente» (2026-12-19).
- L2 (2026-12-19): Inventario verificado: 374 resúmenes en wiki/wl/tramo-114, 374 filas «Previsto X/» en index.md, 29 dominios previstos. `electronica-y-energia` y `historia-y-archivo` no tienen carpeta en wiki/. Re-pass lanzado en background bajo puerta (fetch_yt qYJmkOWvZ5c + Me4PCYNZZ-Y). Pregunta al usuario por los 2 dominios nuevos lanzada.
- L3 (2026-12-19): Decisión del usuario: plegar electronica-y-energia→electronica-practica/ e historia-y-archivo→historia-informatica/. Migración T2: mecánica (git mv por par + corrección de cita + fila de index), inline con verificación por post-condiciones; consolidación conceptual T3 vía workers.
