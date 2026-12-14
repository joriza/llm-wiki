# WL-803 — ANSIBLE: LA REINA DE LA AUTOMATIZACIÓN
![Thumbnail](https://i.ytimg.com/vi/yB7oWJbMd3A/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2023-09-18-ansible-la-reina-de-la-automatizacion.md`
- **Video**: https://www.youtube.com/watch?v=yB7oWJbMd3A
- **Canal**: La Chica de Sistemas (5.ª fuente — WL-708 Debian)
- **Publicado**: 2023-09-18 · **Duración**: 15:51 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (automatización/DevOps)

## Qué trata

Charla introductoria a Ansible: origen del nombre, comparación con otros automatizadores (pull vs push), conceptos (ad hoc, playbooks YAML, idempotencia) y demo con CLI + interfaz web.

## Contenido

- **Origen del nombre**: «ansible» lo inventó Úrsula K. Le Guin en *El mundo de Rocannon* (1966) — un dispositivo de comunicación instantánea interplanetaria; retomado en *El juego de Ender* (1977); el desarrollador, fan de la saga, lo adoptó. Historia del proyecto: código libre + Ansible Inc. → vendido a Red Hat en 2015.
- **Qué resuelve**: instalar Apache en 1 server es un `dnf install`; en 600 servers, «no te dan los días del año». Comparación honesta de modelos: Chef/Puppet usan agentes pull (el worker pregunta al master) — configurar esa infra distribuida es «un rey laburo»; Ansible es **push sin agentes**: se conecta por SSH y ejecuta módulos (idempotentes, con detección del gestor de paquetes del destino: apt en Debian, dnf/yum en Red Hat; sudo donde haga falta).
- **Modos de uso**: comandos ad hoc (ej. `ls /tmp` sobre un parque entero) y **playbooks** en YAML («guión teatral»: plays/jobs con tareas ordenadas).
- **Idempotencia**: si el destino ya está en el estado pedido, Ansible no pisa nada — ahorra tiempo y recursos; corren contra Linux, Windows y dispositivos de red (switches, «lo que sea»).
- **Event-driven**: función Automation Events (ASA) — dispara acciones cuando se cumple una condición/evento.
- **Interfaces**: CLI; y plataformas web que lo motorizan — Ansible Automation Platform (paga, Red Hat), AWX/Tower (de las que deriva), Semaphore («completísimo»). **Ansible Galaxy**: catálogo de playbooks ajenos descargables.
- **Demo**: inventario (grupos entre corchetes, comentarios con #) → comando ad hoc `ansible <grupo> -m command -a "lsb_release -a"` (y neofetch) → playbook `chequea-kernel.yml` desde CLI → misma corrida desde Automation Platform: credenciales, proyectos (sincronizados desde Git con directorio de proyecto y link simbólico opcional), botón Launch, salida idéntica.

## Notas críticas

- Tono de charla (tal vez meetup) con garbiñeos sistemáticos del ASR («ansubell/ancedoll/han sido/Hans»=Ansible, «Úrsula leguín/leggin»=Le Guin, «yamel»=YAML, «eba/ASA»=Event-Driven Ansible, «cma Ford/semáforo»=Semaphore, «shell bellísimo»=SSH) — normalizados solo aquí. Sin patrocinios; si hay registro propio del evento, excluido.

## Cruces

- Cruza [[self-hosting]] (automatización de parque), [[la-chica-de-sistemas]] (entidad ×5 a actualizar en consolidación), y el hilo IaC del tramo (WL-800/801 Terraform — contraste declarativo-infra vs configuración-imperativa declarada); WL-802 (jq en pipelines). Umbral IaC ×3 cerrado en relevo 3: página nueva [[infraestructura-como-codigo]].
