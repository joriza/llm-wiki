# WL-1097 — 8 patrones de API que los desarrolladores senior usan todo el tiempo (Cognix)
![Thumbnail](https://i.ytimg.com/vi/Ed94R7RKGq8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-06-8-patrones-de-api-que-los-desarrolladores-senior-usan-todo-el-tiempo.md (YouTube Ed94R7RKGq8, canal Cognix, 2026-10-06, ES con subs automáticos, 08:16).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — diseño de APIs REST, arquitectura de servicios.

## Qué es

Video educativo animado que recorre **ocho patrones de diseño de API** presentados como pares problema→solución: la tesis es que un API se escribe en minutos, pero diseñar una que sobreviva a millones de peticiones, múltiples clientes y requisitos cambiantes exige reconocer patrones, no memorizar trucos. Cierra con la idea central: el desarrollador senior no pregunta «cómo construyo esta API» sino «qué problemas tendrá esta API dentro de 6 meses».

## Conceptos clave

- **Diseño orientado a recursos**: modelar URLs alrededor de las cosas (usuarios, productos, pedidos) en lugar de acciones (`/delete-products/42` → `DELETE /products/42`); el método HTTP expresa la acción y una colección entendida se traslada a las demás.
- **Paginación**: nunca devolver colecciones completas; páginas pequeñas y predecibles, y para datos enormes y volátiles, **cursores** («dame los registros después de este») en lugar de páginas numeradas.
- **Filtrado y selección de campos**: responder no solo «cuántos datos» sino «qué datos» — filtros por atributo y selección de campos por objeto, para que el cliente nunca descargue lo que no necesita.
- **Idempotencia**: clave única por operación (ej. pago) que el servidor guarda junto al resultado; un reintento tras un fallo de red devuelve el resultado anterior en vez de cobrar dos veces. Hace seguros los reintentos.
- **BFF (Backend for Frontend)**: capa de API delgada por cliente (web, móvil, TV) que combina y adapta los datos a cada necesidad, evitando que el backend se mezcle con la lógica de presentación de todos.
- **API Gateway**: puerta de entrada única en sistemas distribuidos que verifica identidad, aplica rate limits y dirige al servicio correcto — con la advertencia de no convertirlo en la aplicación: la lógica de negocio sigue en los servicios.
- **APIs asíncronas**: para trabajo largo (procesar un video subido), responder de inmediato «trabajo creado», encolarlo, procesarlo en segundo plano y ofrecer consulta de estado (pendiente/procesando/completado).
- **Versionado y evolución**: añadir campos es seguro (los clientes viejos los ignoran); romper compatibilidad exige ejecutar dos versiones en paralelo — «dos versiones son una herramienta, diez son un caos».

## Relacionado

- **Par con** el eje de arquitectura de servicios de la wiki; complementa fuentes de diseño backend y microservicios previas del tramo.
- Cruza con [[resumen-WL-1098-programar-agentes-ia-2026-rsc]] solo en el trasfondo de mantener sistemas vivos a lo largo del tiempo.
