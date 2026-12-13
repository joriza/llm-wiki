# Almacenamiento: durabilidad y retención de datos

- **Tipo**: página de concepto (transversal; umbral ×3 — WL-777 heredada del tramo 109 + WL-821/822 del tramo 111, completado en el relevo 2).
- **Dominio sede**: `informatica/`.
- **Creada**: 2026-11-29 (consolidación T50 relevo 2, tramo 111 — candidata registrada en lectura-tramo111.md TOTALES).
- **Fuentes que la tratan**: [[resumen-WL777-hdd-vida-util-clic-de-la-muerte-byte-oculto]] (WL-777, Byte Oculto — el HDD mecánico: cabezal a 3-5 nm, clic de la muerte, curva de la bañera con datos Backblaze, 4 enemigos domésticos) · [[resumen-WL821-gran-problema-ssd-shux]] (WL-821, SHUX — el SSD: desgaste exponencial, retención en reposo 2→1 año, FTL/PLP, chip-off vs trasplantes) · [[resumen-WL822-retencion-ssd-externo-goroware]] (WL-822, GOROWARE — experimento real: Kioxia 1,5 años en cajón con calor → datos intactos).

## El concepto

**Ningún medio guarda solo: el almacenamiento tiene fecha de vencimiento y enemigos específicos** — y el discurso popular sobre cuándo se pierden los datos está lleno de folklore.

- **HDD** (WL-777): la mortalidad es mecánica y predecible (curva de la bañera, 3-5 años fiables); los síntomas previos existen y se leen (SMART/CrystalDiskInfo) — el clic de la muerte obliga a apagar de inmediato.
- **SSD** (WL-821): la teoría del riesgo en reposo — sin energía, la retención decae (2→1 año como orden de magnitud) y el FTL/PLP complica la recuperación forense (chip-off vs trasplantes); el «truco del idle» queda como folklore sin base.
- **Contraste empírico** (WL-822): el experimento de 1,5 años en cajón con datos intactos matiza la teoría — el riesgo real de retención en reposo es más lento de lo que el título-miedo sugiere, sin invalidar la regla operativa.
- **Ver también**: [[informatica]] (página-hub del dominio).

## Criterio compartido

Las tres fuentes convergen en la misma conclusión práctica: **la copia de seguridad, no el medio, es lo que salva los datos** (regla 3-2-1 del dominio [[self-hosting]]) — el «experimento» de WL-822 y las curvas de WL-777/821 miden el mismo límite desde lados opuestos (medio mecánico vs electrónico, teoría vs prueba).

**Ver también**: [[resumen-WL722-limite-fisico-almacenamiento-gilada]] (el límite físico global del almacenamiento — escala de industria, complementario a este hilo de durabilidad doméstica).
