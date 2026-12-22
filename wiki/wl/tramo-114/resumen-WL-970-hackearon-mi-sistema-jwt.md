# WL-970 — 🔥 Hackearon mi sistema… pero estaba preparado (hdeleon.net)
![Thumbnail](https://i.ytimg.com/vi/iRNQELLy7F8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-10-hackearon-mi-sistema-pero-estaba-preparado.md (YouTube iRNQELLy7F8, canal hdeleon.net (Héctor de León), 2026-09-10, ES con subs automáticos, 10:07).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — seguridad de aplicaciones: revocación de sesiones JWT.

## Qué es

Incidente real contado por Héctor de León: un domingo por la noche varios usuarios de uno de sus sistemas recibieron un correo de extorsión-trolleo («has sido hackeado…»). Investigación con logs incluida y explicación del mecanismo de revocación instantánea de sesiones que tenían preparado, que convirtió un desastre potencial en una anécdota controlada.

## Conceptos clave

- **Qué pasó realmente**: un atacante entró con credenciales de un usuario legítimo (probablemente robadas — reutilización de contraseñas o malware) y usó el módulo de avisos del sistema para enviar una notificación masiva por correo. No hackeó el sistema: hackeó **al usuario**, «la parte más vulnerable del sistema», que no se puede controlar como la infraestructura ni los ataques de fuerza bruta.
- **Los logs como herramienta forense**: el registro de sesiones (quién entró, desde dónde, a qué hora, qué hizo) reveló que todo se hizo con formularios del propio sistema, sin scripts ni automatización — señal de un atacante con poco conocimiento técnico.
- **Protocolo de contención**: al detectar el incidente, mecanismo preexistente → botar la sesión activa al instante, cambiar la contraseña; el atacante queda sin capacidad de acción.
- **El problema del JWT**: header (algoritmo) + payload (legible en base64, sin datos sensibles) + firma (detecta modificaciones). Diseñado para funcionar sin tocar el backend: una vez emitido, no se consulta base de datos — pero si el token es robado (extensiones maliciosas que roban tokens del navegador), sigue válido **hasta que caduca** (5–15 min es mucho).
- **Solución: versionado de tokens en Redis**: en la base de datos caché de rápido acceso se guarda solo un identificador/versión del token por usuario (no el JWT completo); cada petición comprueba que la versión del payload siga activa. Alternativa equivalente: lista negra de tokens baneados. Al detectar el intruso se mata el identificador y la siguiente petición a cualquier endpoint recibe 401.
- **Interceptor de frontend como red de seguridad**: un interceptor HTTP detecta el 401, limpia la sesión y redirige al login — un F5 o un clic basta para botar al usuario activo. Conjunto: revocar token + cambiar contraseña = incidente cerrado.

## Relacionado

- Encaja en la línea de seguridad práctica de aplicaciones web (JWT, Redis como caché, logs forenses); el tema del usuario como eslabón débil cruza con el patrón de reutilización de contraseñas y robo de sesiones.
