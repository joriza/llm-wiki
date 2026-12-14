# WL-801 — AUTOMATIZA tu Infraestructura CLOUD con TERRAFORM | Guía Completa y Laboratorio Práctico con Azure
![Thumbnail](https://i.ytimg.com/vi/VffXZcuzBqc/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2025-02-09-automatiza-tu-infraestructura-cloud-con-terraform-guia-completa-y-laboratorio-pr.md`
- **Video**: https://www.youtube.com/watch?v=VffXZcuzBqc
- **Canal**: Joaquín Gamiz (1.ª fuente del canal)
- **Publicado**: 2025-02-09 · **Duración**: 18:07 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (IaC/DevOps cloud)

## Qué trata

Guía de Terraform orientada a Azure con laboratorio práctico (resource group + red + máquina virtual Windows 11) y dos plugins diferenciadores: análisis de seguridad y de costes.

## Contenido

- **Motivación IaC**: el ejemplo del cambio en 100 máquinas — manual (horas, máquina por máquina vía consola) vs código («Control F y Control V», aplicar y en el peor caso «volver atrás»).
- **Setup Azure**: instalación del CLI (`az login` con suscripción específica — capacidad otorgada al usuario propio, no a un service principal); binario de Terraform vinculado al PATH en Windows.
- **Estructura de 3 archivos**: `main.tf` (estructura), `providers.tf` (qué APIs; requiere el proveedor azurerm con `subscription_id` desde variable) y `variables.tf` — la separación de las credenciales/secretos en variables.tf se presenta como decisión de seguridad (y el propio autor corrige en vivo: la contraseña debería llevar `sensitive = true`; la demo usa una contraseña de prueba que luego cambia).
- **Laboratorio**: resource group (west europe) → virtual network → subnet → NSG/IP pública → VM Windows 11 Pro; orden de definición de arriba a abajo como alternativa a `depends_on`; atributos calculados tras el deploy (ID de la interfaz) que Terraform resuelve solo; ciclo `init` (backend + `terraform.lock.hcl`) → `plan` (diff: «5 cambios») → `apply` → verificación en el portal → `destroy` con refresh de estado.
- **Los dos plugins diferenciadores**: **tfsec** — escaneo de seguridad del código Terraform (instalable también como GitHub Action/checks) para corregir vulnerabilidades antes de aprobar la implementación; **infracost** — estimación del coste mensual del código antes de implementarlo («si se te pasa el presupuesto, bajas ese recurso a uno inferior»). Pitch final de un curso propio («vídeo patrocinado por mí mismo») excluido.

## Notas críticas

- Patrocinio del propio curso del autor señalado y excluido; descuido de contraseña en pantalla autocorregido por el autor y vuelto a señalar. Par complementario de WL-800 (mismo tema, cloud distinto: Azure vs AWS; aquí el valor añadido son tfsec/infracost, ausentes en WL-800). Garbiñeos: «Nick»=NIC, «guina del pastel»=la guinda del pastel, «Wii»=UI/portal.

## Cruces

- Par directo con WL-800 (Terraform AWS) — «IaC» ×3 con WL-803; página nueva [[infraestructura-como-codigo]] creada en relevo 3; cruza [[self-hosting]], [[docker-homelab]]; los plugins tfsec/infracost como micro-concepto «IaC con guardarraíles».
