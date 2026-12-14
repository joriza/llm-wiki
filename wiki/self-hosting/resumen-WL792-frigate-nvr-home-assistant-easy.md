# WL-792 — NO compres un NVR: monta Frigate y dota de IA a tus cámaras
![Thumbnail](https://i.ytimg.com/vi/2LC653Mecz8/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2026-08-06-no-compres-un-nvr-monta-frigate-y-dota-de-ia-a-tus-camaras.md`
- **Video**: https://www.youtube.com/watch?v=2LC653Mecz8
- **Canal**: Home Assistant Easy (1.ª fuente del canal)
- **Publicado**: 2026-08-06 · **Duración**: 22:17 · **Idioma**: es-ES (subtítulos MANUALES; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/

## Qué trata

Tutorial punta a punta para sustituir un NVR comercial por **Frigate** (NVR open source con detección por IA local) sobre un mini PC, con integración a Home Assistant.

## Contenido

- **Tesis**: el problema no es la cámara sino el concepto — grabaciones en el servidor de otro, cuotas mensuales, funciones tras paywall y riesgo de que el fabricante cierre («pisapapeles carísimo»). Frigate: código abierto, gratis, IA corriendo en casa; detecta personas/coches/matriculas/caras sin suscripción y funciona también con «cámaras tontas» (protocolos RTSP/ONVIF).
- **Respaldo de licencia de Windows** (para reconvertir un mini PC con Windows preinstalado): verificar activación digital, vincular la licencia a la cuenta Microsoft y extraer la clave de 25 caracteres con PowerShell; las licencias OEM van casadas al hardware. Nota: el video instala Debian directamente en el disco (sin Proxmox).
- **Instalación del sistema**: Debian 13 «Trixie» (imagen netinst AMD64) grabada con balenaEtcher (garbiñeo «Valena Edge»); arranque por menú de boot (F7 en el equipo usado), instalación guiada con red por cable — solo SSH + utilidades estándar, sin entorno gráfico («este paso es sagrado»); Docker vía SSH desde el PC habitual con docker compose.
- **Frigate**: puerto 8971 en el navegador; alta de cámara con sus credenciales propias; doble stream por cámara — el grande para grabación y uno pequeño de baja resolución para la IA (ahorra CPU). Retención inteligente: movimiento «tonto» (viento, coches) se guarda ~3 días; eventos con personas/coches, más.
- **Afinado de detección**: dos capas — movimiento (máscaras pintadas sobre árboles/ventanas vecinas, ajuste de umbral y recuento) y objetos (zonas dibujadas punto a punto, tiempo mínimo de permanencia: cero en pasillos, 5 s para quien se planta en la puerta).
- **Integración Home Assistant**: broker MQTT en el YAML de Frigate + integración oficial vía HACS; entidades de persona detectada al instante; automatizaciones de ejemplo — luz de cortesía si detecta alguien en la puerta antes de las 12, «modo perro guardián» con alarma si merodea de madrugada 5 min.
- **Escalado**: con muchas cámaras, un acelerador TPU tipo Google Coral (~100 $) marca la diferencia; existe **Frigate+** (50 $/año) con modelos locales más precisos (detecta hasta mapaches, paquetes, cubos de basura).

## Notas críticas

- Patrocinio explícito del mini PC Blackview MP50 con oferta de MediaMark: EXCLUIDO de la síntesis (el tutorial es válido con cualquier máquina con holgura de CPU); autopromoción del lead-magnet de PDFs en programafacil.com y el juego del comentario «VISIÓN», excluidos.
- Garbiñeos del ASR señalados y normalizados solo aquí: «Freegate»/«Free Game»/«FreeCade»=Frigate, «Frigate Plus»=Frigate+, «RIN»=Reolink, «AMC Ryzen»=AMD Ryzen, «Proxmos»=Proxmox, «Valena Edge»=balenaEtcher, «Hacks»=HACS, «yamel»=YAML.

## Cruces

- Cruza [[self-hosting]] (núcleo), [[docker-homelab]] (Docker Compose), espejo directo de WL-743 (stack *arr, misma filosofía sin nube) y WL-734 (NAS como nube propia); el hilo «cámaras con IA local» queda como candidata para la consolidación (WL-792 única pieza por ahora). Par técnico con WL-746 (ESP32 vs Arduino — no directo).
