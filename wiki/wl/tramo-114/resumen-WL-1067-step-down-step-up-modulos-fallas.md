# WL-1067 — Por qué dejamos las STEP DOWN y STEP UP (TR3BOL ARGENTINA)
![Thumbnail](https://i.ytimg.com/vi/7A3c34Nn_Ic/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-08-28-por-que-dejamos-las-step-down-y-step-up.md (YouTube 7A3c34Nn_Ic, canal TR3BOL ARGENTINA, 2026-08-27, ES con subs automáticos, 15:17).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto electronica-practica/** — diseño de etapas de alimentación conmutadas (buck/boost), defectos de módulos comerciales vs diseño PCB a medida.

## Qué es

Explicación de por qué los módulos comerciales step down (buck) y step up (boost) fracasan en proyectos reales, desde la experiencia industrial de la fundadora de Trébol Argentina (+700 desarrollos, normas IPC/CID). Tesis central: **eficiencia no es robustez** — un módulo puede convertir al 90% y a la vez entregar una salida sucia que contamina microcontroladores aguas abajo.

## Conceptos clave

- **Chips típicos**: LM2596 (clásico buck de 3 A), XL4015 (buck de 5 A), MT3608 (boost de 1.2 MHz, que recomiendan evitar o analizar con cuidado por sus particularidades de diseño).
- **El problema del ripple**: medición con osciloscopio en la salida de un módulo comercial bajo carga muestra rizado de mediana frecuencia con ruido de alta frecuencia montado. Un ADC con esa alimentación da mediciones erráticas; una referencia contaminada resetea el micro. Las fallas son intermitentes — el caso clásico es el micro que falla justo al activar el Wi-Fi (pico de consumo) y se busca el problema "durante días en el software" cuando viene de la alimentación.
- **Cinco defectos típicos de los módulos comerciales**: (1) mal ruteo de pistas de potencia sin criterio de retorno de corriente (lazos que radian EMI), (2) márgenes insuficientes respecto a la norma IPC, (3) pistas mal dimensionadas para la corriente real, (4) chips clonados con protecciones que no coinciden con el datasheet, y (5) —el más importante— **disipación insuficiente**.
- **Experimento comparativo**: cortocircuito forzado — el módulo comercial tiene protección térmica cíclica (frena/reintenta) pero acaba quemándose si el layout no disipa; su diseño propio con el mismo chip, pads térmicos, planos de GND y vías térmicas recupera siempre y reduce el ripple de **140 mV → 60 mV** en igualdad de condiciones.
- **Referencias inestables**: el potenciómetro multivuelta del módulo ajustable es un componente mecánico expuesto a vibración, humedad y temperatura; en un equipo instalado en planta la solución es fijar la salida por diseño con resistencias de precisión, sin potenciómetro.
- **Aplicaciones industriales**: boost de batería de litio 3.7 V → 5 V → 3.3 V limpios para el micro (con selector MOSFET batería/USB y gestión de carga); buck desde 24 V CC industriales (sensores 4–20 mA) hacia 3.3/5 V con protección contra polaridad invertida.

## Relacionado

- Complementa el enfoque de electronica-practica sobre fuentes conmutadas y layout de potencia; el eje «módulo chino vs diseño a medida» es par con las críticas a herramientas baratas (Truper/Total).
- Concepto transversal: «eficiencia ≠ robustez» conecta con la práctica de medir antes de culpar al software (debug embebido).
