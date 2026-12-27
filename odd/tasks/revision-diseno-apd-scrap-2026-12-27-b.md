# Revisión de diseño — APD-Scrap (ronda 2026-12-27 B)

Nota de trabajo de la sesión (no es una ingesta de la wiki). El archivo
`d:/Desarrollo/apd-scrap/docs/PLAN_REVISION_DISENO.md` fue aportado solo como **guía**
del proceso; la documentación se guarda en este proyecto (`llm-wiki`) porque es el
proyecto activo de la sesión.

## Pedidos verbatim del usuario

- L1: «realice una revision decodigo segun d:\Desarrollo\apd-scrap\docs\PLAN_REVISION_DISENO.md»
- L2: «Documente todo lo relevante y lo que pudiera llegar a ser util de esta sesion. Pushee a remoto y cierre acá, voy a limpiar contexto.»
- L3: «documente en este proyecto, el archivo aportado era solo una guia.»

## Contexto y método

- Proyecto auditado: `D:/Desarrollo/apd-scrap` (Python, ~10.000 líneas), rama `main`,
  base `fefc56a` (merge de la ronda `design-audit-2026-12-27` E1–E8).
- Se leyó la guía `docs/PLAN_REVISION_DISENO.md`, `docs/ESTADO_DEL_PROYECTO.md`,
  `odd/tasks/design-audit-2026-12-27.md` y `docs/DISENO_BLOQUE_B.md` para no repetir
  hallazgos cerrados ni ya documentados.
- Se intentó delegar la exploración a tres `gentle-ai-explore` en paralelo
  (pipeline/utils, dominio/database, tests/CI/consistencia); los tres fallaron al
  arrancar con cuota agotada:
  `429 {"code":"1308","message":"Usage limit reached for 5 hour"}`.
  Fallback inline: lectura directa de módulos y greps, con evidencia `path:line`.
- La revisión fue **read-only**: no se modificó código, tests, ni configuración de
  `apd-scrap`; tampoco se implementaron etapas. La única escritura fue esta nota en
  `llm-wiki`.

## Hallazgos (ordenados por impacto)

### H1 — `--lectura` ignora `traslados_activos`

- **Dimensión:** Consistencia / Acoplamiento
- **Impacto:** Alta
- **Evidencia:** `apd_scrap/pipeline_lectura.py:162` vs `apd_scrap/pipeline_docentes.py:129`; `config.yaml:34-36`
- **Problema:** El modo lectura pasa siempre `traslados=traslado_entre` a `evaluar`; el modo docentes lo habilita solo si `self._traslados_activos()`. `config.yaml` define `traslados_activos: false` y dice que la capa haversine queda para reactivación futura.
- **Riesgo:** `--lectura` aplica traslados por distancia aunque la config esté apagada; el embudo difiere entre modos.
- **Disposición:** Implementar — **Etapa:** E1
- **Verificación:** Test con scraper fake y config `false/true`: en `--lectura`, `evaluar` recibe `traslados=None` cuando está apagado.

### H2 — Política de errores inconsistente en `repositories` (error vs vacío)

- **Dimensión:** Errores / Arquitectura
- **Impacto:** Alta
- **Evidencia:** `apd_scrap/database/repositories.py:367-370` (`get_distrito_count`), `:435-438` (`get_ofertas_paginated`), `:484-487` (`get_ofertas_by_estado_distrito`), `:585-588` (`get_ganador_postulante`), `:994-996` (`get_postulantes_paginated`) devuelven `0/[]/None` ante `sqlite3.Error`; en el mismo archivo `:504-506`, `:545-547`, `:651-653` lanzan `DatabaseError`. `apd_scrap/exceptions.py:26` documenta `DatabaseError` como error de escritura.
- **Problema:** Dos políticas opuestas para la misma falla; unas lecturas silencian la falla como resultado vacío y otras elevan `DatabaseError`.
- **Riesgo:** Un lock o corrupción de BD se interpreta como "sin ofertas" (p. ej. `stateful.completar_desde_bd`), degradando el informe sin señal.
- **Disposición:** Implementar — **Etapa:** E2
- **Verificación:** Tests con conexión que fuerza `sqlite3.Error`: las lecturas elevan `DatabaseError`; los casos vacíos reales siguen devolviendo `[]/0/None`; callers ajustados (`stateful.completar_desde_bd`, `validador`, `pipeline_run`).

