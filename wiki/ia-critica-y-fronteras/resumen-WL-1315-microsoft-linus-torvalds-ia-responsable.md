# WL-1315 — Microsoft acaba de hacer exactamente lo que Linus Torvalds advirtió! (El Bit Informado)
![Thumbnail](https://i.ytimg.com/vi/mbCgproHApc/hqdefault.jpg)

- **Fuente original**: raw/ia-critica-y-fronteras/2026-12-10-microsoft-acaba-de-hacer-exactamente-lo-que-linus-torvalds-advirtio.md (YouTube mbCgproHApc, canal El Bit Informado, 2026-12-10, es con subtítulos automáticos, 25:12).
- **Dominio**: `ia-critica-y-fronteras/` — crítica y límites de los LLM, industria, fronteras de modelos.

## Qué es

Ensayo que cruza dos historias de 2026 sobre IA sin responsabilidad: la crisis de la lista de seguridad de Linux por la avalancha de informes generados con IA y la rebelión de usuarios contra Copilot en Windows 11 («Microslop»). Ambos casos convergen en una misma ley del software: cuando la IA se despliega más rápido que el consentimiento y los procesos de revisión, primero llega el exceso, luego la rebelión y al final la limpieza.

## Conceptos clave

- **Linus Torvalds y Linux**: en 1991 anuncia un kernel «solo como hobby»; hoy son más de 40 millones de líneas y miles de colaboradores bajo su última palabra. En 2024 decía que la IA era «90% marketing y 10% realidad», pero en 2026 frenó su proyecto ante la avalancha de parches e informes generados por máquinas.
- **La crisis de la lista de seguridad (mayo de 2026)**: en el anuncio de Linux 7.1-RC41 Torvalds avisa que los informes generados con IA volvieron «casi totalmente inmanejable» la lista privada de vulnerabilidades: duplicados masivos, controladores obsoletos, fallos ya corregidos y alucinaciones convincentes horas de revisión («trabajo de mentira»). Publica documentación con reglas: lo que encontró una máquina no es secreto, hay que leer, traer parche y un humano responsable detrás.
- **La otra cara: Copilot en Windows 11 (2024-2026)**: la estrategia de meter IA en todas partes —tecla Copilot que reemplaza a Control, Copilot en Notepad/Paint/Recortes/Fotos/menú contextual, arranque automático— sin consentimiento del usuario. Suma quejas por lentitud, anuncios y actualizaciones que rompen cosas; el blog de Nadella de fin de 2025 pidiendo «superar el debate eslop» desata el meme «Microslop».
- **Recall como caso límite**: en 2024 los Copilot Plus PC presentan Recall, capturas de pantalla constantes para una búsqueda con IA; los investigadores Kevin Beaumont y Alexander Hagenah muestran que la base de datos se guardaba sin cifrar y era extraíble en segundos (Total Recall), y estaba activada por defecto. Microsoft retraza, la vuelve opcional y cifrada; recién llega ampliamente en 2025.
- **Las tres condiciones de Torvalds**: hay un humano que entiende y responde; la herramienta sirve al desarrollador y no lo sustituye; todo pasa por la misma revisión pública que el trabajo humano. Microsoft invirtió las tres con Copilot: llegó antes del consentimiento, sirve a la estrategia comercial y la revisión (quejas de usuarios) llegó después del lanzamiento.
- **La avalancha también golpea a Microsoft**: Patch Tuesday de junio de 2026 con 206 vulnerabilidades récord y el 14 de julio con al menos 570 corregidas (59 críticas, 3 día cero); más de 1300 en los primeros siete meses de 2026. Dos lecturas: la IA encuentra fallos reales, pero también evidencia una deuda de seguridad gigantesca. A Microsoft le costó dinero; a Linux casi le cuesta el proyecto, porque sus mantenedores son voluntarios.
- **Windows K2 (2026)**: proyecto interno para apagar el incendio: menú inicio más liviano, vuelta de la barra de tareas movible, menos anuncios y menos Copilot; sale Copilot de Recortes y Notepad, se permite desinstalarlo en empresas y se retiran ocho acciones del menú contextual (muchos sospechan un cambio de etiqueta más que una retirada).
- **Los números de la adopción**: en enero de 2026 Microsoft revela 15 millones de licencias de pago de Microsoft 365 Copilot sobre ~450 millones de usuarios comerciales (3,3%): más de 96 de cada 100 no quisieron pagar por el producto, pese a gastar decenas de miles de millones por trimestre en infraestructura; meses después supera los 20 millones pero con uso semanal parcial. Distribución no es valor.
- **El final**: Linux 7.4 (primer RC el 1 de noviembre de 2026) recibe casi 20.000 contribuciones, la ventana más grande en 35 años, buena parte impulsada por IA, y Torvalds la considera sana porque llega en fase de desarrollo con revisión; en el segundo RC las correcciones ya van más rápido que los informes nuevos. Microsoft sigue en operación K2. La pregunta de cierre: la IA no es el problema, el problema es quién tiene el poder de decir «no».

## Relacionado

- Encaja en `ia-critica-y-fronteras/` (IA sin responsabilidad, industria y governance) y cruza con los dominios `frontera-industria-ia/` y `critica-tecnologica/`.
- Cruza con [[responsabilidad-ia]] (concepto consolidado del tramo 115).
- Ver también: [[el-bit-informado]].
