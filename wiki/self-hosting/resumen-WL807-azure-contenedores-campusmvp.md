# WL-807 — Azure: opciones para desplegar contenedores
![Thumbnail](https://i.ytimg.com/vi/2hDOotY_3qw/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2023-05-06-azure-opciones-para-desplegar-contenedores.md`
- **Video**: https://www.youtube.com/watch?v=2hDOotY_3qw
- **Canal**: campusMVP.es (1.ª fuente del canal; expositor: Eduardo, autor de su curso de Docker/Kubernetes)
- **Publicado**: 2023-05-06 · **Duración**: 32:05 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: self-hosting/ (cloud/contenedores — con matices de dominio para lint)

## Qué trata

Repaso de los 5 servicios principales de Azure para desplegar contenedores, con criterios de elección por escenario (monolito vs microservicios, dev/prueba vs producción).

## Contenido

- **1. App Service (PaaS)**: la abstracción de «una web»; soporta runtimes directos y también contenedores con endpoints web/API. Ideal para **monolitos** (una web o API); para apps distribuidas habría que levantar varios App Services independientes con toda la configuración de encaje a mano. Escalado fácil a varias instancias.
- **2. Container Instances (ACI)**: ejecutar 1+ contenedores bajo demanda pagando por CPU/memoria asignada; **sin características productivas** (sin escalabilidad/seguridad avanzadas) → ideal para desarrollo/pruebas y para **extender otros servicios** (p. ej. nodos virtuales de AKS). Detalle técnico: los contenedores de un mismo «grupo» comparten espacio de red (localhost entre ellos); cada grupo tiene el suyo (dos contenedores de grupos distintos pueden abrir ambos el puerto 80).
- **3. Container Apps**: lo más reciente; **Kubernetes por debajo pero sin verlo** — el objetivo es eliminar complejidad manteniendo potencia para microservicios. Integra de serie dos proyectos de la CNCF: **KEDA** (autoescalado por eventos externos — el caso que el escalado básico de CPU/memoria no cubre: consumidor de cola RabbitMQ/Service Bus donde el mensaje tarda más que la cadencia de llegada y ni CPU ni memoria crecen) y **Dapper→Dapr** (building blocks de microservicios).
- **4. AKS (Azure Kubernetes Service)**: Kubernetes manejado — no administras los nodos master ni la API administrativa (que queda protegida y no expuesta al exterior). El más completo y complejo; para cuando necesitas «un Kubernetes completo» y todo tipo de cargas de trabajo. Menciona la integración con ACI (nodos virtuales: pods de un tipo concreto desplegados en nodo virtual con IP efímera).
- **5. Functions**: serverless por eventos («cuando se modifique este registro, ejecuta esto»); se diferencia de App Service en que ante un pico de mensajes levanta instancias **en paralelo** automáticamente; desplegables también como contenedores (→ cualquier lenguaje).
- Cierre: concepto de cluster/nodos/pods de Kubernetes y el valor del managed.

## Notas críticas

- Explicación clara con criterios de decisión explícitos; autopromoción del curso de Docker/Kubernetes del canal al inicio y en menciones — señalada y excluida de la síntesis. Garbiñeos normalizados solo aquí: «Afore el Found/Afore»=Azure, «After visas»=App Services, «ágil/AFI»=grupo (container group), «QR/quer-netes/cuber»=Kubernetes, «vernet»=Kubernetes, «dapper»=Dapr, «queda»=KEDA, «tupper»=(presumiblemente Dapr/building blocks — incierto, señalado), «afip»=IP, «azules»=Azure.

## Cruces

- Par directo con WL-801 (Terraform/Azure) y WL-800 (IaC AWS) — hilo Azure ×2 del tramo; cruza [[docker-homelab]] (contraste: managed cloud vs homelab) y WL-805 (Kafka/colas — el caso de uso exacto de KEDA). Candidata para consolidación: «criterios de elección de plataforma de contenedores» (×1) y actualización del hilo Azure.
