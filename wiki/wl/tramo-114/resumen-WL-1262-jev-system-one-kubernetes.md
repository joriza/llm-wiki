# WL-1262 — JEV: usando System One en Kubernetes (Pelado Nerd)
![Thumbnail](https://i.ytimg.com/vi/_vjc1EsygVs/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-10-jev-usando-system-one-en-kubernetes.md (YouTube _vjc1EsygVs, canal Pelado Nerd, 2026-11-10, ES con subs automáticos, 14:54).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — agentes LLM de decisión rápida integrados en infraestructura (K8s), patrón System One/Model Two.

## Qué es

Demo de Pelado Nerd sobre **JEV**, un "System One Model": un modelo pensado no para razonar largo sino para **decidir en milisegundos y barato** dentro de un conjunto cerrado de opciones. El marco conceptual es la distinción cognitiva System 1 (respuesta instantánea, heurística) / System 2 (pensamiento lento): un LLM conversacional clásico tarda segundos en "pensar"; JEV precomputa el contexto empaquetado y devuelve una elección de una lista en ~300–600 ms. La apertura usa la escena de Avengers donde Jarvis responde al instante a Tony Stark como caso límite que un modelo tradicional no alcanza.

## Conceptos clave

- **Contrato de uso**: al JEV se le entrega (a) contexto empaquetado de antemano y (b) una **lista de opciones cerrada**; devuelve la elección con nivel de confianza y sin razonamiento visible. El costo es mínimo comparado con un LLM general.
- **Demo 1 — escalado por voz**: clúster k8s con 3 pods; "We have normal traffic" → mantiene 3 (556 ms, 100 % conf.); "low traffic" → escala a 1 pod (365 ms); "high traffic" → 10 pods (100 % conf.). Con `get pods` se verifica que el cambio es real. El modo voz incluso introduce errores de reconocimiento que el modelo resuelve (o "confunde" con 99 % de confianza).
- **Demo 2 — análisis de logs**: dashboard con los logs del clúster; el botón "analyze now" corre dos comandos JEV definidos en archivos YAML: uno genérico (salud de pods: healthy / degraded / unhealthy / unknown) y otro específico de la app (errores 500, base de datos caída, latencia lenta), cada uno con contexto, opciones tipo `choice`, valores válidos y explicación semántica de cada valor. Con inyección de fallos (errores 500, crash de pod, OOMKill) JEV identifica en ~547 ms el problema con la causa raíz (99 % conf., p. ej. "root cause: DB connection" o "image pull: imagen inexistente").
- **Provider**: TypeSave como backend del modelo JEV; el binario local ejecuta `kubectl`, junta pods + eventos de clúster + logs y manda la salida al modelo.
- **Actuación posterior**: la app no solo diagnostica — al detectar "needs attention" dispara acciones (recuperar pods, **alerta a Slack** con severidad y causa raíz); el orador sugiere extenderlo a tickets, páginas de on-call, etc. Cierre: "put everything we got into the cluster" escala el clúster a 10 pods en ~300 ms — el arco Jarvis completado.

## Relacionado

- Concepto transversal: **System One vs System Two en agentes** — mismo eje que el "Group Router" de Hermes 0.23 (WL-1263), que también usa un modelo pequeño y sin razonamiento para repartir mensajes en milisegundos; el video citado por el propio Julio Barroeta como metáfora es este tipo de herramienta.
- [[agentes-de-codigo]] — patrón de arquitectura: LLM grande para razonar, modelo S1 barato para enrutar/decidir; reduce costo y latencia de la capa de orquestación.
- Cruza con self-hosting/infraestructura: diagnóstico automatizado de clústeres con alerting (Slack) en lugar de grep manual de logs.
