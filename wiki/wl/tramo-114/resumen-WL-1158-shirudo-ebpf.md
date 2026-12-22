# WL-1158 — Shirudo: el nuevo escudo IA para el kernel de Linux (Pelado Nerd)

![Thumbnail](https://i.ytimg.com/vi/NLXZ3VEN4F0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-01-shirudo-el-nuevo-escudo-ia-para-el-kernel-de-linux.md (YouTube NLXZ3VEN4F0, canal Pelado Nerd, 2026-12-01, es con subs automáticos, 12:54).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — seguridad del kernel Linux, eBPF y respuesta automatizada ante CVEs.

## Qué es

Presentación y demo de **Shirudo**, herramienta open source anunciada por **OpenAI y Cisco**: parches temporales de emergencia a nivel kernel vía **eBPF**, aplicados en caliente (sin reiniciar el servidor) y orientados a ser usados por **agentes de IA** mientras el parche oficial del CVE no llega.

## Conceptos clave

- **Problema**: sale un CVE crítico (ej. el caso ficticio-real de «copy fail»: un módulo del kernel permitía escalar a root por manipulación de un bit del binario) y aplicar el parche a toda una flota tarda. Shirudo aplica una **mitigación temporal eBPF** que bloquea la ruta de explotación, sin reinicio ni downtime.
- **eBPF (Extended Berkeley Packet Filter)**: evolución de BPF (Berkeley Packet Filter), que originalmente filtraba paquetes de red en el kernel. eBPF permite ejecutar **pequeños programas en el kernel** para interceptar señales de todo tipo (binarios cargados, procesos, memoria, red) y frenarlas o modificarlas. Antecedentes del mismo uso: **Cilium y Tetragon** (Shirudo deriva de Tetragon). Encaja en una pirámide de defensa: firewall de red (IP) → WAF (tráfico de aplicación) → **internal firewall** a nivel kernel.
- **Arquitectura operada por agentes**: máquina **operador** (con la clave de firma) y máquinas **objetivo** (con certificados que autorizan a recibir reglas — crítico, porque son cambios en el kernel vivo). El agente vigila mailing lists y repositorios; ante un CVE nuevo: genera el parche en C (eBPF), lo compila, **reproduce la vulnerabilidad** para verificarla, aplica la mitigación y la prueba de nuevo. Registro público/privado de parches firmados; el CLI del servidor verifica la firma antes de cargarlos.
- **Demo**: dos VMs Linux (Lima en Mac); se comprueba el *boot ID* antes y después para demostrar que el kernel **no se reinició** con el parche aplicado. Nota práctica: algunos agentes de pago se niegan a ejecutar estos flujos (los interpretan como hacking), el autor usó un modelo open source.
- **Contexto/limitaciones**: es una beta recién salida; la tecnología no es nueva (Cilium/Tetragon). La tesis: nadie puede parchear kernels a mano al ritmo diario de CVEs — la respuesta **agentica** es vital para alcanzar la velocidad de los atacantes.

## Relacionado

- Cruza con [[resumen-WL-1157-haiku-os]] (otra filosofía de kernel frente al ecosistema Linux) y con el eje agentes de código de la wiki.
- Tema CVE/seguridad de infraestructura self-hosted — dominio self-hosting relacionado.