### H3 — `export_data` no respeta su contrato de errores (`ExportError`)

- **Dimensión:** Errores / Acoplamiento
- **Impacto:** Media
- **Evidencia:** `apd_scrap/exporters/excel_exporter.py:167-174` (solo captura `ExportError`, `OSError`, `sqlite3.Error`, `ValueError`), `:213`, `:231-233` (`_estimate_export_size` llama a `self.db.get_count`); `apd_scrap/database/connection.py:374-402` lanza `DatabaseError`.
- **Problema:** La docstring promete `ExportError`, pero un error de BD en `_validate_export_safety` escapa como `DatabaseError` sin envolver.
- **Riesgo:** Quien capture `ExportError` no atrapa la falla de BD.
- **Disposición:** Implementar — **Etapa:** E2
- **Verificación:** Test con fuente que lanza `DatabaseError` en `get_count`: `export_data` lanza `ExportError` desde la causa.

### H4 — Flujo de `--lectura` y `--docentes` duplicado

- **Dimensión:** Consistencia / Acoplamiento
- **Impacto:** Media
- **Evidencia:** `apd_scrap/pipeline_lectura.py:143-223` vs `apd_scrap/pipeline_docentes.py:96-310` (contexto de scraper, guardia, manejo de vacío, nombre/ruta PDF, `generar_pdf`, traducción de excepciones a exit code).
- **Problema:** Dos implementaciones casi idénticas del mismo workflow; ya divergieron en H1. Los avisos de API caída/vacío también se repiten entre mixins.
- **Riesgo:** Cada cambio de regla de corrida debe replicarse a mano en dos lugares.
- **Disposición:** Implementar — **Etapa:** E3
- **Verificación:** Suite `tests/test_lectura*.py`, `tests/test_lectura_docentes*.py` y test de política de traslados común.

### H5 — Reloj, espera y azar globales fuera del scraper

- **Dimensión:** Testabilidad
- **Impacto:** Media
- **Evidencia:** `apd_scrap/pipeline_core.py:151` (`time.sleep`), `apd_scrap/utils/retry.py:139,146,197` (`time.sleep`, `random.random`), `apd_scrap/utils/guardia_corrida.py:33,60` (`time.monotonic`), `apd_scrap/notificador.py:72,86,102,114` (`datetime.now`), `apd_scrap/reporte.py:165,240` (`datetime.now`; `:240` llama `texto_ejecucion()` sin inyectar entorno, aunque `texto_ejecucion` acepta `env` en `:110`).
- **Problema:** Solo el scraper recibió reloj/sleep inyectables; el resto depende de tiempo/azar/entorno globales.
- **Riesgo:** Tests lentos o acoplados a monkeypatch; fechas de informes/avisos no deterministas.
- **Disposición:** Implementar — **Etapa:** E4
- **Verificación:** Tests con reloj/sleep fake en `_correr_con_reintentos`, `Notificador` y `generar_pdf`; los existentes pasan sin monkeypatch de `time.sleep`.

### H6 — `TelegramListener` usa dos transportes Telegram distintos

- **Dimensión:** Acoplamiento / Testabilidad
- **Impacto:** Media
- **Evidencia:** `apd_scrap/listener.py:103-110` crea `TelegramClient(session=...)`; `:115` y `:223` usan `self._telegram`; `:123-129` `_send_message` llama a la función de módulo `telegram.send_mensaje(..., token=self.bot_token)`, que resuelve sesión/token por su cuenta.
- **Problema:** La sesión inyectada cubre `getUpdates` y `setMyCommands`, pero no `sendMessage`.
- **Riesgo:** Una sesión fake inyectada no intercepta todas las llamadas salientes; dos caminos de token/timeout en la misma clase.
- **Disposición:** Implementar — **Etapa:** E5
- **Verificación:** Test con sesión fake que capture también `sendMessage`; el listener no llama a la función de módulo.

