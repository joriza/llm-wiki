# WL-873 — JEV: usando System One en Kubernetes
![Thumbnail](https://i.ytimg.com/vi/_vjc1EsygVs/hqdefault.jpg)

- **Fuente original (raw)**: `raw/wl/tramo-112/2026-11-10-jev-usando-system-one-en-kubernetes.md`
- **Video**: https://www.youtube.com/watch?v=_vjc1EsygVs
- **Canal**: Pelado Nerd (9.ª fuente; «Pablo»; el video es anterior en fecha al WL-870 que explica la categoría)
- **Publicado**: 2026-11-10 · **Duración**: 14:54 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí — «Jeff/JEV», «cnetes/cubernetes»=Kubernetes, «Omen Centry»=sponsor)
- **Dominio destino previsto**: agentes-de-codigo/ (o self-hosting/ — DevOps)

## Qué trata

Demo práctica de **JEV** (el modelo de decisión «System One» de TypeSafe que WL-870 explica en teoría) sobre Kubernetes: un servicio que analiza logs/eventos del clúster y devuelve diagnósticos tipados con confianza en ~300-550 ms, con respuesta automática (escalar pods, alertar a Slack).

## Contenido

- **El marco narrativo (Jarvis)**: lo «imposible» de Avengers no es el traje sino la respuesta instantánea con contexto — un LLM tradicional «piensa», busca, redacta: segundos que en urgencia sobran. System One = el reflejo («viene un perro: no analizás escenarios, te movés» — el contexto ya está empaquetado y solo hay que decidir entre opciones).
- **La demo de autoscaling**: clúster de 3 pods + voz → «we have normal traffic» (confianza 100 %, 556 ms, mantiene 3), «low traffic» (365 ms → 1 pod), «high traffic» (→ 10 pods, verificable con `kubectl get`); incluso interpreta mal una pronunciación («no traffic» al 99 % — límite honesto de la confianza).
- **La demo de diagnóstico** (lo más valioso): dashboard con logs del clúster y de la app; botón «analyze now» dispara dos binarios compilados que ejecutan `kubectl` (uno genérico para cualquier clúster, otro específico de la app) y le pasan logs+eventos a JEV vía el provider de TypeSafe. El **esquema de decisiones en YAML**: campos tipados (health: healthy/degraded/unhealthy/unknown; root cause: choice con lista acotada — scheduling/image/DB/500s/slow latency —, min 0/max 5; severidad normal/informational/minor/degraded; need_attention: booleano) + definiciones de cada valor («error 500 = sustained HTTP 500 responses») + instrucciones («analizar diagnósticos, clasificar salud, identificar causa raíz más probable de la lista»).
- **Resultados filmados**: errores 500 → «failing, DB problem» al 99 % con causa raíz; crash de pod → degradado + «root cause: image pull — demo-app:local no existe»; OutOfMemoryKilled detectado al 99 %; recuperación y re-análisis en verde. **El cierre accionable**: si `need_attention`, el servicio manda alerta a Slack (demo pack application failure, root cause DB connection, severity 3) — «podemos conectarlo a lo que queramos, un ticket, lo que sea; la aplicación solo lee la salida de JEV y decide si hace page».
- **El arco**: termina replantando la escena de Jarvis — «put everything we got into the cluster» → JEV responde en 300 ms «escalar a 10». El sponsor (Omen AI/Centry, refrigeración líquida de data centers) declarado y separado de la demo.

## Notas críticas

- El complemento práctico perfecto de WL-870 (la teoría) y de WL-866 (infraestructura): muestra el patrón de uso real — esquema tipado en YAML + salida estructurada con confianza + acción automática condicionada al umbral. Lo interesante para consolidación: el **esquema como contrato** (las opciones y sus definiciones escritas por el humano) es exactamente el papel del «esquema» en la LLM Wiki (WL-872). Limitaciones honestas: demo casera codeada con IA, confianza al 99 % sobre una mala pronunciación (muestra que la confianza no es certeza), un solo proveedor. ASR con garbiñeos densos. Sponsor declarado.

## Cruces

- **Núcleo [[agentes-de-codigo]]** +WL-873 — la demo práctica del patrón System One (par directo con WL-870; trío con WL-846/849). El esquema-YAML-como-contrato cruza con WL-872 (el esquema convierte al modelo en mantenedor disciplinado). Self-healing de pods dialoga con [[self-hosting]] (homelab WL-817/826) y con la observabilidad de WL-805 (pipeline logs→Kafka→análisis). Previsto agentes-de-codigo/.
