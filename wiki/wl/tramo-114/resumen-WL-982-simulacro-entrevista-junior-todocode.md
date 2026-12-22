# WL-982 — Simulacro de entrevista técnica para desarrollador junior #5 (TodoCode)

![Thumbnail](https://i.ytimg.com/vi/mSApoq5Htxo/hqdefault.jpg)

- **Fuente original**: raw/wl/tramo-114/2026-09-16-simulacro-de-entrevista-tecnica-para-desarrollador-junior-5.md (YouTube mSApoq5Htxo, canal TodoCode, 2026-09-16, es con subs automáticos, 37:54).
- **Dominio**: estación de triage `wl/tramo-114/`. **Previsto informatica/** — entrevista técnica Java junior con bloque final sobre IA en el día a día del desarrollador.

## Qué es

Episodio #5 de la serie de simulacros de entrevistas técnicas del canal TodoCode: una entrevistadora de «TodoCode Enterprises» entrevista a Camila Villalba, candidata al puesto de **desarrolladora Java junior** (Spring Boot, Spring Cloud obligatorios, Spring Security y testing como deseables). Camila es **ingeniera química y especialista nuclear** (2,5 años trabajando en un reactor nuclear, liderando equipos interdisciplinarios) que hizo la transición al software hace ~1 año de forma autodidacta, y ya trabajó en una fintech procesando transferencias e integraciones bancarias. El formato es doble: la entrevista en sí y la devolución posterior (saliendo del personaje) para el público del stream.

## Conceptos clave

- **Entrevista técnica ≠ prueba técnica**: la prueba es un desafío de código; la entrevista evalúa saber explicar con palabras propias el background y responder preguntas técnicas, con o sin código. Lección de formato: respuestas cortas y concisas; la entrevistadora corta deliberadamente el relato largo de la candidata para probar su reacción bajo presión.
- **Pilares de POO**: abstracción, encapsulamiento, herencia y polimorfismo (ejemplo del polimorfismo: interfaz `cantar` implementada por clases sin relación entre sí).
- **Clase abstracta vs interfaz**: atributos y comportamiento compartido entre clases emparentadas → clase abstracta (tipos de empleados con `calcularSueldo`); capacidad transversal en clases sin relación → interfaz (`exportable` a JSON para Usuario/Producto/Pedido).
- **Colecciones**: List (secuencia ordenada, acceso por índice — matiz del entrevistador: eso vale para ArrayList, no para listas enlazadas), Set (sin duplicados), Map (clave-valor, p. ej. ID→usuario).
- **Streams (Java 8+)**: filtrar una lista grande (precio > 10.000) con `stream().filter().toList()` en lugar de un for-each manual — la entrevistadora señala que la respuesta denota experiencia.
- **Spring Security**: autenticación («¿quién sos?») vs autorización («¿qué podés hacer?»); implementación típica con JWT firmado — un token sin firma puede estar alterado.
- **Testing**: unitarios con JUnit + Mockito (el mock es un «objeto de mentira» que simula dependencias como el repositorio); de integración con MockMvc / Spring Boot Test levantando el contexto completo; en carpeta `test/` aparte, respetando la estructura.
- **Arquitectura en capas**: controller → service → repository; inversión de control e inyección de dependencias gestionadas por Spring (patrón singleton implícito en los beans).
- **SOLID**: responsabilidad única, abierto/cerrado (evitar else-if de descuentos, extender por composición), sustitución de Liskov (el clásico Ave/Pingüino con `volar()` que lanza excepción), segregación de interfaces (muchas interfaces específicas antes que una gigante) y dependencia de abstracciones.
- **IA en el día a día del dev**: la candidata usa GitHub Copilot; principio: mirar el código generado antes de aceptarlo (legibilidad, modularidad) y nunca copiar/pegar a ciegas. Caso de riesgo concreto: un `application.properties` generado por IA con placeholders no reemplazados por variables de entorno — en producción filtra credenciales o hace que la app ni arranque. En la empresa se evalúa a los devs por cómo integran IA para agilizar tareas.

## Relacionado

- La devolución final recalca un consejo de carrera: en el background, resumir la historia previa (¡es un activo, fue líder!) y recortar los detalles; la experiencia previa suma aunque el puesto sea junior.
- **Par con el bloque junior/IA de WL-985** (Cwaik: «los empleos junior son los primeros en extinction») — aquí se ve el lado del candidato que entra al mercado.
- Serie de simulacros del canal: material de referencia para preparar entrevistas reales (formato, ritmo, qué se pregunta a un junior Java en 2026).
