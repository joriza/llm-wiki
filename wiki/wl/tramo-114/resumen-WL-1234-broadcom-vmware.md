# WL-1234 — ¡Sucedió! Broadcom confisca VMware: ¿Nutanix, Proxmox, Hyper-V o XCP-ng? (Profe Carlos Leal)
![Thumbnail](https://i.ytimg.com/vi/pU_-j8XMqa0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-10-sucedio-broadcom-confisca-vmware-nutanix-proxmox-hyper-v-o-xcp-ng.md (YouTube pU_-j8XMqa0, canal Profe Carlos Leal, 2026-09-10, ES con subs automáticos, 25:04).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — virtualización empresarial, hipervisores y la reconfiguración del mercado tras la compra de VMware.

## Qué es

Clase sobre la jugada de **Broadcom** tras comprar VMware: eliminar las licencias perpetuas, recortar un catálogo de **168 productos a la carta a solo 4 paquetes cerrados** y subir tarifas hasta un **150%** (con casos reportados de +1000% de presupuesto). Resultado: Gartner proyecta la caída de la cuota de VMware del **70% (2024) al 40% (2029)**; una encuesta de Rimini Street muestra que el **98% de los clientes evalúa alternativas y el 36% ya migró**. Pese a todo, la división de software facturó **6.800 millones de USD en un trimestre (+17%)**: Broadcom no quiere a las pymes, quiere a bancos, telecoms y gobiernos atrapados por el coste de salida, y persigue a clientes antiguos con auditorías que obligan a retirar parches de seguridad sin contrato vigente.

## Conceptos clave

- **Conceptos base**: hipervisor tipo 1 (sobre el hardware, divide un servidor en decenas/cientos de VMs), **KVM** como motor común de casi todos los competidores (viven sobre Linux), **hiperconvergencia** (cómputo+almacenamiento+red en un bloque gestionado por software) y **VDI** (escritorios completos servidos desde el centro de datos).
- **Ganadores por segmento**: **Nutanix** (rey comercial: +18% de ingresos, hipervisor 100% gratis, migración automática desde VMware, pero no es low-cost); **IBM/OpenShift** (+417% en VMs, KVM + contenedores, con clones binarios gratuitos Rocky/AlmaLinux, aunque curva de aprendizaje dura y excesivo para cargas simples); **Proxmox VE** (ganador open source: Proxmox Datacenter Manager, balanceo automático, respaldo con Veeam; carece de soporte premium a tiempo real y de integradores certificados en LatAm); nichos: Scale Computing (edge, adquirida por Acumera), Verge OS (+80% ARR, migraciones en caliente, clientes como Boeing y NASA), XCP-ng/Xen (soberanía europea, superó el límite de 2 TB por volumen), HPE Morpheus VM Essentials (~600 USD/socket, ahorro hasta 90%), Citrix XenServer 9 (recepción fría) y **Hyper-V/Azure Local** (la tabla a la que se agarra quien ya tiene Windows Server 2025: VMs hasta 240 TB de RAM y GPU compartida, pero con empuje agresivo hacia Azure — la lección Broadcom es no casarse con un proveedor).
- **Tesis final**: «Broadcom forzó a la virtualización a evolucionar» — de un estándar de facto a un abanico de opciones por perfil (estabilidad→Nutanix, Kubernetes→OpenShift, coste/soberanía→Proxmox/XCP-ng, sucursales→Scale Computing).
- Aclaraciones del autor: Broadcom no es china (Palo Alto, Silicon Valley) — es capitalismo salvaje, no geopolítica asiática; en un centro de datos crítico conviven varias soluciones, no hay fidelidad a una marca.

## Relacionado

- Encaja con la línea de la wiki sobre dependencia de proveedores y costes de lock-in (self-hosting como alternativa de soberanía).
- Par con otras historias de «monopolio que castiga a sus clientes» documentadas en el tramo (p. ej. la extorsión de licencias y modelos de suscripción en software empresarial).
