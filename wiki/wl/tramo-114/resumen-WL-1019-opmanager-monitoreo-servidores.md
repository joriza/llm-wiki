# WL-1019 — OpManager: el panel que todo DevOps debería usar (Fazt)
![Thumbnail](https://i.ytimg.com/vi/OZ3MNPZV6xc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-13-opmanager-el-panel-que-todo-devops-deberia-usar.md (YouTube OZ3MNPZV6xc, canal Fazt, 2026-10-12, ES con subs automáticos, 20:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto self-hosting/**

## Qué es

Tutorial paso a paso de **ManageEngine OpManager**, plataforma de monitorización de servidores: instalación en un VPS Linux (DigitalOcean, 8 GB RAM), descubrimiento de dispositivos vía SNMP y simulación de caídas/saturación con contenedores Docker generados con Claude Code. Motivación: el panel del proveedor de nube cubre un servidor, pero con muchos servidores o multi-nube hace falta un panel central.

## Conceptos clave

- **Qué monitoriza**: red (ancho de banda), CPU/RAM/disco, hardware, servidores físicos y virtuales, dispositivos de red (Cisco), clusters y redes distribuidas — todo desde un único panel web (puerto 8060) en vez de saltar entre cuentas.
- **Protocolo SNMP**: la clave técnica del setup es instalar `snmp`/`snmpd` en cada máquina monitorizada; OpManager pregunta periódicamente el estado vía ese protocolo, con un "perfil SNMP" (comunidad/credenciales) reutilizable al añadir cada dispositivo.
- **Instalación típica**: descarga del instalador `.bin` con `wget`, `chmod a+x`, instalador en consola, y ejecución vía `bin/run`; licencia de evaluación de 30 días.
- **Truco de la demo**: como solo tiene un VPS, simula varios servidores con contenedores Docker (web, db, api) con IPs fijas y `snmpd` dentro; matiza que los contenedores comparten recursos del host, así que las métricas por contenedor reflejan la máquina. Scripts para tumbar/levantar contenedores y saturar CPU para ver las alarmas dispararse y volver a verde.
- **Funciones mostradas**: inventario de devices, añadir dispositivo por IP + perfil SNMP (o SSH/credenciales), vista de negocio con mapa, performance monitors por dispositivo, historial de alarmas con fecha y porcentaje, notificaciones por correo mediante perfiles de notificación. Menciona que ManageEngine también ofrece un MCP para integrarlo con agentes de IA.

## Relacionado

- Dominio self-hosting/ de la wiki: encaja junto a las fuentes de monitorización y administración de VPS/servidores caseros.
- Conecta con fuentes de agentes-de-codigo/ por el uso de Claude Code para generar el entorno de prueba (contenedores, scripts, configuración vía navegador).
