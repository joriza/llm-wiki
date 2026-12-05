# Soberanía computacional: quién controla tu máquina

- **Tipo**: página de concepto.
- **Dominio**: `self-hosting/`.
- **Creada**: 2026-12-05 (consolidación T63 relevo 1, tramo 112 — umbral cumplido: 3 fuentes del mismo relevo; hilo detectado en la lectura del tramo).

## El patrón

El control de la computación personal se cierra sin leyes — por economía, plataforma o matemáticas — y la respuesta del corpus es siempre la misma: **poseer la copia mientras se pueda**.

- **La IA local** (WL-843, Teo Tokens): «se prohíbe sin prohibir» — memoria ×3-4 (Crucial cerrada para alimentar centros de datos), GPU de lujo (5090 a 7.821 €), modelos «abiertos» que se re-encierran (GPT-OSS genera atrás, Qwen-Max solo API), abliteration archivada, relato regulatorio. La defensa: guardar pesos con licencia (Qwen3-30B-A3B, 19 GB) **antes** de que la puerta cierre; «la copia que vale es la tuya» — Apache 2.0 protege del autor, no de la plataforma.
- **El SO como herramienta** (WL-847, El Bit Informado): Haiku OS, 25 años de reconstrucción voluntaria de BeOS — «todos los demás sistemas operativos se han convertido en servicios con registros obligatorios y telemetría, mientras Haiku sigue siendo una herramienta en el sentido de antes»; paquetes que se montan sin desparramar archivos y rollback de estados como idea que «Linux moderno explora ahora». Su política anti-código-IA (procedencia legal) es el otro lado de la soberanía: controlar también qué entra en tu máquina.
- **La criptografía** (WL-851, Bitcoin con Jaime): ⅓ de los BTC expuestos a Shor por reutilización de direcciones/Taproot/Satoshi; el escudo (firmas hash, Blockstream en Liquid) y el dilema de congelar lo inmigrable (BIP 361 vs Hourglass). La fecha límite ya pasó para los secretos largos (cosechar-ahora-descifrar-después).

## La conexión con el dominio

El self-hosting (NAS WL-734/743, correo propio WL-769/780, router propio WL-817/825/826, túneles WL-814) es la infraestructura de esta idea; la IA local y la criptografía postcuántica son su capa de inteligencia y de confidencialidad. El enemigo común no es un atacante: es el modelo «todo se alquila» — el dato, el modelo y el cómputo alquilados son el dato, el modelo y el cómputo condicionados.

## Riesgos declarados

Los tres sources coinciden en el mecanismo (sin conspiración): memoria/GPU que se va donde el dinero ([[paradoja-jevons-software]]), plataformas que revocan el acceso (HF, [[ia-seguridad]]), matemáticas que pueden caer (Shor/IA-criptoanálisis). La respuesta compartida: copias locales + formatos abiertos + licencias guardadas + poder de cómputo propio.

## Ver también

[[self-hosting]] · [[ia-seguridad]] · [[decision-home-server]] · [[la-etiqueta-miente]] (el «gratis/abierto» como etiqueta).
