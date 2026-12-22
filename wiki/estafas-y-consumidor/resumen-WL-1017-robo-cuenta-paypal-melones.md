# WL-1017 — ¡Me ROBARON la cuenta para comprar MELONES! (hdeleon.net)
![Thumbnail](https://i.ytimg.com/vi/eeiarbg6fg0/hqdefault.jpg)

- **Fuente original**: raw/estafas-y-consumidor/2026-10-13-me-robaron-la-cuenta-para-comprar-melones.md (YouTube eeiarbg6fg0, canal hdeleon.net, 2026-10-13, ES sin subs, 01:48).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto estafas-y-consumidor/**

## Qué es

Anécdota de seguridad personal en formato corto: al autor le robaron la cuenta de una gran tienda online (tipo Walmart/Soriana/Costco/Sam's) y alguien hizo compras con ella (literalmente melones). El video es una advertencia práctica, no un tutorial técnico.

## Conceptos clave

- **Pagos autorizados persistentes**: al pagar con PayPal en estas tiendas, muchas vinculan la cuenta para que los pagos futuros queden autorizados — la siguiente compra no pide reautenticación. Eso convierte el robo de credenciales en robo de dinero directo.
- **Credenciales ya filtradas**: por brechas y reventa de bases de datos, es muy probable que usuario y contraseña de estas tiendas circulen por internet; la fuerza de la contraseña es irrelevante si ya está comprometida.
- **Sin 2FA**: estas tiendas suelen no ofrecer autenticación de dos factores, así que usuario+contraseña bastan para entrar.
- **Patrón del fraude**: las compras fraudulentas se hacen de madrugada (que el dueño no lo vea a tiempo) y el estafador mismo recoge la entrega para no dejar rastro de dirección.
- **Mitigación concreta**: tras cada compra con PayPal en este tipo de tienda, entrar a PayPal y **desautorizar los pagos automáticos** a ese comercio. Además PayPal ofrece apartado de disputa/reclamación, que es como el autor detectó y canceló el cargo a tiempo.

## Relacionado

- Dominio estafas-y-consumidor/ de la wiki: complementa las fuentes de ciberseguridad doméstica y fraude online (robo de cuentas, reventa de credenciales).
