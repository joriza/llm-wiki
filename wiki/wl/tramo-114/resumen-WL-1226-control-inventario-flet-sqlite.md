# WL-1226 — Construí un control de inventario en Flet + SQLite y lo entregué en 4 días (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/jw1IOxgbd3s/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-25-construi-un-control-de-inventario-en-flet-sqlite-y-lo-entregue-en-4-dias.md (YouTube jw1IOxgbd3s, canal Código Espinoza - Automatiza tu Vida, 2026-08-25, ES con subs automáticos, 08:28).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/** — CRUD de escritorio en Python (Flet + SQLite) para un cliente real.

## Qué es

Caso de desarrollo freelance: un cliente cotizó un sistema de inventario en 3 semanas; el autor lo **entregó en 4 días**, corriendo en la PC del cliente **sin internet, sin servidor y sin suscripción**. La clave no fue escribir código más rápido sino **recortar alcance**: 4 pantallas que el negocio usa a diario y 6 descartadas. Recorre el esquema de datos, la UI en Flet y el despliegue en una máquina sin Python.

## Conceptos clave

- **Criterio de recorte de alcance**: no preguntar «qué funciones le gustaría» (el cliente pide dashboards y PDFs porque los vio en videos) sino **«¿qué haces hoy a mano con el cuaderno?»**. Respuesta: registrar entradas, registrar salidas, buscar stock y ver qué se acaba. Fuera: reportes gráficos, multiusuario con roles, códigos de barra, multi-sucursal, facturación electrónica, dashboard — «si el cliente no lo hace hoy a mano, no lo metas en la versión 1». Muchos proyectos de meses fallan por lo contrario: 15 funciones que pidió el cliente en la reunión y las 15 fallan un poco.
- **Base de datos primero, pantallas después**: la UI se cambia 20 veces durante las pruebas del cliente; el esquema bien pensado no se toca. **SQLite** elegido por cero fricción operativa: un solo archivo, sin servidor, sin usuario/contraseña, sin puerto de firewall — «instalar la base de datos en la máquina del cliente literalmente no es un paso».
- **Esquema de 3 tablas**: `productos`, `movimientos` y `categorías`. **El stock nunca se guarda: se calcula** sumando movimientos — así el número nunca se desincroniza del historial y si algo no cuadra, el historial dice exactamente por qué. Relaciones 1-a-N simples, nada de muchos-a-muchos.
- **Validación en la base, no en la pantalla**: `PRAGMA foreign_keys=ON` (sin esa línea, SQLite no hace cumplir las referencias), `CHECK` en `tipo` (solo entrada/salida) y `CHECK` en `cantidad` (impide salidas negativas, el bug clásico de inventarios mal hechos: un mal tipeo deja el reporte mintiendo semanas). Capa de acceso: una función por operación, sin ORM para tres tablas.
- **UI con tres controles Flet**: data table, campos con validación y diálogos — cubre el 80% de cualquier CRUD. La alerta de stock bajo es una condición al dibujar la tabla (fila roja si stock ≤ mínimo), sin notificaciones ni jobs en segundo plano. Búsqueda con filtrado en tiempo real reutilizando la misma tabla. Hot reload de Flet para iterar la UI.
- **Despliegue real**: `flet build windows` genera un ejecutable con el intérprete embebido (compilado en la máquina de desarrollo, que necesita el workload de C++ de Visual Studio); el cliente no instala nada, doble clic y corre. Detalle fácil de olvidar y caro: verificar que el `.db` distribuido está vacío o con datos reales, no con datos de prueba. Respaldo automático de 10 líneas: copiar el `.db` a una carpeta con fecha en el nombre al cerrar la app.

## Relacionado

- Complementa cualquier contenido de Python aplicado en la wiki (CRUD, SQLite); candidata a cruzar con self-hosting (software local sin nube ni suscripción).
- Tesis transferible a cualquier app de gestión: el ahorro no está en el código sino en decidir **qué no construir**.
