# WL-975 — ¡Así saqué al Hacker que entró a mi Sistema! (hdeleon.net)
![Thumbnail](https://i.ytimg.com/vi/ATycm0kKRh8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-12-asi-saque-al-hacker-que-entro-a-mi-sistema.md (YouTube ATycm0kKRh8, canal hdeleon.net, 2026-09-12, ES con subs automáticos, 01:27).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — seguridad en aplicaciones cliente-servidor: JWT y revocación de sesiones.

## Qué es

Clip muy corto (1:27) donde el desarrollador de hdeleon.net explica cómo expulsó a un atacante que había entrado en su sistema, y de paso repasa cómo funciona un **JWT (JSON Web Token)** y su gran debilidad: la imposibilidad de revocar una sesión activa.

## Conceptos clave

- **La brecha**: el atacante obtuvo usuario y contraseña — por credenciales reutilizadas, contraseñas iguales en todos lados, o credenciales filtradas de descargas de internet. Con eso entró como un usuario legítimo.
- **Anatomía del JWT**: tres partes — *header* (tipo y algoritmo de firma), *payload* (datos en base64, legibles por cualquiera, solo información que el frontend necesita) y *firma*. Si se modifica el payload, la firma lo detecta.
- **La debilidad estructural**: si un JWT es **robado mientras es válido**, el ladrón puede usarlo hasta que caduque — el mecanismo no ofrece forma de «matarlo» en el momento.
- **La solución aplicada**: no guardar el token completo, sino un **identificador único de sesión en la base de datos**. Al detectar el intruso, se elimina ese identificador («matar» el token/la sesión) y la siguiente petición del atacante a cualquier endpoint falla. Cierre de sesión inmediato sin esperar la expiración del token.

## Relacionado

- Concepto transversal candidato: «gestión de sesiones y revocación» junto a futuras fuentes de self-hosting (cualquier servicio expuesto con autenticación).
- Compensa su brevedad con un patrón accionable: sesión = registro en BD, no solo token sin estado.
