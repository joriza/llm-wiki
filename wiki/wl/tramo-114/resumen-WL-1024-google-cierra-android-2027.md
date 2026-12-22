# WL-1024 — Google cierra Android en 2027 (y nadie lo va a parar) (PepoTech)
![Thumbnail](https://i.ytimg.com/vi/NLxyj4uwksA/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-10-15-google-cierra-android-en-2027-y-nadie-lo-va-a-parar.md (YouTube NLxyj4uwksA, canal PepoTech, 2026-10-15, es con subs automáticos, 18:26).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto critica-tecnologica/** — crítica al cierre de Android, control de instalaciones (portero/desarrollador) y poder de plataforma.

## Qué es

Análisis argumentado del **cierre progresivo de Android**: desde el 30 de septiembre, en Brasil, Indonesia, Singapur y Tailandia, Google Play y las tiendas de Samsung, Xiaomi, Oppo, Vivo, Honor y Transsion solo instalan apps de desarrolladores **verificados por Google** (identidad verificada + 25 USD); el plan es global en **2027**, incluyendo APKs descargadas de internet, F-Droid o Aurora Store. El video investiga quién podría pararlo y concluye que nadie tiene incentivo para hacerlo.

## Conceptos clave

- **El «portero»**: analogía de la discoteca — la puerta (instalar fuera de la tienda) sigue abierta, pero Google controla la lista. «Flujo avanzado» para instalarse sin registro: activar opciones de desarrollador, reiniciar, **esperar 24 horas** y confirmar con huella — incluso en un móvil propio.
- **Contexto regulatorio**: el 2 de julio de 2026 el TJUE confirmó la multa de **4.125 M€** por abuso de posición con Android; el 22 de julio (orden del juez de Epic) empezaron a aparecer tiendas de la competencia en Google Play en EE. UU.; el 23 de julio Bruselas multó con **890 M€** por la DMA. Pero ninguna acción toca la puerta: se obliga a abrir la tienda, no a quitar el portero.
- **Historia del cierre gradual**: 2010 abierto de verdad (primer tweet de Andy Rubin con los 5 comandos para compilar Android); 2011 hackeo de kernel.org → código a servidores privados de Google; 2012 Play Services cerrado + bloqueo a Acer/Alibaba; 2013 abandono de apps AOSP (teclado, cámara, calendario) y contrato «todo o nada» con fabricantes; 2018 multa de 4.343 M€ → licencias de hasta 40 USD por móvil en Europa; 2025 desarrollo de Android privatizado (código solo cuando está terminado, dos publicaciones al año).
- **La tesis de Schmidt revelada en el juicio Oracle (2012)**: Android se regaló a fabricantes para que el buscador de serie no cayera en manos de Microsoft; la Comisión Europea lo resumió en 2018: «usó Android como vehículo para afianzar el dominio de su buscador».
- **Quién podría frenarlo y por qué no**: fabricantes (sus 6 tiendas entraron al sistema de Google para no salir en noticias por un troyano); jueces (las multas tocan buscador y pagos, no la instalación); Bruselas (sin investigación sobre el portero, y Apple notariza igual en Europa); gobiernos (bancos de Brasil, ministerios de Indonesia/Tailandia, ciberseguridad de Singapur y la cartera digital de la UE **exigen Play Integrity** — el portero les sirve contra estafas).
- **Riesgo real según el autor: control de masas, no malware**. El argumento de seguridad (90× más malware fuera de la Play Store) no muestra metodología; el precedente es la remoción de apps de aviso de inmigrantes (Ice Block, Red Dot) y el poder de vetar a un desarrollador de la lista. La EFF ya avisó del camino hacia la censura.
- **Únicas salidas**: ROMs sin certificación de Google (LineageOS ya anunció que desactivará el verificador si llega vía servicios de Google), móviles con Linux (aún no listos para todo) y desbloqueo de bootloader — cada vez más cerrado (el Pixel cobra por desbloquear y pierde IA; el Pixel 10 no permite volver a versión anterior). Test casero: ajustes → opciones de desarrollador (7 toques en número de compilación) → «desbloqueo OEM».

## Relacionado

- Cruza con [[frontera-industria-ia]] en el eje «plataformas que cierran» y con la historia de la wiki sobre Android (el abierto como única vía para ganar).
- Contraste con la crítica de software propietario y con la fuente de apps propias fuera de la Play Store (el caso Pepomote, publicada en GitHub).
