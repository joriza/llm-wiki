# WL-1076 — El error que cometen casi todos al elegir servicio de correos para su app (Fazt Code)
![Thumbnail](https://i.ytimg.com/vi/QfNqn15za6w/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-07-el-error-que-cometen-casi-todos-al-elegir-servicio-de-correos-para-su-app.md (YouTube QfNqn15za6w, canal Fazt Code, 2026-09-07, ES con subs automáticos ES, 21:35).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — backend, servicios de email transaccional y costes de nube.

## Qué es

Explicación de **qué es un servicio de correo transaccional**, por qué un Gmail no sirve para enviar correos desde una aplicación, y comparación de precios y experiencias de las principales plataformas (Resend, Brevo, Mailgun, SendGrid, Mailjet, Mailtrap, MailerSend, SES de AWS, Azure Communication Services y opciones self-hosted).

## Conceptos clave

- **El problema**: una app web dispara correos por eventos (registro, recuperación de contraseña, compra, reembolso, carrito abandonado). El volumen se apila y el backend tendría que implementar **SMTP** y un **sistema de colas** propio — tedioso y escalable a la inversa. Los servicios transaccionales lo resuelven tercerizado: colas internas, cumplimiento de reglas anti-spam, dominios personalizados (`contacto@miempresa.com` en vez de `@gmail.com`) y APIs en varios lenguajes.
- **Panorama de precios** (envío plano por plan):
  - **Resend**: gratis 3.000/mes (límite 100/día); 20 USD/mes por 50.000. Valor añadido único: plantillas como **componentes de React** (integración con Tailwind, reutiliza tu sistema de diseño). Crece caro a escala.
  - **Mailgun**: 15 USD por solo 10.000; 35 USD por 50.000; 1,30 USD por cada 1.000 extra. **Mailjet**: 15 USD por 10.000 y salto directo a 85 USD por 100.000 — sin planes intermedios, donde la plataforma fideliza y gana.
  - **Brevo**: ~16 USD por 10.000 (antes más barata); sí ofrece escalones intermedios. Elegida por su onboarding de cero fricción: crear cuenta → API key → enviar.
  - **Mailchimp**: orientado a **email marketing** (campañas, métricas de apertura/clicks, usuarios no técnicos), no a desarrolladores; 1.000 correos/mes cuestan 20 USD. Muchas plataformas PaaS son *wrappers* caros de servicios crudos: «a menos técnico seas, más caro te sale».
- **La opción por coste: AWS SES** — solo **0,10 USD por 1.000 correos** (los 50.000 de Resend costarían ~5 USD); sin plan fijo, cobro por uso con presupuestos acotables (servicio Budget). Lo usan Netflix, Duolingo y Reddit. Contra: aprobación previa del dominio, configuración cruda, soporte lento. **Azure Communication Services**: comparable (~12,50 USD por 50.000; 1M correos ≈ 250-274 USD/mes) y engloba llamadas programadas y mensajería. **Google**: no tiene servicio transaccional propio; vía API de Gmail/Google Workspace, menos cómodo.
- **Email marketing ≠ correo transaccional**: campañas masivas con analítica (aperturas, clicks, regiones) es otro producto; Mailchimp/Mautic cubren ese nicho.
- **Opciones self-hosted** (instalar «tu propio Resend»): **Billion Mail** (~13.000 estrellas en GitHub), **Mautic**, y **Plume** — este último construido sobre SES (envía SES, añade campañas y analítica encima), activo y el más recomendado; «Send» abandonado (último release 2024).
- **Veredicto**: si sabes código y nube → **SES o Azure** (baratísimo a largo plazo, config más dura — una guía con IA ayuda); si quieres sencillez y poco volumen → **Resend/Brevo/Mailgun**. El valor añadido de Resend (React Email) pesó más antes de que la IA generara el HTML/CSS sin esfuerzo.

## Relacionado

- Cruza con las fuentes de backend/despliegue y self-hosting de la wiki (Billion Mail y Plume como alternativas self-hosted de servicios SaaS).
- Patrón transversal repetido en la wiki: PaaS como wrapper caro de infraestructura cruda de nube («a menos técnico, más caro»).
- El punto sobre React Email vs HTML+CSS generado por IA conecta con la línea de agentes de código / IA generativa.
