# WL-800 — Curso Completo de Terraform | De Principiante a Profesional (IaC)
![Thumbnail](https://i.ytimg.com/vi/Z94DYoF5ufg/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2023-06-13-curso-completo-de-terraform-de-principiante-a-profesional-aprende-infraestructur.md`
- **Video**: https://www.youtube.com/watch?v=Z94DYoF5ufg
- **Canal**: Javier Pinilla (1.ª fuente del canal; se presenta como ingeniero)
- **Publicado**: 2023-06-13 · **Duración**: 42:27 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (IaC/DevOps cloud)

## Qué trata

Curso condensed (42 min) de Terraform: concepto, ciclo de comandos, variables, funciones HCL, count/for_each, módulos (VPC de la comunidad), outputs y gestión de entornos con workspaces — todo demostrado contra AWS.

## Contenido

- **Qué es**: herramienta de IaC que se interpone entre el equipo y la API del proveedor cloud (CSP); beneficios: trazabilidad, automatización de cambios, estandarización y colaboración. Instalación por binario o gestor de paquetes; usuario IAM de solo CLI con Access Key (advertencia explícita: nunca en código/comentarios — «no lo vamos a volver a ver»).
- **Ciclo básico**: `init` (descarga proveedores/módulos, backend = dónde vive el estado; la carpeta `.terraform` y `terraform.tfstate` no se tocan a mano), `fmt` (formato estándar — buen paso de pipeline), `plan` (dry-run con diff), `apply` (con confirmación o `-auto-approve`), `destroy`. Demo completa con una EC2 t2.micro + AMI Ubuntu.
- **Variables**: orden de prioridad — interactiva > `default` > variable de entorno `TF_VAR_*` > archivos `terraform.tfvars`/`.json` (carga automática) o `-var-file`; `sensitive = true` para Access/Secret Key; **locals** para tags derivados y **outputs** (p. ej. IP privada) consumibles por otros stacks.
- **Lenguaje HCL**: tipos lista/map/set, funciones integradas (numéricas: abs/floor/log; strings: format), interpolación `${}`, iteración con `count` y `for_each` (3 instancias + CloudWatch log group por servicio, outputs como diccionario key→IP).
- **Módulos**: uso del módulo comunitario `terraform-aws-modules/vpc` (VPC + subnets + internet gateway) para no «hacer muchísimas llamadas con la API»; creación en cadena de Security Group (source = SG del módulo) e instancias; Terraform resuelve el orden de dependencias solo («la magia»); drift: modificar código → `plan` detecta el faltante → `apply` lo repone; `destroy` limpia todo con un comando.
- **Entornos**: dos enfoques comparados — carpetas por entorno (test/prod: menos sorpresas, más duplicación y error humano) vs **workspaces** (mismo backend compartido → riesgo de seguridad; `terraform workspace list/new/select`); condicionales `workspace == "producción"` con count 2 vs 1 y nombres con `workspace.name`+`count.index`. El autor usa workspaces para la demo final (16 elementos, destroy por workspace).

## Notas críticas

- Curso sólido, denso y punta a punta (nivel introductorio-profesional declarado); advertencias de seguridad correctas (keys sensibles, no consolar al usuario IAM). Sin patrocinios. Garbiñeos normalizados solo aquí: «terr/teraf/tf»=terraform, «s2/ess do»=EC2, «bpc»=VPC, «lck groups»=Log Groups, «tfbs»=tfvars.

## Cruces

- Cruza [[self-hosting]] (IaC como disciplina contigua al homelab), [[docker-homelab]] (mismo espíritu declarativo/Compose), WL-683 (carrera cloud); umbral IaC cerrado en relevo 3: página nueva [[infraestructura-como-codigo]] (WL-800/801/803; el patrón declarativo lo comparte Docker Compose WL-769).
