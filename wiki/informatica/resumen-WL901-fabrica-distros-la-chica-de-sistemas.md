# WL-901 — Hice una fábrica de Distros Linux
![Thumbnail](https://i.ytimg.com/vi/Kn1XSxOMVd0/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-12-05-hice-una-fabrica-de-distros-linux.md`
- **Video**: https://www.youtube.com/watch?v=Kn1XSxOMVd0
- **Canal**: La Chica de Sistemas (7.ª fuente — WL-708/803 + entidad consolidada a 6 en T66; Alexia)
- **Publicado**: 2026-12-05 · **Duración**: ~9:20 · **Idioma**: es (subtítulos automáticos es)

## Qué trata

Tutorial paso a paso para construir una distro Linux propia con **Golden Dog Builder** (herramienta para armar ISOs basadas en Debian) — de cero a ISO en 1 minuto 45 segundos.

## Contenido

- **Golden Dog Builder**: herramienta ultra liviana de uso público que arma ISOs basadas en Debian; el demo con su propia versión «Golden Dog» funcionando de manera similar.
- **La configuración**: nombre visible («Mini Lexi 1.0»), color, base (Debian Trixie/Forky [Testing]/Sid), idioma y región (castellano, Buenos Aires, teclado latin), usuarios (no recomienda agregar ninguno — «si dice para compartir»), calamares como instalador si hay entorno de escritorio, omitir documentación para que la ISO pese menos.
- **El chroot**: «esto básicamente lo que va a hacer es abrir un chroot en el desarrollo para ponerle un toquen de desarrollo» — así se mantiene la distro.
- **La construcción**: «pulear vía de bootstrap» → **1 minuto 45 segundos** para la ISO propia basada en Debian.
- **La prueba**: VM con Golden Dog (herramienta integrada para levantar una máquina virtual sencilla) → Mini Lexi 1.0 arranca → cat /etc/os-release → instalación con Calamares (pregunta disco, contraseña root, etc.) → arranca con el entorno de escritorio instalado.
- **El detalle**: si instala entorno gráfico, «hay que instalar el toolchain de Rust en la versión que estoy utilizando» (dependencia de la herramienta).

## Notas críticas

- Tutorial correcto y práctico: la herramienta (Golden Dog Builder) es real y el proceso está filmado completo (configuración → construcción → prueba en VM → instalación con Calamares). La distro resultante es básica («hace lo que tiene que hacer, muy sencillito») pero la demo es honesta. El detalle de Rust como dependencia del toolchain es correcto. La Chica de Sistemas ×7 — el registro de la entidad es de calidad técnica sólida. ASR con garbiñeos menores. Sin patrocinios; CTA de redes.

## Cruces

- **[[el-bit-informado]]/[[la-chica-de-sistemas]]** — par del dominio Linux/escritorio. El «hice una fábrica de distros» dialoga con WL-892 (generalista: «empiezo, descubro lo que no sé, aprendo exactamente eso, aplico y continúo») y con WL-896 (Vim: la filosofía «menos es más» en software). Previsto informatica/.
