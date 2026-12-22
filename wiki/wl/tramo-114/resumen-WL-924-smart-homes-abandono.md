# WL-924 — Why We All Gave Up on Smart Homes (Slidebean)

![Thumbnail](https://i.ytimg.com/vi/dVM3fzPavMg/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-05-18-why-we-all-gave-up-on-smart-homes.md (YouTube dVM3fzPavMg, canal Slidebean, 2026-05-18, EN con subs automáticos, 33:37).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto critica-tecnologica/** — análisis del fracaso del IoT doméstico; toca self-hosting (Home Assistant) como salida.

## Qué es

Investigación de Slidebean sobre por qué la casa inteligente prometida por Hollywood nunca llegó: «una de cada tres personas en EE.UU. está frustrada con su smart home». Tesis: el fracaso no es de configuración ni de un producto, sino **estructural** — un sistema fragmentado en protocolos incompatibles, negocios no recurrentes y walled gardens que mueren convirtiendo los dispositivos en ladrillos. (El bloque de Emergent es patrocinio y se excluye.)

## Conceptos clave

- **Los smart homes de los 90 funcionaban porque eran cerrados**: sistemas instalados por profesionales (Crestron, ~$20.000-$100.000 hoy) con todo del mismo fabricante. El problema actual empieza cuando «se espera que el usuario final instale y mantenga todo».
- **El costo de la fragmentación**: encender un candado con Alexa puede implicar altavoz → Wi-Fi → nube de Amazon → skill de Aqara → nube de Aqara → hub → Zigbee → candado; cada salto es un punto de falla (el contador del autor nunca superó ~3 días sin fallos). Siri funciona mejor porque intenta primero Bluetooth local y solo recurre a la nube si no estás en casa.
- **Zoo de protocolos**: X10 (1975, datos sobre los cables eléctricos, ~60 bits/s, sin cifrado); Z-Wave (1999, inalámbrico, 800-900 MHz, largo alcance); Zigbee (2,4 GHz, mesh); Thread y Matter como capa de red + protocolo (Thread = red mesh con múltiples hubs «líderes»; Matter = el protocolo que corre sobre Thread; Zigbee era ambas cosas bajo un nombre). Todos conviven y se saturan mutuamente en 2,4 GHz.
- **Protocolo ≠ framework**: hablar el mismo «idioma» (Zigbee) no garantiza interoperabilidad — el hub de Lowe's no controlaba enchufes Zigbee de Staples; cada empresa exigía su app y su hub. Cuando Lowe's y Staples discontinuaron sus líneas, los dispositivos quedaron como «ladrillos caros».
- **El negocio es malo por diseño**: un teléfono se reemplaza cada 2 años; un enchufe inteligente dura 10. Sin recurrencia ni márgenes, las empresas sobrecargan precios (un enchufe de $5 vendido a $40), compiten con hardware chino barato, y algunos monetizan vendiendo tus datos o mostrando anuncios (la heladera con publicidad, grabaciones de Alexa filtradas). Bucle autodestructivo: usuarios cansados → menos compras → empresas mueren → más ladrillos.
- **La salida: Home Assistant** (open source, desde 2012, de Paulus Schoutsen; hoy 2ª comunidad open source más activa de GitHub, ~2M de hogares en 2025, fundación Open Home Foundation): corre en local (Raspberry Pi, VM, o su hardware Green ~$150), 3.400+ integraciones, un solo hub Zigbee/Thread para todo, sin nube obligatoria.
- **Demostraciones**: botones físicos (modo cena con playlist), atenuación nocturna automática, luces del balcón codificando el pronóstico del tiempo (amarillo = sol, blanco = nubes, azul = lluvia), NFC que activa «modo película» (luz mínima, sube al pausar). Experimento final: IA agéntica local (Open Claw) conectada por API al Home Assistant en la misma máquina vieja, controlando luces por lenguaje natural sin que «Bezos espíe» — con la excepción deliberada del candado, aún no conectado.

## Relacionado

- Tesis de cierre: Hollywood predijo la casa inteligente pero no la versión real — «empresas inventando cosas inteligentes para cosechar tus datos» es el futuro más oscuro que nadie imaginó. La solución propuesta es local + open source + hardware enfocado en innovar, no en apps propietarias.
- Cruza con [[resumen-FAV-413-sillytavern-frontend-llm]]-style de ia-local/self-hosting de la wiki: misma filosofía de control local frente al cloud. Nota: el relato cita el «cartel Phoebus» (bombillas limitadas de 2.500 h a 1.000 h en los años 20-30) como precedente histórico de negocios no recurrentes.
