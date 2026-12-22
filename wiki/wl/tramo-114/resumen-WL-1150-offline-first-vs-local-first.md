# WL-1150 — Offline-first vs local-first: dónde vive el dato y por qué importa (Gentleman Programming)
![Thumbnail](https://i.ytimg.com/vi/KevETd53nmc/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-23-offline-first-vs-local-first-donde-vive-el-dato-y-por-que-importa.md (YouTube KevETd53nmc, canal Gentleman Programming, 2026-11-23, ES-419 con subs manuales, 09:26).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — arquitectura de aplicaciones: sincronización, persistencia local y resolución de conflictos (incluye integración pagada con RxDB, señalada y excluida del contenido técnico).

## Qué es

Explicación con demo (app de comandas de restaurante en Angular) de la diferencia entre **online-first**, **offline-first** y **local-first**, centrada en la pregunta «¿dónde vive el dato?». La metáfora del mozo que corre a la cocina por cada pedido (round trip, 100-200 ms de latencia por clic) frente al mozo que anota en su comanda y sincroniza en segundo plano.

## Conceptos clave

- **Online-first**: cada acción es un viaje al servidor; la fibra aporta ancho de banda («una bandeja más grande no acorta el pasillo») pero no elimina distancia ni saltos de red — en el subte, un tren o el wifi de un evento el pasillo se corta.
- **UI optimista + rollback**: el approach clásico muestra el cambio antes de la confirmación y deshace si el servidor lo rechaza; para sobrevivir sin red y sin perder cambios al cerrar la pestaña se acumulan caché persistente, cola de pendientes, reintentos y recuperaciones — es decir, se termina resolviendo persistencia y sincronización a mano.
- **Local-first**: la app lee y escribe en una **base local** y los cambios viajan cuando pueden (**sync** en segundo plano). Offline-first se centra en funcionar sin internet; local-first pone la copia local en el centro del trabajo. **Se superponen, no se excluyen**: el servidor pasa a papel de intercambiar cambios y coordinar lo que ningún dispositivo puede resolver solo.
- **Protocolo de sincronización**: **checkpoint** (marcador «hasta acá ya tengo» — pedir solo cambios desde la comanda 42) y envío del estado esperado junto al cambio para **detectar conflictos** tipo merge de Git.
- **Conflict handler**: en la demo, al editar la misma mesa en dos tablets sin conexión, el handler por defecto de RxDB conserva la versión del servidor y una edición se pierde — **no es un bug sino una decisión de negocio** (combinar «sin sal» + «pide la cuenta» con merge propio, o reglas CRDT cuando ambos tocan lo mismo; los CRDT tampoco adivinan intenciones).
- **Límites honestos**: las operaciones que requieren garantía (reservar la última mesa, stock, pagos) necesitan **coordinación atómica en el servidor** — se puede preparar offline, no prometer que está confirmada; **el navegador puede borrar datos locales** (persistir ≠ backup garantizado; lo no sincronizado sigue expuesto); y las **migraciones** de esquema deben convivir con versiones distintas de la app en cada dispositivo.
- **Demo verificable**: con el servidor apagado se siguen cargando pedidos, recargar los conserva, y al reactivarlo aparecen en la otra tablet; el backend no necesita ser una base RxDB, solo adaptar su protocolo para traer/enviar cambios y avisar novedades.

## Relacionado

- Conecta con informatica/ de la wiki (consistencia, CRDT, sincronización eventual) y con self-hosting/ («sin nube») — consolidación aplazada.
