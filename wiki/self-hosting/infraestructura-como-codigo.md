# Infraestructura como código (IaC)

- **Tipo**: página de concepto (umbral ×3 — WL-800/801/803, todas del tramo 111; cerrado en relevo 3).
- **Dominio sede**: `self-hosting/`.
- **Creada**: 2026-11-29 (consolidación T50 relevo 3 — candidata registrada en lectura-tramo111.md TOTALES como «IaC ×3»).
- **Fuentes que la tratan**: [[resumen-WL800-curso-terraform-iac-javier-pinilla]] (Terraform contra AWS: ciclo init/plan/apply/destroy, estado, HCL, módulos, entornos) · [[resumen-WL801-terraform-azure-joaquin-gamiz]] (Terraform en Azure + tfsec/infracost pre-deploy) · [[resumen-WL803-ansible-reina-automatizacion-chica-de-sistemas]] (Ansible: push sin agentes por SSH, idempotencia, playbooks).

## El concepto

**La infraestructura se declara, versiona y aplica — no se configura a mano**: tres fuentes, dos herramientas complementarias del mismo principio declarativo.

- **Provisionamiento (Terraform)**: la infraestructura como estado declarativo — plan antes de apply, drift detectable, módulos reutilizables (VPC), entornos por carpetas vs workspaces; WL-801 añade los **guardarraíles pre-deploy**: tfsec (seguridad) e infracost (coste) como plugins que evalúan el plan antes de tocar la nube.
- **Configuración (Ansible)**: sobre las máquinas ya provisionadas — push sin agentes por SSH, idempotencia (no pisa si ya está en estado) y playbooks YAML versionados; el contraste explícito de WL-803 con el pull agéntico de Chef/Puppet.

## Criterio compartido

Terraform y Ansible no compiten: resuelven capas distintas del mismo pipeline (provisionar → configurar), y las dos fuentes Terraform coinciden en la higiene no negociable — secretos fuera del estado y fuera del código (variables sensibles, WL-801) y claves IAM de solo CLI con advertencia (WL-800). El espíritu es el mismo que [[docker-homelab]] aplica a las aplicaciones: el declarativo versionado reemplaza la receta manual.

**Nota de hilo Azure**: WL-800/801/807 (contenedores Azure) forman un hilo Azure ×3 dentro de este dominio — cableado aquí y en [[docker-homelab]] sin página propia (criterio T32/T37).

**Ver también**: [[self-hosting]] · [[docker-homelab]] · [[la-chica-de-sistemas]] (WL-803).
