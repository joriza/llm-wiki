# Bloqueo de IP de YouTube — estado, intentos y alternativas

Documento operativo para futuras sesiones. Última verificación: 2026-11-10 ~23:40 (sesión de reingreso del lote «IA-Recursos»). Resumen canónico (trackeado en git): `log.md` (entrada «bloqueo» del 2026-11-10) y `odd/tasks/ingesta-playlist-ia-recursos.md` (L7). Este archivo NO se commitea (`.atl/` está git-ignoreado).

## 1. Estado del bloqueo

- **Síntoma**: HTTP 429 en el endpoint de subtítulos (timedtext) de YouTube; `youtube-transcript-api` lo reporta como excepción `IpBlocked`.
- **Alcance**: afecta a TODOS los videos, incluidos los ya procesados (p. ej. `12sBcsVMPVE`) → bloqueo por IP, no por video.
- **Origen probable**: la ráfaga de peticiones paralelas de los 4 workers del lote (2026-11-10 ~23:00-23:20) más reintentos con esperas cortas (90 s / 5 min) por parte de W2.
- **Persistencia verificada**: sigue activo tras esperas de ~100 s. NO se probó aún un enfriamiento de horas/días.

## 2. Qué funciona y qué no (verificado en esta sesión)

| Operación | Herramienta | Estado |
| --- | --- | --- |
| Metadatos (título, canal, fecha, duración) | `yt-dlp --dump-json` | ✅ OK (4/4 videos probados) |
| Listar pistas de subtítulos disponibles | `youtube-transcript-api .list()` | ✅ OK |
| Descargar transcripción | `youtube-transcript-api .fetch()` | ❌ `IpBlocked` (3/3, incluso videos ya procesados) |
| Descargar subtítulos automáticos | `yt-dlp --write-auto-subs` (cliente web por defecto) | ❌ HTTP 429 |
| Ídem con cliente android | `--extractor-args youtube:player_client=android` | ❌ HTTP 429 |
| Ídem con cliente tv | `--extractor-args youtube:player_client=tv` | ❌ «The page needs to be reloaded» |
| Reintento tras esperar ~100 s | yt-dlp web | ❌ HTTP 429 |
| Descarga de media (audio/vídeo) | `yt-dlp -f bestaudio` | ⚠️ NO PROBADO (el CDN googlevideo es distinto de timedtext; podría funcionar) |

## 3. Alternativas probadas — resultados

1. **youtube-transcript-api directo** → `IpBlocked` en 3/3 videos (incluidos ya procesados).
2. **yt-dlp cliente web por defecto** → 429 persistente en la descarga de subtítulos.
3. **yt-dlp cliente android** → 429 idéntico.
4. **yt-dlp cliente tv** → error distinto («The page needs to be reloaded»), sin subtítulos.
5. **Espera ~100 s + reintento** → 429. Reintentos rápidos ×3 → 429 (empeoran).

Conclusión: el bloqueo afecta específicamente al endpoint de subtítulos; la página watch y la player API responden con normalidad.

## 4. Alternativas pendientes (por probar, en orden de coste/riesgo)

1. **Runtime JS de yt-dlp**: avisó «No supported JavaScript runtime… only deno is enabled by default» y NO hay deno, pero sí node v25.6.1 → probar `--js-runtimes node` y clientes alternativos `mweb`, `web_embedded`, `ios`.
2. **Impersonación TLS**: `curl_cffi` NO está instalado → `pip install curl_cffi` (o `pip install "yt-dlp[default,curl-cffi]"`) y usar `--impersonate chrome`.
3. **Cookies de navegador real**: `--cookies-from-browser chrome` (o firefox) — una sesión válida suele levantar los 429 de timedtext.
4. **Ruta de audio + Whisper local**: `yt-dlp -f bestaudio` + ffmpeg (presente en scoop) + faster-whisper (NO instalado) — evita timedtext por completo; sin probar si la descarga de media también está limitada.
5. **Proxy**: `--proxy URL` (el plan ya preveía un parámetro `--proxy` en `.atl/fetch_yt.py`); requiere que el usuario aporte VPN/proxy o punto de acceso móvil (otra IP de salida).
6. **Instancias públicas Invidious/Piped** para subtítulos (último recurso, fiabilidad baja).
7. **Enfriamiento natural** (horas/días) y reingreso espaciado según §5.

