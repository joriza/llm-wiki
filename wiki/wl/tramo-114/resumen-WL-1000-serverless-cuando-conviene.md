# WL-1000 — Serverless: cuándo te conviene y cuándo sale más caro (Torti Code)
![Thumbnail](https://i.ytimg.com/vi/KkG4fSMRmXE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-23-serverless-cuando-te-conviene-y-cuando-sale-mas-caro.md (YouTube KkG4fSMRmXE, canal Torti Code, 2026-09-22 (archivo 09-23), ES con subs automáticos, 12:49).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — arquitectura de sistemas y modelos de cómputo en la nube, explicado desde cero.

## Qué es

Explicación mecánica del modelo **serverless** (AWS Lambda como referencia) con la metáfora de una **cocina oculta por encargo**: tú entregas la receta (la función), la cocina pone estaciones, cocineros y planchas. El nombre engaña — hay servidores, solo que no los administras tú. Objetivo: entender qué pasa desde que llega una petición hasta que la plataforma apaga todo, para predecir cuándo tocará esperar y cuándo conviene (o no) el modelo.

## Conceptos clave

- **Modelo**: subes una función que responde a eventos; el proveedor (Lambda, Cloud Run, Azure Functions) comparte servidores entre muchos clientes y crea un **entorno de ejecución** aislado por función. «Sin servidores» = sin servidores que administrar tú.
- **Arranque en frío**: si no hay entorno libre, la plataforma lo crea, descarga el código y ejecuta el **código de inicio** (p. ej. crear el cliente de base de datos) antes de atender la petición. Según AWS: de <100 ms a >1 s, en <1% de ejecuciones; más común en funciones poco usadas. Después el entorno queda **congelado** y se reutiliza (arranque caliente) — por eso el segundo usuario de las 3:01 responde al instante.
- **Dos partes de la función**: código de inicio (una vez por entorno — la «llave colgada en el gancho») y handler por petición. Mover la conexión a la base de datos a la parte de inicio es la optimización clave: tres lenguajes (JS, Python, Go) imprimieron la línea de inicio una sola vez en tres peticiones.
- **Escalado y concurrencia**: cada entorno atiende una petición a la vez (regla de Lambda; Cloud Run admite varias por entorno). Lo que importa es la concurrencia simultánea, no las peticiones por segundo (5.000 req/s a 20 ms ≈ 100 entornos). Tope por defecto en AWS: 1.000 ejecuciones simultáneas por región.
- **Escalado a cero**: tras un tiempo sin trabajo los entornos se apagan (AWS no publica cuánto; además recicla entornos cada pocas horas). Se cobra por petición y por duración × memoria, medido en ms; sin peticiones, cero coste. Lo que vive fuera (base de datos) se cobra aparte.
- **Límites**: lo que queda en memoria/archivos temporales del entorno no está garantizado (el contador de clicks va en la BD, no en la función); tiempo máximo configurable (~15 min en Lambda); evitar fríos cuesta dinero (concurrencia aprovisionada en AWS / mínimo de instancias en Cloud Run).
- **Cuándo conviene**: tráfico intermitente con ratos en cero y tareas de segundos-minutos (acortadores, formularios, webhooks, procesar una imagen al subirse). Cuándo NO: tráfico alto y constante (pagar por plato sale más caro que la cocina alquilada — servidor propio), procesos que exceden el límite, o latencia de primera respuesta crítica.
- **Bonus**: el video cierra con el gancho hacia caché — un enlace viral consultado miles de veces con el mismo código no debería golpear la BD cada vez.

## Relacionado

- El coste de la elasticidad cruza con [[resumen-WL-997-guardar-json-sql-server-rendimiento]]: en ambos, la decisión correcta se toma midiendo (planes de ejecución / curvas de tráfico), no por moda.
- El bloque de «tráfico alto y constante → servidor propio» empalma con self-hosting; y el costo por complejidad invisible con frontera-industria-ia.
