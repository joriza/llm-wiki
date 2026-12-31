# WL-1283 — Un Solo Servidor de Netflix Mueve 400 Gbit/s Sin Usar Linux (El Inventor Sabelotodo)
![Thumbnail](https://i.ytimg.com/vi/tGMBop08PkU/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-115/2026-12-29-un-solo-servidor-de-netflix-mueve-400-gbit-s-sin-usar-linux-el-sistema-que-le-ga.md (YouTube tGMBop08PkU, canal El Inventor Sabelotodo, 2026-12-28, es con subtítulos automáticos, 13:44).
- **Dominio**: `informatica/` — infraestructura, sistemas operativos y redes a escala.

## Qué es

Divulgación sobre por qué Netflix eligió FreeBSD para sus servidores de borde Open Connect: licencia permisiva frente a GPL, eliminación de copias de memoria en el camino del cifrado (sendfile, cifrado en núcleo y offload a la tarjeta de red) y coherencia de un sistema completo. Repasa el linaje BSD previo a Linux, el juicio AT&T/Berkeley (1992-1994) que le costó la masa de usuarios, y su presencia oculta en PS5, Switch, Junos y el WhatsApp original.

## Conceptos clave

- **Open Connect**: servidores propios de Netflix dentro de los edificios de los ISP; descargan de madrugada el catálogo regional y sirven a pocos kilómetros del usuario. El sistema operativo es FreeBSD.
- **Escala**: 2020: 200 Gbit/s por máquina; 2021: 400 Gbit/s (>25.000 streams 4K a ~15 Mbps cada uno); un año después rozaron 800 Gbit/s por servidor. Netflix mantiene su versión afinada y devuelve mejoras al proyecto principal (caso de estudio 2024).
- **Cuello de botella real**: no la red ni los discos, sino la memoria al copiar el bloque cuatro veces (disco → núcleo → programa de cifrado → núcleo → red). Solución de tres pasos: `sendfile` (disco a red sin pasar por programa), cifrado dentro del núcleo y delegación del cifrado a circuitos de la tarjeta de red.
- **Licencia**: FreeBSD permisiva (permite adaptar y no publicar cambios), útil para cajas propietarias de Sony/Netflix; GPL de Linux obliga a publicar cambios del núcleo distribuidas.
- **Filosofía**: Linux es solo el núcleo más cientos de distribuciones; FreeBSD es un sistema completo (núcleo, utilidades, manuales) mantenido por un proyecto único. Joyas: ZFS de fábrica (checksums contra corrupción, snapshots) y jaulas (jails, año 2000, 13 años antes que Docker). Coste: controladores de hardware (portátiles/wifi), irrelevante cuando el hardware se elige primero (consolas, bastidores).
- **Historia**: BSD nace en Berkeley a fines de los 70 (contribuyó a la pila de red de internet), FreeBSD 1.0 en noviembre de 1993 (Linux apareció en 1991). Demanda de AT&T litigada 1992-1994: la incertidumbre legal empujó a empresas y universidades hacia Linux.
- **Presencia actual**: PS5 y enrutadores Juniper (Junos), código de red en Switch, primeros servidores de WhatsApp (migrados a Linux hacia 2019). FreeBSD 15 (diciembre de 2025): el sistema base puede instalarse y administrarse con la misma herramienta de paquetes.
- **Recomendación práctica**: probar FreeBSD en servidores, cajas ZFS, cortafuegos o redes estables; para portátil diaria o gaming, Linux.

## Relacionado

- Sistemas operativos y redes; cruza con [[informatica]] y con la línea de historia de la informática.
