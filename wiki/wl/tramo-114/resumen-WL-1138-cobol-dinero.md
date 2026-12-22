# WL-1138 — Qué hace un lenguaje de 1959 manejando nuestro dinero (Gilada)
![Thumbnail](https://i.ytimg.com/vi/RsQv7VecLoI/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-11-14-que-hace-un-lenguaje-de-1959-manejando-nuestro-dinero.md (YouTube RsQv7VecLoI, canal Gilada, 2026-11-14, ES-419 con subs manuales, 16:38).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto historia-informatica/** — historia de COBOL (1959–hoy), su origen, el Y2K y la modernización pendiente son historia de la informática pura.

## Qué es

Recorrido por la historia y la vigencia de **COBOL** (COmmon Business-Oriented Language, diseñado desde 1959): por qué nació, cómo funciona, y por qué liquidaciones de sueldos, bancos y sistemas federales de EE. UU. siguen ejecutándolo sesenta años después.

## Conceptos clave

- **Origen**: hacia 1959 fabricantes, usuarios y agencias gubernamentales de EE. UU. (con el Departamento de Defensa impulsando) se reunieron para crear un lenguaje común de trabajo comercial, para no rehacer el software en cada cambio de fabricante (el software estaba atado a la máquina). Antecesor directo: FLOW-MATIC de Grace Hopper, con instrucciones en palabras inglesas. Primera especificación en 1960; ese mismo año un mismo programa corrió en máquinas de dos fabricantes distintos.
- **Diseño legible y explícito**: sintaxis casi en inglés (`ADD BONIFICACION TO SUELDO`) y divisiones estructuradas (identificación, entorno, datos, procedimientos). La legibilidad no es comprensión: reconocer palabras no significa entender el contrato. Describir los datos (tipos, dígitos) es tan importante como las cuentas — un código de empleado que empieza con ceros pierde los ceros si se convierte en número.
- **Decimales exactos**: COBOL permite fijar posiciones y lugar del punto decimal de un importe, representando cantidades exactas dentro de los límites elegidos — vital para dinero, porque algunas fracciones decimales son aproximaciones en formatos binarios. Aun así, el redondeo exige reglas explícitas: dividir entre tres personas obliga a decidir qué pasa con los centavos que sobran.
- **Batch y CICS**: el procesamiento por lotes (nócturno, programado, con dependencias entre archivos) es el hábitat natural de COBOL; también sirve peticiones en línea vía entornos como CICS de IBM. La interfaz bonita del celular habla con programas de décadas.
- **El verdadero costo de reemplazar**: no es la sintaxis, es el conocimiento del negocio embebido — convenios antiguos, excepciones de fechas (una comparación con 1987 puede fijar sueldos), fusiones de numeraciones de empleados, formatos de archivo que consumen otros sistemas. La documentación falta; el conocimiento se va con las personas. Y2K (años de 2 dígitos) mostró la escala del problema; un informe de 2025 de la GAO identificó 11 sistemas federales necesitados de modernización, con COBOL y assembly en la Tesorería y escasez de personal.
- **Herramientas y estrategia**: sigue habiendo compiladores modernos (GnuCOBOL, libre, en Linux/Windows/macOS). La migración se hace por partes: identificar componentes, probar con casos reales comparando la salida del programa viejo y el nuevo (incluidos casos borde como «justo el día del aniversario»), separando la comprobación del resultado de las operaciones que tocan el mundo real. La IA (IBM) ayuda a traducir y verificar equivalencia COBOL↔Java, pero las traducciones generadas no se dan por correctas sin verificación.
- **Anécdota**: en 1960 un miembro del comité llegó a encargar una lápida para COBOL por miedo a que no tuviera futuro.

## Relacionado

- Cruza con la línea de lenguajes y benchmarks de la wiki (informatica/, historia-informatica/): Lisp y C como otros supervivientes longevos.
- Tema transversal: deuda técnica y software legacy como decisiones humanas congeladas en código — «la tecnología que realmente sirve es invisible hasta que falla».
