# WL-986 — ¿Qué hay conectado en tu red? Auditoría práctica con Nmap (JuncoTIC)

![Thumbnail](https://i.ytimg.com/vi/oGZQnexwp44/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-18-que-hay-conectado-en-tu-red-auditoria-practica-con-nmap.md (YouTube oGZQnexwp44, canal JuncoTIC, 2026-09-18, es con subs automáticos, 27:12).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — redes/seguridad: auditoría práctica de red local con Nmap.

## Qué es

Clase práctica de Diego (JuncoTIC) sobre cómo auditar la propia red local desde Linux con **Nmap**: descubrir hosts activos, puertos abiertos, servicios y versiones, hasta recomendaciones de hardening. Con aviso explícito: solo sobre redes propias o autorizadas. Demostración en vivo sobre su red hogareña (segmento 192.168.100.0/24): router Huawei, DVR Hikvision de cámaras, notebook Lenovo y un celular.

## Conceptos clave

- **Punto de partida**: `ip a` para conocer segmento y puerta de enlace, `ip route` para ver el default gateway; todo escaneo parte de saber en qué red estás (p. ej. 192.168.100.0/24).
- **Descubrimiento de hosts**: `nmap -sn 192.168.100.0/24` — escaneo rápido de hosts activos **sin** escanear puertos. Con `sudo` devuelve además direcciones MAC y fabricante (OUI), que permite identificar equipos: el 100.1 es el router Huawei, el 100.50 es un Hikvision (el DVR de las cámaras), el 100.150 una Quanta (notebook Lenovo), el 100.200 el celular.
- **Escaneo de puertos**: escaneo SYN por defecto sobre los ~1000 puertos comunes; `-p-` para los 65535 (lento, sobre todo por Wi-Fi). Estados resultantes: **open**, **closed** y **filtered** (un firewall descarta las sondas — típico del firmware del router del ISP).
- **Detección de versiones**: `-sV` identifica software y versión por puerto (en el DVR: 80/443 web, 8000 para Hik-Connect, 554 RTSP para streaming a VLC u otro cliente, puertos internos 9010/9020; en la notebook: OpenSSH 10.4p1 en Debian — verificable con `dpkg -l | grep openssh`; en el router: 21/22/23/53/80 y puertos desconocidos). Nmap intenta HTTP sobre puertos no-HTTP y registra el error; los puertos «TCP wrapped» aceptan el handshake y cierran inmediatamente.
- **Detección de SO**: `-O` deduce el sistema por firmas (TTL de los paquetes, etc.) — a veces sin match exacto y con probabilidad (Linux 64, dispositivos embebidos); un teléfono con todos los puertos cerrados e indicios de hardware wireless es un patrón típico de smartphone.
- **Otros parámetros**: `-sU` para UDP (el 53/UDP confirma el resolver DNS del router, con zona reversa); `-sC` = `--script default` y `--script=<nombre>` para scripts específicos (ataques a medida a un servicio conocido); `-T0..-T5` para el timing — más rápido = más detectable; sirve tanto para evadir IDS como para **probar** si el propio detector de intrusos funciona.
- **Recomendaciones de hardening** (cierre): 1) inventariar que todo equipo conectado sea conocido y bloquear intrusos; 2) cerrar todo puerto innecesario — un puerto abierto sin uso es una puerta a una vulnerabilidad futura; 3) reglas de firewall locales y de red para limitar el acceso solo a los clientes que lo necesitan (no un 22 abierto a toda la LAN), DMZ si aplica; 4) actualizar paquetes y SO periódicamente (parches preventivos); 5) ocultar banners de versión en los servicios (Apache que solo dice «Apache») para dificultar la búsqueda de exploits.
- **Combinación con otras herramientas**: Wireshark y tcpdump para ver el tráfico que genera Nmap (se aprende qué hace realmente), IDS/IPS, y otros port scanners open source.

## Relacionado

- Dominio self-hosting de la wiki: esta auditoría es el paso previo natural a exponer cualquier servicio casero (el propio DVR con túnel a internet es el ejemplo del video).
- **Par con la estación de triage**: material técnico puro frente a los ensayos de este relevo; útil como base para una futura página de concepto de seguridad de red local.
- Nmap queda señalado como «navaja suiza» del port scanning; el video solo cubre «la punta del iceberg» (men de la herramienta para profundizar).