### H7 — Credenciales Telegram resueltas en tres lugares

- **Dimensión:** Consistencia / Testabilidad
- **Impacto:** Media
- **Evidencia:** `apd_scrap/notificador.py:40` (`TELEGRAM_CHAT_ID`), `apd_scrap/utils/telegram.py:44-49` (`TELEGRAM_BOT_TOKEN`), `main.py:120-123` (`TELEGRAM_BOT_TOKEN` con chequeo propio).
- **Problema:** Cada módulo lee `os.environ` y decide ausencia/error por separado.
- **Riesgo:** Mensajes de error y comportamientos ante ausencia divergen; tests que deben parchear entorno en varios módulos.
- **Disposición:** Implementar — **Etapa:** E5
- **Verificación:** Tests de credenciales ausentes/presentes con un único proveedor inyectable; `main --escuchar` delega la validación al cliente.

### H8 — Traslados con caché global y ruta absoluta fuera de `Config`

- **Dimensión:** Testabilidad / Consistencia
- **Impacto:** Media
- **Evidencia:** `apd_scrap/traslados.py:26-31` (`ARCHIVO_COORDS` derivado de `__file__`), `:44` (`_DATOS_CACHE`), `:47-77` (`cargar`), `:94-103` (`guardar`).
- **Problema:** Estado global mutable por proceso y ruta fija fuera de `Config`; `pipeline_docentes` invoca `traslado_entre` directamente.
- **Riesgo:** Tests que mutan el cache global se contaminan entre sí; no se puede redirigir el archivo de coordenadas por configuración.
- **Disposición:** Implementar — **Etapa:** E6
- **Verificación:** Tests que cargan dos archivos de coords distintos sin reiniciar proceso; `guardar`/`cargar` respetan la ruta inyectada.

### H9 — El validador exige conexión cruda y `_log_validador` silencia fallas

- **Dimensión:** Acoplamiento / Errores
- **Impacto:** Media
- **Evidencia:** `apd_scrap/pipeline_core.py:160-205` (recibe `sqlite3.Connection`, abre `DatabaseConnection` si falta, `except Exception` en `:172` y `:199` con warning sin `exc_info`), `apd_scrap/pipeline_run.py:114` (pasa `db.connect()`), `apd_scrap/validador.py:48-62` (`_ConexionAdapter`/`_repositorio`).
- **Problema:** La capa pipeline conoce la conexión cruda SQLite y el validador mantiene un adaptador solo para aceptarla; los fallos se suprimen con excepción genérica sin traza.
- **Riesgo:** Fricción para cambiar la fachada de datos y pérdida de diagnóstico cuando el validador falla (inconsistente con S7 de la ronda anterior).
- **Disposición:** Implementar — **Etapa:** E6
- **Verificación:** Tests de `_log_validador` con conexión fake; fallo del validador registra traza y no rompe la ingesta; `_ConexionAdapter` eliminado o confinado a compatibilidad documentada.

### H10 — `OfertaRepository.save_ofertas` con múltiples responsabilidades y N+1

- **Dimensión:** SOLID / Rendimiento
- **Impacto:** Media
- **Evidencia:** `apd_scrap/database/repositories.py:65-247` (~180 líneas: dedupe, upsert, sincronización de ganador `:139-176`, historial de estados `:195-229`, catálogos `:233`); consultas por oferta dentro de bucles (`:137-176`, `:201-229`).
- **Problema:** Un solo método concentra cinco responsabilidades de persistencia y ejecuta SELECT/UPDATE/INSERT por oferta además del batch principal.
- **Riesgo:** Difícil de modificar o probar por partes; costo O(n) de consultas extra en cada ingesta.
- **Disposición:** Implementar — **Etapa:** E7
- **Verificación:** Tests de `test_database.py`/`test_normalizacion_bd.py` siguen verdes; nuevos tests de que historial/ganador/catálogos se escriben igual.

### H11 — Default `docentes/obleas` y año 2026 duplicados en cinco sitios

