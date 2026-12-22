# WL-1068 — ¿3 Circuitos en un Caño? ¿Mezclar Luces con Tomas? (CapacitaPro)
![Thumbnail](https://i.ytimg.com/vi/p1i8EeWZUqk/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-29-3-circuitos-en-un-cano-mezclar-luces-con-tomas-rompemos-la-norma.md (YouTube p1i8EeWZUqk, canal CapacitaPro, 2026-08-29, ES con subs automáticos, 23:18).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto electronica-y-energia/** — instalaciones eléctricas según familia de normas IEC 60364 (región IEC/AEA: Argentina, Uruguay, Paraguay, Ecuador, Perú).

## Qué es

Clase técnica sobre las **excepciones legales** al agrupamiento de circuitos en una misma cañería y a la regla «un cable por borne», partiendo del marco IEC 60364. La premisa del canal: las normas nacen de abusos reales (p. ej. 5–7 cables por borne en una termomagnética), y sus «ventanitas» de excepción tienen condiciones estrictas que deben cumplirse todas.

## Conceptos clave

- **Excepción 1 — tomas derivadas de un circuito de iluminación**: permitido en viviendas pequeñas (dormitorio, living, pasillo; nunca baño ni cocina). El circuito deja de tratarse como iluminación y adopta la peor condición: mínimo **2200 VA** como circuito de tomas de uso general, límite combinado de **15 bocas** (cada foco y cada toma es una boca), diferencial de **30 mA** obligatorio, termomagnética de 10 A con cable 1.5 mm² o 16 A con 2.5 mm². Prohibido enchufar hornos, microondas, secadores o estufas.
- **Excepción 2 — hasta 3 circuitos en una misma cañería** (tomas, iluminación o mezclados), con condiciones: mismo tablero y misma fase; la suma de las termomagnéticas no puede superar **36 A** (combinaciones tipo 3×10 A, 2×10+16 A); **15 bocas en total** sumando los tres circuitos; tierra compartida permitida si el cable de tierra es igual o mayor que el conductor más grueso (ej. dos circuitos de 1.5 y uno de 2.5 → tierra de 2.5); llenado del caño máximo **40%**.
- **Cálculo de llenado, paso a paso**: superficie del cable con vaina (1.5 mm² ≈ diámetro 2.9 mm → 6.6 mm²; 2.5 mm² ≈ 3.4 mm → 9.1 mm²) y superficie útil interna del caño (1/2" → 16.6 mm interior → 216 mm²; 3/4" → 366 mm²). Ejemplo: 3 circuitos de 2.5 mm² = 6 cables fase+neutro + 1 tierra = 7 cables × 9.1 mm² = 63.7 mm², contra el límite de 40% de 366 = **146.4 mm²** → verifica con holgura.
- **Excepción 3 — dos cables por borne solo con terminal tubular doble (twin)**: el problema físico es que al apretar el borne los filamentos se desparraman, algunos quedan sin contacto y la corriente se concentra en los demás → calentamiento localizado y desastres. Exigencias: crimpadora de 4 o 6 muelas obligatoria (no pinza, no pelacables, no el tornillo de la propia bornera), cuerpo sólido e inamovible, collarín aislante. Prohibidos explícitamente: cables enroscados a mano y trenzados, y el estañado de las puntas (los ácidos del flux seguían atacando el cobre con el tiempo y los cables se cortaban).

## Relacionado

- Par con las fuentes de electricidad práctica de la wiki (cableado oculto, protección de circuitos); el criterio de norma-viene-del-abuso conecta con la crítica a «por qué son las normas» en construcción.
- Transversal con electronica-practica: el mismo tema físico de la resistencia de contacto y el calor concentrado.
