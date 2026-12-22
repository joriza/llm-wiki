# WL-1263 — Hermes 0.23 cambia todo: tu primer equipo de agentes desde cero (Julio Barroeta | IA & Ciber)
![Thumbnail](https://i.ytimg.com/vi/mFuV9YYztjI/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-14-hermes-0-23-cambia-todo-tu-primer-equipo-de-agentes-desde-cero.md (YouTube mFuV9YYztjI, canal Julio Barroeta | IA & Ciber, 2026-11-14, ES con subs automáticos, 35:41).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto agentes-de-codigo/** — orquestación multiagente, operaciones de agentes y su negocio asociado.

## Qué es

Tutorial completo sobre **Hermes Agent 0.23** (Nous Research, gratuito y open source): qué es un agente ("un cerebro en un bote" → cerebro con cuerpo, mediante el "arnés"), las novedades de la 0.23, y dos montajes guiados de una "oficina de agentes" — uno a mano (Estudio Lumen) y otro sistematizado con un kit descargable (Academia Norte) — terminando en el modelo de negocio de vender el montaje y su mantenimiento.

## Conceptos clave

- **Novedades 0.23**: (1) **salas que se organizan a sí mismas** — ya no hace falta @nombrar al agente: la sala decide quién contesta, eliminando el "agente director" intermedio que él usaba antes; (2) workspace completo en el navegador/móvil (antes solo escritorio o Telegram); (3) un **centro único de mensajes** (antes cada sitio tenía su copia y se perdían o duplicaban); (4) **rutinas que publican en la sala** en vez de escribir al usuario, permitiendo que el engranaje corra sin intervención humana.
- **Las 4 piezas de un equipo**: agente (perfil: ficha, memoria, herramientas/skills), **sala** (chat de grupo de 2–6 agentes), **reparto** (quién responde cada input) y **rutina** (trabajo programado, "el reloj", p. ej. el parte diario de las 8).
- **Tres modos de reparto**: "todos contestan" (pagas ×4 — el error que lo dejó sin créditos dos veces), una "jefa" que lee y reparte (gasta un turno entero por mensaje), y la **automática**: una consulta cortita que lee la sala y las fichas y decide — equivale a un "System One" tipo JEV. Configurable vía `hermes model` → Group Router; él usa DeepSeek V4.1 Flash por OpenRouter **con reasoning desactivado** (si no, asigna mal).
- **Las fichas deciden el reparto**: una ficha vaga ("ayuda con lo que haga falta") inutiliza el router; la de Nico ("contesta a quien pide precio y prepara presupuestos con la tarifa") lo deja claro. Los agentes se invocan entre sí con @nombre (falla por un solo carácter); al humano lo llaman con @user. Límite de seguridad: ~3 rondas y 10 mensajes por mensaje del usuario, luego la sala se para y pregunta — freno contra bucles de agentes "discutiendo la inmortalidad del cangrejo" (y contra el gasto de tokens).
- **Notas compartidas de la sala**: reglas vigentes para todos (nada de claves en el grupo; nada se envía al cliente sin aprobación de @user; todo pasa por la revisión de la coordinadora Tomoko — precio, fecha, tono).
- **Montaje a mano (Estudio Lumen)**: crear bots quitando la herramienta terminal (mínimo privilegio), modelo barato para todo (GLM/Lib-SIC 4.1 Flash vía OpenRouter), sala con propósito y notas, reparto automático. La instalación en **VPS** (con localhost routado al servidor) hace que los agentes vivan aunque el PC se apague; **snapshot del VPS antes de actualizar** es paso obligatorio.
- **Montaje sistematizado (Academia Norte)**: una "configuradora" con IaC (infraestructura como código, de su paso por seguridad cloud): las fichas, skills, casos de ejemplo y salas se generan desde archivos versionados — segundos en vez de minutos, sin errores manuales y portable entre clientes. Error real en cámara: la rutina creada mencionaba @Tomoko sin el sufijo correcto y no disparaba — la config copiada de otro entorno rompe por detalles de nombres.
- **Reglas de oro para vender el servicio**: **un cliente, un Hermes** (el aislamiento es débil: cada agente ve lo que ve el usuario del servidor; mezclar clientes filtra datos), mínimo acceso por agente (sin terminal casi nunca), controlar el gasto (reparto automático con modelo barato + frenos de sala), y snapshot/backup antes de cada actualización porque "cada update puede romper algo". Tres productos vendibles: montar el equipo, mantenerlo, y conectarlo al entorno del cliente (WhatsApp, web abierta a internet = las dos operaciones que más cuidado piden).

## Relacionado

- [[agentes-de-codigo]] — pieza central del dominio: orquestación multiagente tipo oficina, con los mismos problemas de la wiki (costo, bucles, permisos mínimos, IaC).
- Cruza con WL-1262 (JEV/Pelado Nerd): el Group Router de Hermes es exactamente el patrón System One — modelo pequeño sin reasoning para decisiones de milisegundos.
- Concepto transversal: **infraestructura como código aplicada a agentes** — mismo principio que las configuraciones versionadas en self-hosting.
- Seguridad: mínimo privilegio por agente y aislamiento por cliente conectan con la página de buenas prácticas de seguridad de agentes.
