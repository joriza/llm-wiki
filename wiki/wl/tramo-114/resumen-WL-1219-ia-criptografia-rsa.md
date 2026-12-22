# WL-1219 — Si la IA descifra ESTO, se cae tu banco, tu WhatsApp y tu Bitcoin (Charlie Sebastián)
![Thumbnail](https://i.ytimg.com/vi/jEk9ULhFEOs/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-30-si-la-ia-descifra-esto-se-cae-tu-banco-tu-whatsapp-y-tu-bitcoin.md (YouTube jEk9ULhFEOs, canal Charlie Sebastián, 2026-11-29, ES con subs automáticos, 25:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — criptografía (RSA, curvas elípticas), computación cuántica e IA aplicada a las matemáticas.

## Qué es

Explicación desde cero del post del 25-11-2026 de **Scott Aaronson** (profesor de UT Austin, ex-OpenAI, conocido por bajarle el humo a los anuncios exagerados): "prácticamente seguro de que los laboratorios de IA tienen guardados uno o más resultados grandes sobre criptografía que no publican". El video desmonta qué es cierto, qué es rumor, y qué significa para tu dinero, con su ya habitual "marcador" (roto / debilitado / ya cambió / atrasado) y cinco apuestas fechadas.

## Conceptos clave

- **Los dos candados del mundo**: RSA (1977) — multiplicar dos primos es fácil, deshacer la multiplicación no; tu banco usa un semiprimo de **617 cifras**. Curvas elípticas — dar saltos en la curva es fácil, contar cuántos diste no; la usan mensajería (acuerdo de claves) y **Bitcoin**. Nadie ha demostrado que estos acertijos sean imposibles: 50 años de apuesta empírica.
- **Lo que Aaronson realmente dijo**: 1) cree que hay resultados grandes guardados; 2) no sabe cuáles ni su naturaleza (no quiere regar rumores); 3) vienen algoritmos nuevos y "algunos van a romper sistemas que hoy funcionan". Nadie ha mostrado nada roto aún.
- **Contexto 2025–2026: las matemáticas con IA**: de 119 problemas abiertos resueltos en 145 años (1895–2025) se pasó a 300+ en un año. Hitos: oro IMO a dos sistemas (julio 2025); conjeturas de Erdős tachadas; el caso Lehman (11 años de doctorado) resuelto en **80 minutos** por ChatGPT con un chico de 23 años; 10.000 agentes durante 88 h (~22 M$ de cómputo) contra ecuaciones de fluidos; hipótesis de Riemann con demostración certificada por máquina en revisión. Matices honestos del propio conteo: cambió de regla al sumar la lista de Erdős, muchos problemas la IA los *encontró* (ya resueltos en artículos olvidados), y con presupuestos limitados resuelven 0 de 30 conjeturas reales.
- **La curva de costes**: el precio del mismo nivel de inteligencia cae ~13× por año; lo que hoy cuesta 10 M$ sería ~60.000$ en 2 años. Google ya usa IA para diseñar los chips de sus IAs: la máquina abarata a la máquina siguiente.
- **Cuántica (la amenaza que sí tiene números)**: no "prueba todas las respuestas a la vez", sino interferencia — el algoritmo de Shor (1994) cancela las respuestas malas como los auriculares con cancelación de ruido y encuentra el **período** del que salen los primos. Estimación de cúbits necesarios para RSA: 20 M (2019) → <1 M (2025) → **22.593** (Alice & Bob, oct-2026; su chip real tiene 12). Dirección de viaje: ×1000 en 7 años. Y la amenaza que no espera máquina: *harvest now, decrypt later*.
- **Marcador**: roto — nada público. Debilitado — IA factorizó 862 bits (récord con el método clásico), Anthropic encontró un ataque que degradó 2× un candado nuevo en evaluación. **Ya cambió** — estándares post-cuánticos desde 2024; Signal/iMessage los usan; ~70% del tráfico navegador→Cloudflare ya protegido. Atrasado — solo 15% hacia servidores, firmas empezando, Bitcoin sin adoptar propuesta, bancos/gobiernos con fecha 2029+.
- **Por qué se esconden** (sin conspiración): publicar una llave universal de golpe es darla a todos; ya se quemaron con la pelea de crédito de septiembre; y verificar demostraciones de millones de líneas toma tiempo.
- **Apuestas fechadas**: ataque IA a candado real antes de mar-2027; otro problema del milenio resuelto a mediados de 2027; algún actor grande adelanta su migración citando la IA en 2027; P≠NP demostrado y certificado a mediados de 2027 (sería *buena* noticia: sostiene los candados nuevos); RSA de 617 cifras roto antes de 2030.
- **Nota LatAm**: todas las IA de la historia salen de 3 empresas, ninguna en la región; índice 2026: Chile 71,4, Colombia 56,8, Perú 52,7; solo 6,8% de las pymes usa IA (vs 24% en los países de referencia); 26–38% de empleos expuestos según OIT; solo Brasil y Colombia presupuestaron su estrategia. Oportunidad: migrar candados será trabajo bien pagado que casi nadie está preparando.

## Relacionado

- Cruza con informatica-teoria (complejidad, P vs NP) y frontera-industria-ia (agentes matemáticos, curva de costes de inferencia).
- Par con fuentes sobre post-cuántico y seguridad; conecta con la línea estafas-y-consumidor por el consejo práctico final (actualizar dispositivos, preguntar el plan de migración de candados).
