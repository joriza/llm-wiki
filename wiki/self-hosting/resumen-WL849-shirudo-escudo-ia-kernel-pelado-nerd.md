# WL-849 — SHIRUDO: el nuevo escudo IA para el kernel de Linux
![Thumbnail](https://i.ytimg.com/vi/NLXZ3VEN4F0/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2026-12-01-shirudo-el-nuevo-escudo-ia-para-el-kernel-de-linux.md`
- **Video**: https://www.youtube.com/watch?v=NLXZ3VEN4F0
- **Canal**: Pelado Nerd (7.ª fuente — censo lo tenía a 6 tras WL-750/751)
- **Publicado**: 2026-12-01 · **Duración**: 12:54 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio**: `self-hosting/`

## Qué trata

Demo técnica de Shirudo (OpenAI + Cisco, dic 2026, open source, beta): mitigación temporaria de CVEs del kernel Linux vía agentes de IA y parches eBPF **aplicados en caliente, sin reiniciar** el servidor — la ventana entre la publicación de la vulnerabilidad y la llegada del parche.

## Contenido

- **La base: eBPF** — genealogía correcta y pedagógica: BPF (Berkeley Packet Filter, networking) → eBPF (programas a nivel kernel que interceptan señales: binarios, procesos, memoria) → «segundo firewall interno» a nivel kernel, bajo el WAF y el firewall IP. Precedentes nombrados: **Cilium y Tetragon** — «Shirudo tiene sus raíces en Tetragon».
- **Arquitectura**: máquina operadora con la key de firma → parches (templates en C, p. ej. para CVE tipo «copy fail»: módulo del kernel que permitía escalar a root) → compilar + firmar → registro (público o privado) de paquetes firmados → CLI del servidor trae el paquete, verifica firma/certificado y lo carga en el kernel vivo. Certificados obligatorios: «estás cambiando el kernel de una máquina de producción — súper potente y riesgoso».
- **La demo**: dos VMs Linux (operadora + objetivo, con Lima en Mac), boot ID como prueba de no-reinicio: explota la vulnerabilidad → aplica el parche eBPF → re-exploita y falla, mismo boot ID. Flujo agéntico completo: el agente vigila mailing lists/repositorios, genera el parche, lo reproduce en un entorno de prueba, y solo si el test pasa lo aplica; directorios de reproducción/observabilidad/mitigación.
- **Modelo open source**: los agentes comerciales se niegan a ejecutar exploits de prueba (los interpretan como hacking) — tuvo que usar un modelo open source para la demo.
- **La tesis**: «no hay forma de seguir parcheando kernels a mano — salen vulnerabilidades todos los días; automatizarlo de forma agéntica es vital». Registro público de parches para no crearlos desde cero; parches propios posibles para CVEs privadas.
- **Advertencia de typosquatting**: buscar mal el nombre lleva a imposter («Shirodo») que reparte parches vulnerables — el buen humor del cierre es una lección de seguridad real.

## Notas críticas

- Explicación técnica sólida y honesta: marca la novedad real (la capa agéntica de generación/verificación/aplicación) frente a lo que ya existía (eBPF, Cilium/Tetragon), con demo completa y limitaciones reconocidas (beta, reglas críticas, riesgo). Datos del anuncio (OpenAI+Cisco) según el propio video — verificar fuentes primarias en consolidación. Nota de labor: el propio script de demo «tiene lenguaje muy de ChatGPT» — reconocido con transparencia. Sin patrocinios. Garbiñeos esperables («copy fail», «Shirodo/Shishido» vs Shirudo).

## Cruces

- **[[pelado-nerd]]** ×7 a actualizar — línea homelab/Linux consistente. **[[agentes-de-codigo]]** +WL-849: el caso de uso más serio hasta ahora del patrón agéntico en infraestructura (agente genera→reproduce→testea→aplica, con firma criptográfica — espejo del verificador de WL-846 y de la «teoría» de WL-710). Hilo **seguridad-ofensiva-defensiva-agéntica** ×2 con WL-846 («código-IA más inseguro»: mismo arma, doble filo — aquí el arma se volvió escudo). Cruza [[self-hosting]] (parque de servidores doméstico/empresarial). El typosquatting del cierre dialoga con [[la-etiqueta-miente]]/estafas. Previsto self-hosting/ o informatica/.

## Cableado

Incluido en [[ia-seguridad]] (×3 con WL-850/851) y [[soberania-computacional]]; [[pelado-nerd]] a 9 fuentes (contando WL-866/873 de los siguientes relevos).

## Cableado (relevo 3)

Incluido también en [[llm-wiki]] (el flujo genera→testea→aplica contra fuente de verdad) y en [[pelado-nerd]] a 9 fuentes.
