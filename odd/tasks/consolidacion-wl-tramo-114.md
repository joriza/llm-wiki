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

- T1 (S2): Re-pass WL-1060 + WL-1237: descarga raws (en curso, background) → worker recompila resúmenes → index/log → commit por fuente. ESTADO: descarga lanzada.
- T2 (S3): Migración por dominio a lotes (~20–25 fuentes por relevo): worker ejecuta git mv + corrige citas y produce sidecar de filas de index; orquestador aplica index.md y comitea por dominio. Lotes según inventario de «Previsto X/» (argentina 39, informatica 37, frontera-industria-ia 29, agentes-de-codigo 27, general 25, ciencia-y-naturaleza 24, ia-local 23, futuro-programacion 21, desarrollo-personal 21, critica-tecnologica 21, historia-informatica 16, educacion-ia 15, ia-uso-practico 12, electronica-practica 11, estafas-y-consumidor 9, informatica-teoria 8, ia-media-generativa 8, python-practico 7, salud-fitness 5, electromecanica 4, construccion-y-vivienda 4, cocina 4, casa-calefaccion 4, self-hosting 3, naufragios-y-exploracion 3, electronica-y-energia 3, historia-y-archivo 2, microcontroladores 1, leds-y-pantallas 1).
- T3 (S4): Conceptos/entidades y cruces entre dominios (tras T2 completo).
- T4 (S5): overview.md, sintesis.md, entrada de log.md, commit de cierre.
- T5 (S3): RESUELTO (2026-12-19, decisión del usuario): `electronica-y-energia` (3 fuentes) → plegar en `electronica-practica/`; `historia-y-archivo` (2) → plegar en `historia-informatica/`. Sin dominios nuevos.

## Log

- L1: «realice lo pendiente» (2026-12-19).
- L2 (2026-12-19): Inventario verificado: 374 resúmenes en wiki/wl/tramo-114, 374 filas «Previsto X/» en index.md, 29 dominios previstos. `electronica-y-energia` y `historia-y-archivo` no tienen carpeta en wiki/. Re-pass lanzado en background bajo puerta (fetch_yt qYJmkOWvZ5c + Me4PCYNZZ-Y). Pregunta al usuario por los 2 dominios nuevos lanzada.
- L3 (2026-12-19): Decisión del usuario: plegar electronica-y-energia→electronica-practica/ e historia-y-archivo→historia-informatica/. Migración T2: mecánica (git mv por par + corrección de cita + fila de index), inline con verificación por post-condiciones; consolidación conceptual T3 vía workers.
