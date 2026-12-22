# Criptografía post-cuántica y el rumor «la IA rompió RSA»

- **Tipo**: página de concepto (transversal: frontera-industria-ia).
- **Creada**: 2026-12-19 (consolidación tramo 114).

## La idea

El susto criptográfico de nov-dic 2026 (rumores de RSA 2048 roto por IA) recorrió tres dominios de la wiki con conclusiones convergentes: nada roto todavía, la migración post-cuántica sí urgente.

- El desmontaje técnico del rumor: Anthropic/OpenAI publicaron pruebas VP vs VNP que van al revés (demuestran ausencia de atajo); Aaronson: «avance teórico sin peligro inminente»; récord público real 896 bits; lo verificable es Claude hallando una debilidad en un candado nuevo tras ~60 h y 2 años de revisión humana ([[resumen-WL-1156-ia-rsa-criptografia]]).
- La lectura de frontera: paper «galáctico» de Anthropic sobre retículos, comunicado NSA de migración inmediata, lectura de Valsorda (curvas de 256 bits probablemente tocadas, RSA y P-384 bien por ahora) y la acción práctica: claves híbridas, rotar SSH, inventario ([[resumen-WL-1166-crackeo-rsa-pelado-nerd]]).
- El marco cuántico: Shor en la curva SECP256K1 necesita ~9 min/clave con <500k cúbits (vs Willow de 105); «harvest now, decrypt later»; ~70% del tráfico de Cloudflare ya con candado doble post-cuántico ([[resumen-WL-1273-ia-criptografia-bitcoin-cuantico]], [[resumen-WL-1219-ia-criptografia-rsa]] con los 5 apuestas fechadas y los retos como «canarios de la mina»).
- Fondo agéntico: el rumor circuló la misma semana que REA y los primeros incidentes de agentes ([[resumen-WL-1105-decompilar-apps-rea-agentes]]) — la idea de laboratorios guardando resultados sin publicar ([[resumen-WL-1219-ia-criptografia-rsa]]) mezcla capacidad de IA con opacidad de la industria.

## Cruces

- La matemática con IA como motor del susto: [[ia-matematica-hitos]] (Riemann/Navier-Stokes la misma semana).
- Agilidad criptográfica e inventario como tarea de ingeniería: puente con [[historia-de-la-tecnologia]] (Y2K como precedente de remediación masiva).
- Contraste de fuentes: dos crónicas del mismo episodio desde dominios distintos ([[resumen-WL-1156-ia-rsa-criptografia]] escéptica, [[resumen-WL-1166-crackeo-rsa-pelado-nerd]] operativa) sin contradicción dura.
