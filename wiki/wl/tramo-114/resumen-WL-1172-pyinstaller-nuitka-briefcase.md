# WL-1172 — PyInstaller, Nuitka y Briefcase: empaqueté la misma app tres veces y una tardó 40 minutos (Código Espinoza - Automatiza tu Vida)
![Thumbnail](https://i.ytimg.com/vi/jY6IS53ESP8/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-27-pyinstaller-nuitka-y-briefcase-empaquete-la-misma-app-tres-veces-y-una-tardo-40-.md (YouTube jY6IS53ESP8, canal Código Espinoza - Automatiza tu Vida, 2026-08-27, es con subs automáticos, 05:59).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto python-practico/** — comparativa práctica de herramientas de empaquetado de aplicaciones Python.

## Qué es

Benchmark honesto de las tres herramientas de empaquetado de apps de escritorio en Python — **PyInstaller**, **Nuitka** y **Briefcase** — contra la misma aplicación, con builds reales en pantalla. La conclusión central: «¿cuál es la mejor?» está mal planteada; las tres **hacen cosas distintas**, y la pregunta correcta es **quién paga el costo: tu máquina de build hoy o el usuario cada vez que abre la app**.

## Conceptos clave

- **Tres estrategias distintas**: PyInstaller *empaqueta* (intérprete + librerías + código en un paquete, no compila nada); Nuitka *compila* (traduce Python a C y compila a binario nativo con compilador real); Briefcase no compite en el procesado del código (puede usar PyInstaller por debajo) sino en el paso siguiente: la **distribución** (instaladores nativos: DMG en Mac, MSI en Windows, con icono y metadata que el SO espera antes de confiar).
- **Números medidos** (una corrida, misma máquina): PyInstaller 1 min 15 s de build → binario de **84 MB** para una app de <2 MB de código y arranque de **3,8 s** (en modo *one file* se descomprime a carpeta temporal en cada apertura); Nuitka **41 minutos** de build → **28 MB** y arranque de **0,4 s**; Briefcase 3 comandos, **8 min** → instalador de **45 MB**, apertura de **1,2 s** (punto medio porque resuelve otro problema).
- **El costo se traslada de lado**: el tiempo de build se paga una vez en la máquina del desarrollador; tamaño y arranque los paga el usuario en cada uso. Nuitka «no es el lento»: decidió que el compilador se quede con los 40 minutos para que el usuario no se los lleve.
- **Cuándo elegir cada una**: entrega rápida a un cliente pequeño → PyInstaller; distribución a miles de usuarios, hardware limitado o uso intensivo → Nuitka (el costo de build se amortiza); instalación «de verdad» con firma, icono y permisos → Briefcase.
- **Advertencia metodológica explícita del autor**: no es un estudio estadístico — una app, una máquina, una corrida; con librerías nativas u otro SO los números se mueven, pero **el patrón** se mantiene. Tropiezo documentado: el primer build de Nuitka falló por no declarar el plugin de la GUI (error específico, pero solo útil si sabes que existe ese flag).

## Relacionado

- Tema transversal: empaquetado y distribución de software (compilación AOT vs. bundles de intérprete) — conecta con las discusiones del tramo sobre binarios nativos y distribución de apps.
- Mismo patrón de decisión «quién paga el costo» aplicable a decisiones de arquitectura (build-time vs. run-time).
