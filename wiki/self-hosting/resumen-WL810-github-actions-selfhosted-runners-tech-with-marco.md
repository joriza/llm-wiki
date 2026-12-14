# WL-810 — GitHub Actions Self-hosted Runners | easy devops tutorial ci/cd
![Thumbnail](https://i.ytimg.com/vi/aLHyPZO0Fy0/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2024-04-01-github-actions-selfhosted-runners-easy-devops-tutorial-ci-cd.md`
- **Video**: https://www.youtube.com/watch?v=aLHyPZO0Fy0
- **Canal**: Tech with Marco (1.ª fuente del canal; dev con foco DevOps)
- **Publicado**: 2024-04-01 · **Duración**: 08:29 · **Idioma**: en (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (CI/CD)

## Qué trata

Tutorial corto (8 min) para montar **self-hosted runners** de GitHub Actions en hardware propio (macOS y un droplet de DigitalOcean) y apuntar el workflow a ellos con labels.

## Contenido

- **Por qué self-host**: los runners de GitHub tienen límites (2 core/7 GB RAM y tiempos); si tu build necesita una máquina grande (p. ej. 100 GB de RAM), llega al fin de la fila — conviene hostear el runner propio.
- **La advertencia de seguridad central**: un runner self-hosted **en repo público es peligroso** — si el workflow corre en pull requests y el código a mergear es malicioso, ese código se ejecuta en tu propia máquina. Recomendación práctica: el repo de demostración se crea **privado**.
- **Setup**: Settings → Actions → Runners → New self-hosted runner; elegir SO/arquitectura (Linux x64, macOS, Windows). Demo en dos máquinas: el MacBook Pro propio y un droplet de DigitalOcean creado al vuelo. Config script con autenticación al repo, work directory por defecto, y arranque del proceso — «dos runners funcionando» en el mismo repo.
- **Workflow**: plantilla básica donde lo único a adaptar es `runs-on: self-hosted`; GitHub elige entre los runners registrados (en la demo tocó el MacBook); para enviarlo al droplet se cambia el **label** en el YAML (`runs-on` del label del runner de DigitalOcean) — así se enruta el pipeline a hardware específico.
- **Cierre**: la gracia es instalar en tu servidor los paquetes especiales que el pipeline necesite; pregunta al aire: ¿desplegarías tus pipelines en tu propio hardware?

## Notas críticas

- Tutorial correcto y directo, con la advertencia de seguridad de runners públicos bien puesta (raridad didáctica). Sin patrocinios; petición de suscripción excluida. Garbiñeos menores («yuntu»≈nombre del droplet/Ubuntu, «me os/meOS»=macOS).

## Cruces

- Cruza [[self-hosting]] (runner self-hosted como pieza del homelab), [[agentes-de-codigo]]/hilo DevOps del tramo (WL-800/801/803/807 — CI/CD junto a IaC/Ansible), y WL-802 (jq en pipelines); espejo homelab-CI con [[resumen-WL814-cloudflare-tuneles-homelab-hector-pulido]] (exponer servicios vs ejecutar CI en casa) — hilo ×2 cableado sin página nueva (criterio T32/T37).
