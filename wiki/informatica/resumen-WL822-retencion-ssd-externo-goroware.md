# WL-822 — Ni se te ocurra guardar datos en un SSD externo antes de ver este vídeo. ¿se pierden los datos?
![Thumbnail](https://i.ytimg.com/vi/ohEI-cyFRSs/hqdefault.jpg)

- **Fuente original (raw)**: `raw/informatica/2026-02-06-ni-se-te-ocurra-guardar-datos-en-un-ssd-externo-antes-de-ver-este-video-se-pierd.md`
- **Video**: https://www.youtube.com/watch?v=ohEI-cyFRSs
- **Canal**: GOROWARE (1.ª fuente del canal)
- **Publicado**: 2026-02-06 · **Duración**: 09:43 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: informatica/ (hardware/almacenamiento)

## Qué trata

**Prueba empírica de retención**: un SSD externo Kioxia 1 TB (nuevo, 9 encendidos) guardado en un cajón durante ~1 año y medio, con el calor y humedad del verano de Málaga — ¿sobreviven los datos?

## Contenido

- **La teoría del desgaste (marco)**: los SSD refrescan la energía de sus celdas mientras se usan, pero **desconectados no hay pila que refresque** — «los datos de un SSD tienen fecha de caducidad si no se usan». Factores: tipo de celda (SLC con 1 bit dura más; QLC con 4 es lo peor), degradación acumulada por escritura, y temperatura — los fabricantes advierten que >40 °C puede significar pérdida de datos «en cuestión de semanas».
- **El experimento**: el Kioxia (ex-división de Toshiba) se guardó en un sobre con agujeros de ventilación en el cajón de cacharros; verano malagueño con semanas sin bajar de 30 °C a la sombra (>40 °C puntual) y humedad — «lo peor que le podía pasar». Condiciones al guardarlo: 9 encendidos, SSD nuevo; al rescatarlo: 10 encendidos.
- **El resultado**: la prueba consistía en descomprimir un archivo comprimido con miles de fotos — **sin errores: los datos sobrevivieron**. El autor confiesa que no las tenía todas consigo pensando en el calor de Málaga. Atribuye la resistencia a la calidad del producto (Kioxia) y al sobre protector. Lo re-formatea para seguir usándolo.
- **Continuidad del experimento**: agrega dos SSD más al cajón con archivos de 100 GB para re-verificar en 1-2 años — un **Samsung SATA MZ-7LN (870?)** y un **SK Hynix M.2 NVMe** (24.347 horas de uso; métrica clave: **terabytes escritos**, no horas — «lo demás es secundario para medir el estado de un SSD», junto a los encendidos). Uso de CrystalDiskInfo para el estado.
- **El bonus de las pruebas de resistencia**: sus dos bucles de estrés — un Samsung QVO y un EVO SATA 870 con **~1.300.000 GB escritos**: Crystal reporta «el QVO medio muerto y el EVO con buena salud todavía» (resultado completo para otro video).

## Notas críticas

- Metodología empírica simple pero verificable (checksum por descompresión); título inflado estilo «antes de ver este vídeo» pero contenido honesto y con matiz de factores. **Promo de canal de Telegram de chollos con enlaces de afiliados EXCLUIDA** de la síntesis (declarada por el propio autor). Garbiñeos: «Kyosia»=Kioxia, «SC/SS»=SSD, «SK Inx»=SK Hynix, «Crystal Info»=CrystalDiskInfo, «QVO/EVO»= Samsung 870 QVO/EVO.

## Cruces

- **Hilo almacenamiento ×3** (WL-777 HDD, WL-821 SSD teoría, WL-822 SSD experimento — umbral superado con redundancia de métodos: teoría + experimento); página nueva [[almacenamiento]] creada en la consolidación T50 relevo 2 con las tres fuentes como núcleo; cruza [[self-hosting]] (estrategia 3-2-1 de WL-734) y WL-779 (PST/conservación de datos).
