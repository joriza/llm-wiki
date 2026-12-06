# Self-hosting / Homelab

- **Tipo**: página-hub de dominio.
- **Dominio**: `self-hosting/`.
- **Creada**: 2026-11-15 (consolidación final de la playlist de 11 fuentes).
- **Fuentes**: las 11 del dominio — [[resumen-he-cancelado-servicios-streaming-servidor-domestico-gctech]], [[resumen-home-servers-en-2025-pocho-labs]], [[resumen-he-clonado-google-fotos-dropbox-chatgpt-en-local-enreta-domotica]], [[resumen-servidor-casero-todo-en-uno-felipe-m]], [[resumen-como-instalar-pi-hole-en-casaos-bigbeartechworld]], [[resumen-bloquea-ads-malware-pi-hole-pelado-nerd]], [[resumen-so-you-want-to-start-self-hosting-proxmox-tailscale]], [[resumen-the-cloud-is-over-engineered-and-overpriced-tom-delalande]], [[resumen-things-i-stopped-self-hosting-virtualizationhowto]], [[resumen-15-docker-containers-home-lab-virtualizationhowto]], [[resumen-desplegar-apps-con-dokploy-nextgen]].
- **Ver también**: [[proxmox-homelab]] (`general/` — el hipervisor compartido con el dominio) y [[docker-homelab]] (la base transversal).

## El dominio en una línea

El homelab como infraestructura personal: hardware reciclado o mini-PC barato + software libre + despliegue por contenedores, con una crítica transversal a las suscripciones de nube — matizada por el contra-ejemplo de los servicios donde la nube ganó.

## Pilares

1. **Hardware y sistema operativo**: el rango va de la Raspberry Pi y el OptiPlex reciclado al mini-PC x86 refurb ([[resumen-home-servers-en-2025-pocho-labs]] dimensiona por caso de uso; [[resumen-so-you-want-to-start-self-hosting-proxmox-tailscale]] recomienda mini PC x86 sobre Pi). La taxonomía de SO por dificultad: CasaOS (fácil) → Unraid (intermedio) → TrueNAS/Proxmox (avanzado).
2. **Red y DNS**: [[pi-hole]] como bloqueo de ads/malware a nivel de red para todos los dispositivos; acceso remoto sin puertos abiertos vía Tailscale/Cloudflare Tunnel ([[resumen-he-cancelado-servicios-streaming-servidor-domestico-gctech]], [[resumen-so-you-want-to-start-self-hosting-proxmox-tailscale]]).
3. **Despliegue**: [[docker-homelab]] como capa universal; paneles simples ([[casaos]], Portainer) como puerta de entrada, Dokploy como PaaS self-hosted sobre VPS ([[resumen-desplegar-apps-con-dokploy-nextgen]]).
4. **La frontera cloud/self-host** (la contradicción productiva del dominio): Delalande («la nube está sobre-ingenierizada y sobre-precificada» — self-host total para startups pequeñas, [[resumen-the-cloud-is-over-engineered-and-overpriced-tom-delalande]]) vs. VirtualizationHowto («servicios donde la nube ganó» — email, DNS público, gestores de contraseñas; self-hosting intencional, [[resumen-things-i-stopped-self-hosting-virtualizationhowto]]). **Criterio de resolución: no es contradicción dura** — difieren los servicios tratados (aplicaciones web vs. infraestructura crítica de entrega/seguridad) y el costo operacional tolerado (hobby con tiempo propio vs. lab que debe sobrevivir cortes y fallos). El patrón común es deliberar dónde self-hostear, no una respuesta fija.

## Criterios transversales del corpus

- **Hardware reciclado o de bajo consumo como puerta de entrada** (GCtech, Felipe M., Pocho Labs) — con el costo eléctrico 24/7 como límite honesto (Felipe M.: Raspberry sí, laptop no).
- **Ergonomía en gradiente**: panel simple primero (CasaOS), control fino después (Portainer), virtualización si hace falta (Proxmox) — la progresión recomendada por Enreta.
- **El lab debe trabajar para ti, no al revés** (VirtualizationHowto): el self-hosting como elección por servicio y por costo operacional.

## Actualización 2026-11-17 (consolidación T6, tramo 98)

WL-617 ([[resumen-WL617-servidor-casa-cancelado-pepotech]] — en `wl/`): el contrapeso honesto del homelabbing — seis lecciones (síndrome de Diógenes en Docker con regla «2-3 usos/semana o fuera», Jellyfin vs. Plex, Tailscale en vez de puertos abiertos, documentar lo que se toca, RAID ≠ backup con regla 3-2-1, costo eléctrico real 70-90 €/año de una torre vieja vs. mini PC 8.ª gen a 10-15 W) y veredicto «ahorro = no, soberanía = sí» — la contra-voz exacta de WL-200/299/330/339 del dominio, cierra el debate de la «contradicción productiva» con un criterio de decisión claro. Entidad nueva: [[pelado-nerd]] (4 fuentes, la 4.ª en wl/). Cruce: la RAM de WL-615 (tramo 98) es el precio del hardware del homelab.

## Actualización 2026-11-24 (consolidación T25, tramo 105)

