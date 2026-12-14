# WL-843 — Acaban de Prohibir la IA Local en Tu Casa (Sin Que Te Des Cuenta)
![Thumbnail](https://i.ytimg.com/vi/bRJ93kpbgOA/hqdefault.jpg)

- **Fuente original (raw)**: `raw/self-hosting/2026-12-03-acaban-de-prohibir-la-ia-local-en-tu-casa-sin-que-te-des-cuenta.md`
- **Video**: https://www.youtube.com/watch?v=bRJ93kpbgOA
- **Canal**: Teo Tokens (1.ª fuente del canal; vigilancia semanal de «qué sigue siendo descargable»)
- **Publicado**: 2026-12-03 · **Duración**: 35:07 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio**: `self-hosting/`

## Qué trata

Tesis «se prohíbe sin prohibir»: nadie firmó un decreto contra tu ordenador — la IA local se cierra por decisión económica (memoria y GPU desviadas a centros de datos), modelos que dejan de ser abiertos, herramientas que se congelan y un relato de riesgo. Cinco «puertas» y un plan de tres pasos (guardar → montar → comprar).

## Contenido — las 5 puertas

- **Anclaje**: cierre de Crucial (Micron) aniv. 2026-12-03 — 29 años de marca de consumo cerrada para vender memoria a centros de datos IA; kit 32 GB DDR5: $82 → $310. Nueva fábrica = 3-4 años; fin de la escasez estimado 2027-2032.
- **Puerta 1 — la nube se queda lo mejor**: DeepSeek R1 (ene 2025, pesos MIT) como momento de fe — el R1 real son 671 B parámetros (versión comprimida 131 GB); lo que llegó a casas eran los destilados (32B ≈ 20 GB). El «regalo» fue una jugada: −600.000 M$ para Nvidia en un día; «un regalo se acaba cuando el que regala deja de querer».
- **Puerta 2 — abiertos que dejan de serlo**: GPT-OSS (ago 2025, Apache 2.0) dos días antes de GPT-5 — el abierto iguala a la generación anterior y el grande pide GPU de 80 GB (H100/Mi300X); Qwen3.5-Max abierto en agosto (letra pequeña: texto sin visión, licencia aparte >50 M$/año) → Qwen4-Max (nov 2026) **solo API, pesos no disponibles**; «3 meses entre abrir y cerrar».
- **Puerta 3 — herramientas libres que se apagan**: abliteration — repo de Philip Wietzen archivado el 28-nov con la issue #601 «adiós» (44k estrellas; ⅔ de los modelos sin censura de HF hechos con ella); un solo mantenedor = punto único de fallo. HF deshabilita repos abliterated (GLM, Kimi) sin cláusula citada. Hasta Ollama consulta su web al arrancar y cada hora (24×/día) — «lo local no está del todo en tu casa».
- **Puerta 4 — el relato «demasiado peligroso»**: No Adversarial AI Act (jun 2025, sin salir de comisión), vetos a DeepSeek/Qwen/Kimi para contratistas federales (NDAA 2027), Bill Gates al FT preguntando si se deben *permitir* pesos abiertos — contra la carta de Nvidia/Microsoft/Meta (>20 firmas) pidiendo no restringirlos. Efecto señal, no ley.
- **Puerta 5 (la que cierra la casa) — el hardware se va a los centros de datos**: RTX 5090 (32 GB) de 2.369 € → 7.821 € (hasta 17.000); sobreprecio ≈ >20 años de suscripción de chatbot ($20/mes); 5080 de 24 GB sin fecha (módulos 3GB ×3 de precio); demanda colectiva contra Samsung/SK Hynix/Micron (91 % de la memoria, +700 % en 18 meses) admitida; Nvidia avalando préstamos de 36.000 M$ para que nebulosas compren sus propios chips; 79 % de empresas con GPUs paradas ≥mitad del tiempo.
- **La brecha de calidad**: líder cerrado 65 vs mejor modelo de gráfica doméstica **11** (1/6); Qwen3-8B/Llama-3.1-8B marcados obsoletos por el benchmark; hueco abierto-cerrado de 3 → 12 puntos en semanas; el examen premia código y razonamiento largo — justo lo que se alquila.
- **«Alguien lo resubirá» desmontado**: la resurrección del GLM abliterated tras registro/portero no es sistema, es suerte; torrents de modelos al 90 % para siempre; riesgo de repos envenenados (HF retiró 5) con huella comprometida; Apache 2.0 te protege del autor, no de la plataforma — «la copia que vale es la tuya».

## El plan de 3 pasos (gratis → caro)

1. **Guardar hoy**: Qwen3-30B-A3B (MoE: 30B plantilla, 3B activos) en 4 bits ≈ **19 GB** en un pendrive, con licencia y ficha al lado; los enormes (>100 GB) si sobra disco.
2. **Montar sin conexión (0 €)**: Ollama (recomienda 8 GB VRAM) o llama.cpp (CUDA/Metal/Vulkan) + **Kiwix** con la Wikipedia completa en español (34 GB con imágenes; 12 GB sin; <4 GB mínima) como verificador offline.
3. **Comprar mientras se pueda**: con 8 GB no compres nada; para subir a 24 GB la **3090 usada** (1.000-1.150 €, ≈4 años de suscripción; probarla en mano — Wallapop sin protección en entrega en mano), no la 5090 ni la 3090 nueva (~2.800 €).
- **Lectura práctica previa**: `nvidia-smi` mirando **free** (no el total; el driver reserva; contexto: 32k palabras ≈ +4 GB en un 8B); Mac: memoria compartida ≈ ¾ (64 GB → ~48 GB), vigilar presión/swap.

## Notas críticas

- La mejor fuente técnica-soberanista del tramo hasta ahora: cadena de hechos fechados y verificables (precios, fechas de release, issues, demandas) con vara de medir constante (años-de-suscripción). Marco ligeramente apocalíptico en títulos/retórica («bolsas de carne» de Grok citada de segundo mano), pero el cuerpo es sobrio y honesto sobre rumores («nadie lo ha confirmado»). Garbiñeos del ASR sistemáticos (Deepsek/Deeps, Hang=Hugging, Alibabá, Envidia=Nvidia, Tipek, Kimica=Kimi, Quen=Qwen, Oyama/Yama=Ollama/llama, Walapop) normalizados aquí. Sin patrocinios detectados; solo CTA de suscripción.

## Cruces

- **Núcleo [[self-hosting]]** previsto: la cara «IA» del hilo soberanía-hogar (WL-743/734 NAS, WL-769/780 correo propio, WL-814 túneles). Par temático con [[paradoja-jevons-software]] (la memoria/GPU se va donde el dinero: espejo del almacenamiento WL-722 y data centers 415→945 TWh) y con [[gobernanza-ia]] (puerta 4). El eje «todo lo bueno se alquila» dialoga con WL-732 («IA = Excel de los noventas», Platzi). Consolidación aplazada: hilos «IA local/soberanía computacional» y «escasez de memoria/artificial» ×1 cada uno por ahora.

## Cableado

Incluido en [[soberania-computacional]] (×3 con WL-847/851) y [[ia-seguridad]] (procedencia de código, abliteration).
