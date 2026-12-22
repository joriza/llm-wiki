# WL-1163 — Hice una fábrica de distros Linux (La Chica de Sistemas)
![Thumbnail](https://i.ytimg.com/vi/Kn1XSxOMVd0/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-12-05-hice-una-fabrica-de-distros-linux.md (YouTube Kn1XSxOMVd0, canal La Chica de Sistemas, 2026-12-05, es con subs automáticos, 09:49).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — construcción de derivadas Debian y toolchain de distros; candidata también a self-hosting si se prioriza el caso de servidor interno.

## Qué es

Alexia (La Chica de Sistemas) presenta **Lexi Builder**, herramienta propia de código público que permite armar una distro Linux basada en Debian en minutos: en la demo, la ISO «Mini Lexi» se construye en **1 minuto 45 segundos** y pesa **290 MB**. Es una versión ultra liviana y de uso público de **Golden Dog Builder**, la herramienta privada con la que desarrolla su distro Golden Dog.

## Conceptos clave

- **Funcionamiento**: igual que Golden Dog Builder — pullea paquetes vía `debootstrap` y arma la distro «capa por capa», entrega la ISO y ofrece test en máquina virtual (programa Lexi, incluido en Golden Dog).
- **Casos de uso pensados**: un profesor universitario que arma una distro con alumnos para aprender cómo funciona Linux; un entusiasta de Debian que quiere un Debian muy a medida con su propio nombre y logo; una empresa con servidores Debian que necesita una versión interna con repos y paquetes predefinidos.
- **Opciones del asistente**: nombre, versión, hostname, color, base Debian (Trixie / Forky-testing / Sid), repos (main, contrib, non-free), perfil mínimo/completo/personalizado, entorno de escritorio, idioma y región, usuarios («para compartir» no guarda datos personales — clave para ISOs distribuibles), instalador de consola propio o **Calamares** si hay entorno gráfico, compresión (por defecto, XZ o GZIP) y omisión de documentación para reducir tamaño.
- **Pausa para retocar a mano**: abre un **chroot** en el desarrollo para añadir logos, iconos o scripts; el proyecto persiste y así se mantiene la distro en el tiempo.
- **Requisitos**: toolchain de **Rust**, `debootstrap` y un sistema base Debian (funciona desde Golden Dog 2 o Debian Trixie).
- **Instalador propio**: de consola, básico, levemente inspirado en Golden Dog Installer (Golden Dog 3); copia el sistema, formatea, prepara Grub. Sin contraseña de root, acceso por sudo.
- **Nota realista**: con la herramienta cualquiera puede distribuir una distro, pero no saldrá algo como Golden Dog — no por superioridad técnica, sino por los años de trabajo acumulados.

## Relacionado

- [[resumen-WL-1166-crackeo-rsa-pelado-nerd]] — ambos tratan la infraestructura técnica de internet desde el lado práctico del mantenimiento.
- Cruza con el ecosistema Debian y herramientas de building de la wiki (dominio informatica/).
