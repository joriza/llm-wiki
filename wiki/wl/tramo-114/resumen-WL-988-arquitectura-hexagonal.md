# WL-988 — ¿Qué es la arquitectura hexagonal y qué gano con ella? (Torti Code)
![Thumbnail](https://i.ytimg.com/vi/lsSe7kOkVjE/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-20-que-es-la-arquitectura-hexagonal-y-que-gano-con-ella.md (YouTube lsSe7kOkVjE, canal Torti Code, 2026-09-20, es (subs automáticos), 13:24).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica-teoria/** — patrón de arquitectura de software (puertos y adaptadores).

## Qué es

Explicación pedagógica de la **arquitectura hexagonal** (puertos y adaptadores) mediante la analogía de un banco: las reglas del negocio viven en un **núcleo** central que no conoce a nadie; las puertas de entrada (cajero, app, ventanilla, chat) y las ventanillas de salida (saldo, movimientos, avisos) se **adaptan** a los contratos que publica el núcleo, nunca al revés. Todo se ilustra con una tienda en línea (regla: no reservar más stock del que hay, avisar si quedan ≤5) escrita en Python, JavaScript y Go.

## Conceptos clave

- **Núcleo (dominio)**: la regla de negocio como función pura que no importa nada de afuera (ni web ni base de datos). **Puerto de entrada**: contrato con lo único que se le puede pedir (p. ej. `reservar(producto, cantidad)`). **Puertos de salida**: contratos que el núcleo escribe para lo que necesita (guardar/buscar, avisar).
- **Adaptadores**: implementaciones intercambiables de los puertos (REST/servidor web y terminal como entrada; SQLite, Postgres, en memoria o consola/correo como salida). El **ensamblado** es un único archivo de arranque con una línea por adaptador.
- **Historia**: Alistair Cockburn lo publicó en 2005; el hexágono no tiene significado (podría ser un octágono), solo da espacio para dibujar. **La única regla es la flecha: todas las dependencias apuntan hacia dentro** (los adaptadores conocen al núcleo, no a la inversa).
- **Beneficio 1 — pruebas rápidas**: 800 pruebas contra el adaptador en memoria tardaron 12 ms vs. 5,8 s contra Postgres real (~500× más rápido). La regla se prueba mil veces sin base de datos; la BD real se prueba aparte y con menos casos.
- **Beneficio 2 — cambiar de infraestructura**: migrar de SQLite a Postgres = 37 líneas de adaptador nuevo + 2 líneas en el arranque; núcleo y pruebas intactas. Referencia al caso Netflix (2020): cambio de fuente de datos en 2 horas con una línea.
- **Contraste con el código acoplado**: la regla copiada dentro del servidor y la terminal divergen (umbral 5 vs. 10), hay que tocar 3 archivos para cambiar de BD y probar exige levantar servidor + BD. La diferencia entera es hacia dónde apuntan las flechas.
- **Costos y límites**: la versión hexagonal pasa de 3 a 11 archivos; la guía de patrones de AWS lo admite: solo se justifica con varias entradas/salidas o si van a cambiar con el tiempo. Un script, un CRUD sin reglas o la tiendita de una ventanilla no lo necesitan. Las reglas dependientes del canal (límites por cajero) van en el adaptador, no en el núcleo.
- **Clean/Onion Architecture**: misma flecha hacia dentro dibujada en círculos (Robert Martin lo reconoce); el patrón no dicta cómo organizar el núcleo por dentro.

## Relacionado

- Conecta con la teoría de arquitectura de software de la wiki (separación de responsabilidades, testabilidad).