WL-734 ([[resumen-WL734-nube-en-casa-nas-scpc]] — SCPC Informática, canal nuevo ×1, sin patrocinio ni afiliación: honestidad inusual): el NAS como «alquiler permanente de tus propios archivos» resuelto en casa — RAID ≠ backup con regla 3-2-1 (la misma lección de WL-617), marco de decisión honesto (qué conviene en nube y qué no) y demo punta a punta en Asustor con Jellyfin como primer contenedor Docker (la misma progresión ergonómica del dominio: panel simple primero). Refuerza el pilar 4 (crítica de la nube) con una voz que recomienda también dónde NO self-hostear.

## Actualización 2026-11-24 (consolidación T32, tramo 108)

WL-769 ([[resumen-WL769-14-apps-docker-danycode]] — DanyCode ×1, serie Docker parte 1/2: promete 14 apps, cubre 10, título inflado señalado; parte 2 aún no procesada): el catálogo en español del stack clásico — Jellyfin, Frigate, AdGuard Home, Nginx Proxy Manager, Pterodactyl, Watchtower («no le des las llaves de la casa»: la única advertencia de riesgo real), Compose, Portainer, Nextcloud, Uptime Kuma — converge con el catálogo de VirtualizationHowto en el mismo patrón (un contenedor por servicio, panel visual primero). Refuerza [[docker-homelab]] y cruza [[pi-hole]] (AdGuard Home como hermano del DNS-bloqueo) y [[decision-home-server]].

WL-770 ([[resumen-WL770-teledrive-nube-telegram-compucenter33]] — Compucenter33 ×1): la contracara del dominio — TeleDrive usa Telegram como «nube infinita y gratis» (login QR, límite 2 GB por archivo con workaround WinRAR). Es lo contrario del self-hosting: un truco sobre la plataforma de un tercero, con riesgo ToS no garantizado a futuro y el propio canal recomendándola solo para datos prescindibles. Refuerza el pilar 4 (crítica de la nube) desde el contraejemplo, en la línea de WL-734.

## Actualización 2026-12-05 (consolidación T63 relevo 1, tramo 112)

WL-843 ([[resumen-WL843-prohibicion-ia-local-teo-tokens]] — Teo Tokens ×1, canal nuevo): la cara «IA» de la soberanía del dominio — la IA local se cierra sin ninguna ley (Crucial cerrada y memoria ×3-4, GPT-OSS/Qwen-Max re-encierrados, abliteration archivada, relato regulatorio Gates-vs-Nvidia/Microsoft, RTX 5090 a 7.821 €) con plan de 3 pasos: guardar pesos (Qwen3-30B-A3B 19 GB + licencia), montar offline (Ollama/llama.cpp + Kiwix con la Wikipedia), comprar 3090 usada de 24 GB (no 5090). La vara de medir: años-de-suscripción — la misma economía del homelab. Cruza [[paradoja-jevons-software]] y abre, con WL-849/850/851, el concepto [[ia-seguridad]] y [[soberania-computacional]].

WL-849 ([[resumen-WL849-shirudo-escudo-ia-kernel-pelado-nerd]] — Pelado Nerd, 7.ª→9.ª fuente contando WL-866/873 pendientes): Shirudo (OpenAI+Cisco, beta open source) — mitigación temporal de CVEs del kernel vía parches eBPF **firmados y aplicados en caliente sin reiniciar**; genealogía BPF→eBPF→Cilium/Tetragon (raíces en Tetragon); arquitectura operadora-firma-registro-CLI con certificados obligatorios («estás cambiando el kernel de una máquina de producción») y flujo agéntico genera→reproduce→testea→aplica; cierre anti-typosquatting («Shirodo» reparte parches vulnerables). La primera fuente del dominio donde la IA es el escudo, no la amenaza. Cruza [[agentes-de-codigo]], [[ia-seguridad]] y [[soberania-computacional]].

## Actualización 2026-12-05 (consolidación T66 relevo 1, tramo 106)

Cinco fuentes del tramo 106 integradas (WL-743/747/749/750/751 — las actualizaciones de [[decision-home-server]], [[docker-homelab]], [[pi-hole]] y [[fazt]] se hicieron en su momento en la ingesta): WL-743 (Jonatan Castro ×1: stack *arr en 4 capas — Prowlarr→Radarr/Sonarr→qBittorrent→Jellyfin en Docker Compose con hardlinks y búsqueda en español vía perfil de calidad de Radarr; cierra la laguna req 3.4 de [[decision-home-server]]), WL-747 (Pelado Nerd: BitTorrent cifra pero no anonimiza — demo iknowwhatyoudownload.com con su IP real, veredicto «no tiene solución»; cruza [[pi-hole]]), WL-750 (Pelado Nerd: el stack *arr completo con Bazarr/Jackett; de config YAML a base de datos; contenido no estrenado; veredicto honesto Jellyfin-vs-Plex — espejo de WL-743), WL-751 (Pelado Nerd 2022: documento histórico del stack FlexGet/Plex que WL-750 abandona — redundancia DNS doble Pi-hole «yo puedo arreglarlo, mi familia no») y WL-749 (Fazt ×20: el menú PaaS que cierra pro-self-hosting — VPS + open source; ya en [[fazt]]). El eje *arr (WL-743+750, ×2) queda cableado como par de implementación del requisito 3.4.