- **Dimensión:** Consistencia
- **Impacto:** Baja
- **Evidencia:** `apd_scrap/config.py:102`, `apd_scrap/docentes.py:152`, `apd_scrap/pipeline_docentes.py:130`, `main.py:79,127-128`, `apd_scrap/listener.py:72`.
- **Problema:** La S4 de la ronda anterior expuso `oblea_dir` en `Config`, pero los consumidores repiten el literal y el default de año.
- **Riesgo:** Cambiar el default en `Config` no cambia el de los fallbacks internos.
- **Disposición:** Implementar — **Etapa:** E3
- **Verificación:** Test que cambia `oblea_dir`/`oblea_anio` y verifica todos los caminos; grep sin literales duplicados.

### H12 — Ramas `except` muertas y prolijidad asociada

- **Dimensión:** Consistencia / Errores
- **Impacto:** Baja
- **Evidencia:** `apd_scrap/config.py:177` (`except Exception` en `_load_yaml`), `apd_scrap/config.py:458-463` (`except Exception` inalcanzable alrededor de `str(elemento)`), `apd_scrap/exporters/formatters.py:158-164` (`except Exception: pass` inalcanzable), `apd_scrap/pipeline_run.py:143-145` (`JSONDecodeError` ya convertido a `FetchError`), `apd_scrap/pipeline_run.py:129,150` (el retorno temprano con `--export-excel` omite el log de finalización), `apd_scrap/database/connection.py:97-128` (docstring duplicado en `connect`).
- **Problema:** Ramas muertas o demasiado amplias y logs inconsistentes según el modo de salida.
- **Riesgo:** Ruido y falsos positivos de cobertura; diagnóstico engañoso en `_load_yaml`.
- **Disposición:** Implementar — **Etapa:** E8
- **Verificación:** Tests existentes de config/export/run; test de log de finalización con `--export-excel`.

### H13 — Fuentes PDF con rutas absolutas de plataforma

- **Dimensión:** Portabilidad / Consistencia
- **Impacto:** Baja
- **Evidencia:** `apd_scrap/reporte.py:20-27`, `:44-48`.
- **Problema:** La lista de fuentes TTF depende de rutas fijas Windows/Linux; no hay configuración ni fallback embebido.
- **Riesgo:** Falla en contenedores u otras distros sin esas fuentes; poco probable hoy (el CI instala DejaVu).
- **Disposición:** Solo documentar
- **Justificación:** Funciona en los entornos actuales; cambiar la resolución de fuentes exige decisión de empaquetado (¿incluir TTF en el repo?).
- **Etapa:** N/A — **Verificación:** N/A

## Matriz resumen

| ID | Hallazgo | Dimensión | Impacto | Disposición | Etapa |
| --- | --- | --- | --- | --- | --- |
| H1 | `--lectura` ignora `traslados_activos` | Consistencia | Alta | Implementar | E1 |
| H2 | Política de errores inconsistente en repositorios | Errores | Alta | Implementar | E2 |
| H3 | `export_data` no envuelve `DatabaseError` en `ExportError` | Errores | Media | Implementar | E2 |
| H4 | Flujo lectura/docentes duplicado | Consistencia | Media | Implementar | E3 |
| H5 | Reloj/sleep/azar globales fuera del scraper | Testabilidad | Media | Implementar | E4 |
| H6 | Listener con transporte Telegram dual | Acoplamiento | Media | Implementar | E5 |
| H7 | Credenciales Telegram resueltas en tres sitios | Consistencia | Media | Implementar | E5 |
| H8 | Traslados con caché global y ruta fuera de Config | Testabilidad | Media | Implementar | E6 |
| H9 | Validador acoplado a conexión cruda y fallas silenciosas | Acoplamiento/Errores | Media | Implementar | E6 |
| H10 | `save_ofertas` SRP y N+1 | SOLID/Rendimiento | Media | Implementar | E7 |
| H11 | Defaults de oblea duplicados | Consistencia | Baja | Implementar | E3 |
| H12 | `except` muertas y limpieza | Consistencia | Baja | Implementar | E8 |
| H13 | Fuentes PDF por rutas absolutas | Portabilidad | Baja | Solo documentar | N/A |

