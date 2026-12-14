# WL-813 — Aprende ANGULAR en 10 minutos — Tutorial desde Cero para Principiantes
![Thumbnail](https://i.ytimg.com/vi/KAilbRX96-E/hqdefault.jpg)

- **Fuente original (raw)**: `raw/futuro-programacion/2023-09-08-aprende-angular-en-10-minutos-tutorial-desde-cero-para-principiantes.md`
- **Video**: https://www.youtube.com/watch?v=KAilbRX96-E
- **Canal**: The Coder Cave | Programación y Tecnología (1.ª fuente del canal)
- **Publicado**: 2023-09-08 · **Duración**: 18:43 · **Idioma**: es (subtítulos automáticos; garbiñeos del ASR normalizados solo aquí)
- **Dominio destino previsto**: futuro-programacion/ (desarrollo web) o informatica/ — decisorio en consolidación

## Qué trata

Crash-course de Angular demostrado en vivo (título «10 minutos», video real 18:43): componentes, routing, directivas, binding bidireccional, servicios y una directiva personalizada.

## Contenido

- **Proyecto**: `npm install @angular/cli` → `ng new` con routing y elección de estilos; estructura de `src/app` (componentes, index.html); cada componente = clase TypeScript + plantilla HTML + su propio test.
- **Componentes**: reutilizables, organización modular, y lo más importante — **encapsulan su propia lógica de negocio y vista**. Generación con `ng generate component greeting` (carpeta con ts/html/css/spec).
- **Routing**: `app-routing.module` define pares URL→componente («si el usuario visita esta URL, muestro este componente»); el tag **`<router-outlet>`** como espacio reservado que Angular reemplaza por el componente de la ruta visitada; opción `--routing` al crear el proyecto.
- **Directivas**: cada componente es «técnicamente una directiva con plantilla»; **estructurales** cambian el DOM — `*ngIf` (condicional) y `*ngFor` (iteración demostrada sobre una lista de strings); **de atributo** cambian apariencia/comportamiento — `[ngStyle]` con un método `getColor()` que devuelve verde/rojo según el estado online.
- **Binding bidireccional**: «si el modelo cambia la vista se actualiza y viceversa»; demo con `<input [(ngModel)]>` — que exige importar **FormsModule** en el app.module (error de compilación mostrado y resuelto en vivo).
- **Servicios**: para encapsular y reutilizar funcionalidad; demo breve con inyección de dependencias.
- **Directiva personalizada**: `@Directive` con **HostListener** sobre `mouseenter`/`mouseleave` para un efecto highlight — escucha eventos del elemento host y ejecuta un método.

## Notas críticas

- Título inflado («en 10 minutos» — 18:43 reales); errores de compilación mostrados y corregidos en vivo (didáctica honesta). Sin patrocinios. Garbiñeos sistemáticos del ASR normalizados solo aquí: «engine»=ng serve, «anguilar»=Angular, «app.lutin.móvil/app.modium/app.movil»=app-routing.module/app.module, «en geforce»=*ngFor, «pilo»=pila/compila, «House listener»=HostListener, «mpm»=npm.

## Cruces

- Serie de crash-courses del mismo canal (Vue/React/Blazor, enlaces en descripción — candidatos para futuras ingestas); se suma al hilo frameworks-frontend (×1); tangencial con el hilo agentes/carpetas y la fila de Python desktop (WL-778). Sin página afín existente de frameworks front — candidata para consolidación.