## 5. Política de reingreso (para no recrear el bloqueo)

- **SIEMPRE secuencial** (AGENTS.md ya exige lote en secuencia): nunca workers paralelos contra YouTube — esa fue la causa.
- **Espaciado**: ≥ 20-60 s entre videos; ante el primer 429, detener esa fuente y esperar ≥ 5-10 min; tras 2 fallos seguidos, abortar la sesión de descarga completa.
- **Presupuesto por sesión**: ~8-12 videos máximo una vez que el fallback funcione; continuar en sesiones sucesivas.
- **No reintentar con la misma IP sin cambiar algo** (cookies, impersonación, cliente, proxy): reintentar idéntico solo alimenta el bloqueo.

## 6. Estado real del lote «IA-Recursos» (auditoría por video ID, 2026-11-10)

- **Procesadas (raw + resumen + índice): 32/57.** El registro previo decía «31/57» y «27-resumen pendiente»: corrección — el resumen de OpenSpec (`oHDbRdfDUc8`) SÍ existe en `wiki/inteligencia-artificial/resumen-openspec-apps-full-stack-sin-codigo-vera-badias.md`.
- **Pendientes (25)**, canónicas por video ID (posición en playlist entre paréntesis):
  `yLKuq6SpMfs` (23), `d6moRNMK5ik` (29), `r8bJpmw19_s` (30), `Ieanl2rmqkg` (31), `J_cMk5zEThI` (32), `6HSc2l0oyws` (33), `VAw9w_IRMEs` (34), `IH__GK4XBbU` (37), `jYawp25fCzc` (40), `1PUzFg1CdbU` (42), `ZD9VE4l0WnI` (43), `T53zvm08zUg` (44), `T-X4svhiVpk` (45), `cE6AF_kNCRA` (46), `Jctradr7k-Q` (47), `HGWozEps8L8` (48), `yWx7TrhZTxg` (49), `5JJgfcJxyyg` (50), `mjG1w1RjDKg` (51), `WM2JAuR-MOU` (52), `1E1y9iQcu6I` (53), `FxgzAcQfro0` (54), `7Oez8kmknOA` (55), `yucBRF3lSaQ` (56), `KkKjpyjn1vI` (57).
- **Numeración del log desfasada**: la fuente 23 (`yLKuq6SpMfs`) falló durante la ingesta secuencial y la numeración del log siguió desfasada -1 desde ahí (p. ej. «34/57» del log = `HreBx99BDsc` = posición 35 real; «40/57» = `9o1TT3ie_9M` = posición 41). **El video ID es el identificador canónico**, no el número.

## 7. Entorno disponible para el reingreso

- **yt-dlp 2026.10.26** — en `C:\Users\USER\AppData\Local\hermes\hermes-agent\venv\Scripts\yt-dlp`.
- **youtube-transcript-api 1.2.4** (pip; Python 3.11 de uv y también Python 3.14 disponibles).
- **node v25.6.1** (posible `--js-runtimes node`); **ffmpeg** (scoop) para convertir VTT/audio; **faster-whisper NO instalado**; **curl_cffi NO instalado**; **sin proxy configurado** en variables de entorno.
- **Script base**: `.atl/fetch_yt.py` (usa youtube-transcript-api; salida en bloques `[mm:ss]`; parámetros `--out` y `--slug`). Pendiente integrarle: fallback yt-dlp (descarga VTT → conversión a bloques `[mm:ss]`) + parámetro `--proxy`.