Dimensiones sin hallazgos nuevos: `dominio.py` sigue puro (sin imports de `apd_scrap`);
`schema.py` solo depende de `ASIGNATURAS_AUTORIZADAS`; existe CI en
`.github/workflows/ci.yml`.

## Plan de etapas propuesto (pendiente de confirmación)

Cada etapa se cierra con verificación observada, informe y pausa hasta nueva
confirmación.

1. **E1 — Consistencia de modo lectura:** H1. Archivos: `apd_scrap/pipeline_lectura.py`, tests de lectura. Verificación: test de `traslados_activos` en ambos modos.
2. **E2 — Errores de capa de datos y exportación:** H2, H3. Archivos: `apd_scrap/database/repositories.py`, `apd_scrap/exporters/excel_exporter.py`, callers afectados. Verificación: tests de error vs vacío y contrato `ExportError`.
3. **E3 — Unificar flujo y defaults de oblea:** H4, H11. Archivos: `pipeline_lectura.py`, `pipeline_docentes.py`, `pipeline_core.py`, `main.py`, `listener.py`, `docentes.py`. Verificación: suite de lectura/docentes y test de config de oblea.
4. **E4 — Inyección de tiempo/espera/azar:** H5. Archivos: `pipeline_core.py`, `utils/retry.py`, `utils/guardia_corrida.py`, `notificador.py`, `reporte.py`. Verificación: tests con reloj/sleep fake.
5. **E5 — Unificar Telegram:** H6, H7. Archivos: `listener.py`, `utils/telegram.py`, `notificador.py`, `main.py`. Verificación: tests con transporte/credenciales inyectados.
6. **E6 — Traslados y validador desacoplados:** H8, H9. Archivos: `traslados.py`, `pipeline_core.py`, `pipeline_run.py`, `validador.py`. Verificación: tests de coords inyectadas y de validador con conexión fake.
7. **E7 — Descomponer `save_ofertas`:** H10. Archivos: `database/repositories.py`. Verificación: suite de BD/normalización.
8. **E8 — Limpieza:** H12 (+ H13 documentado). Archivos: `config.py`, `formatters.py`, `pipeline_run.py`, `connection.py`, `reporte.py`. Verificación: suite de config/export/run.

## Lecciones y notas útiles de la sesión

- **Subagentes por cuota:** los `gentle-ai-explore` pueden fallar con `429 code 1308`
  antes de arrancar; si los tres fallan, el fallback inline es válido y se informa.
- **No repetir rondas:** antes de auditar, contrastar con `odd/tasks/design-audit-2026-12-27.md`
  (H1–H22 cerrados/documentados) y `docs/DISENO_BLOQUE_B.md` (Bloque B documentado).
- **Hallazgo buscado con evidencia `path:line`**: preferir greps de patrones
  (`except Exception`, `time.sleep`, `datetime.now`, `os.environ`, `sqlite3` fuera
  de `database/`, `requests.` fuera de scraper/utils) y leer solo los tramos relevantes.
- **Cuidado con `git add -A` en apd-scrap:** `.review-wt/` y
  `docs/PLAN_REVISION_DISENO.md` estaban untracked al momento de la revisión.
- **Comandos del entorno de apd-scrap:** tests con
  `venv/Scripts/python.exe -m pytest -o addopts="" -q` (el `python` del PATH es el de pi-lens).
- **Estado en apd-scrap:** no se aplicó ninguna etapa de esta ronda; la guía
  `docs/PLAN_REVISION_DISENO.md` quedó sin commitear en ese repo (solo se usó como guía).
  Al retomar, confirmar etapas con la persona usuaria y recién entonces crear el
  documento ODD de la ronda allí.

## Estado

- Revisión: **completa** (read-only sobre `apd-scrap`, documentación guardada en `llm-wiki`).
- Implementación en `apd-scrap`: **no iniciada**; requiere confirmación de etapas.
- Este documento es la referencia para retomar el trabajo después de limpiar contexto.
