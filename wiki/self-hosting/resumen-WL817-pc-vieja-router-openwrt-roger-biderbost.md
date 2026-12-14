# WL-817 — Convertir PC VIEJA en un ROUTER POTENTE 🚀
![Thumbnail](https://i.ytimg.com/vi/oPBlSpdY3k8/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2020-08-20-convertir-pc-vieja-en-un-router-potente.md`
- **Video**: https://www.youtube.com/watch?v=oPBlSpdY3k8
- **Canal**: Roger Biderbost (1.ª fuente del canal)
- **Publicado**: 2020-08-20 · **Duración**: 14:54 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (redes/OpenWrt)

## Qué trata

Tutorial paso a paso (2020): convertir una PC vieja con dos placas de red en un router potente instalando **OpenWrt** desde un pendrive booteable, con configuración PPPoE incluida.

## Contenido

- **Setup físico**: PC con dos tarjetas de red PCI — eth1 (aquí «eterna uno») hacia un módem en **modo bridge** (da internet) y eth0 hacia la red local (notebook de prueba). IP del router en la LAN: 192.168.1.1.
- **Pendrive booteable**: bajar la imagen de OpenWrt adecuada para PC (hay muchas variantes; el autor señala la suya) + **Win32 Disk Imager** para grabarla; preparación del pendrive con advertencias (sistema de archivos especial; nombres de archivo que el ASR garbiñea — «menú 2º kaká»≈archivo de imagen/syslinux).
- **Arranque e instalación**: boot por USB (F8, elegir el pendrive Sandisk), instalación «no muy larga», y de ahí configuración por línea de comandos (luego vía web).
- **Recomendación de método**: primero configurar por **PuTTY** (SSH) y recién después pasar a la interfaz web; verificar que detectó ambas interfaces.
- **El problema típico — drivers de red**: algunas placas de red son difíciles de hacer andar en Linux; solución: buscar e instalar el **paquete kmod** del driver desde el repositorio de paquetes de OpenWrt (búsqueda por nombre de chip — «cómo saber qué paquete está relacionado con tu placa»); tras instalarlo, la eth1 aparece en `ifconfig`.
- **Configuración**: Interfaces → agregar interfaz WAN sobre eth1; protocolo **PPPoE** (username «cualquier cosa» según el ISP, service name y concentrador en blanco en el caso ADSL del autor); aplicar → el router obtiene IP pública → internet funcionando en la LAN; ajuste final de physical settings para amarrar interfaces a las placas físicas.

## Notas críticas

- Tutorial práctico honesto (incluye el tropiezo del driver); contenido de 2020 — las imágenes/URLs específicas de OpenWrt pueden haber cambiado, el procedimiento sigue vigente. Sin patrocinios. Garbiñeos sistemáticos del ASR: «open doble verte/open doble barreta»=OpenWrt, «eterna»=ethernet, «pepsi/pensión»≈PC (¿torre?), «win32 dix y mayer»=Win32 Disk Imager, «putin/putt»=PuTTY, «jamás en un clero y efecom»≈ifconfig, «aula vacas»≈opkg/paquetes, «point point over ethernet»=PPPoE, «icp»=ISP, «cndh/shape»=Guardar/Apply.

## Cruces

- Núcleo [[self-hosting]] (router casero = homelab de red) y [[roger-biderbost]] (entidad del canal, creada por umbral ×2 con WL-825 en la consolidación T50 relevo 2); par de red con WL-814 (túneles para exponer servicios — el router OpenWrt sería la base) y WL-810 (hardware propio como plataforma); espejo histórico del hilo «revivir hardware viejo» (PC vieja ×1; el hilo de la fuente siguiente del tramo — el tema se repite en la WL de PC vieja como NAS/server). Micro-concepto candidato: «x86 como router» (×1; hilo router-propio ×3 resuelto en relevo 3 con la página [[router-propio]]).
