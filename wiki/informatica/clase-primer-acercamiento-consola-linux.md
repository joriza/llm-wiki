# Clase: primer acercamiento a la consola Linux (sin instalar nada)

- **Fuente**: video «Linux REAL dentro de tu navegador y sin instalar nada!» — hdeleon.net (Héctor de León), 2026-11-30, 8:32 — `raw/informatica/2026-11-30-linux-real-en-tu-navegador-hdeleon.md` · https://www.youtube.com/watch?v=5j0sD8cLUlk
- **Público**: alumnos sin experiencia previa en Linux.
- **Duración estimada de la clase**: 45–60 min.
- **Requisito**: solo un navegador. Entrar a **https://unkernel.dev** — es un Linux real (Debian 13) compilado a WebAssembly que corre en una pestaña. Se emulan CPU, disco y red; se puede romper sin consecuencias: si algo falla, se recarga la página y listo. Ese es justamente el valor pedagógico: perder el miedo a la consola.

## Objetivos

Al finalizar la clase el alumno puede:

1. Abrir una terminal, reconocer el *prompt* y ejecutar comandos leyendo su salida.
2. Consultar qué sistema corre (kernel, distribución, RAM, disco) desde la consola.
3. Crear carpetas y archivos, escribir contenido y releerlo.
4. Instalar programas desde la consola con `apt` y usarlos (`curl`, Python, un servidor web).

## Concepto previo (2 min, del video)

La consola es una forma de hablarle a la computadora con órdenes escritas. En el video se usa un Linux que corre *dentro del navegador*: mismo sistema que una máquina real, pero hardware emulado y ambiente desechable. Ideal para aprender: «échalo a perder, no pasa nada».

## Bloque 1 — ¿Dónde estoy? Inspección del sistema

> Comando → qué hace → qué esperar en pantalla.

```bash
top            # procesos en vivo: CPU y memoria por proceso. Salir con q
uname -a       # versión del kernel y arquitectura
cat /etc/os-release   # qué distribución es (aquí: Debian GNU/Linux 13)
free -m        # memoria RAM total, usada y libre, en megabytes
df -h          # espacio de disco por partición, en unidades legibles
```

**Ejercicio 1.1**: corré los cinco comandos y anotá: ¿qué kernel dice `uname`? ¿Cuánta RAM libre reporta `free`? ¿Cuánto espacio libre queda en `/`?

## Bloque 2 — Archivos y carpetas

```bash
mkdir mi-clase        # crea una carpeta (ma-ke-dir: make directory)
cd mi-clase           # entra a la carpeta (change directory)
echo "hola desde Linux" > hola.txt   # escribe texto dentro de un archivo nuevo
cat hola.txt          # muestra el contenido del archivo
ls                    # lista lo que hay en la carpeta actual
```

**Ejercicio 2.1**: creá una carpeta con tu nombre, dentro un archivo `presentacion.txt` con una línea de texto, y mostrá su contenido con `cat`.

**Nota**: el `>` redirige la salida de un comando hacia un archivo. `echo` imprime texto; con `>` ese texto termina dentro del archivo en vez de en pantalla.

## Bloque 3 — Instalar programas con apt

`apt` es el instalador de paquetes de Debian/Ubuntu. Primero se actualiza el índice de paquetes, luego se instala:

```bash
apt update                 # actualiza la lista de paquetes disponibles
apt install curl           # instala curl (cliente para hacer pedidos HTTP)
curl https://example.com   # descarga y muestra el HTML de una página
```

La respuesta de `curl` es el HTML crudo de la página: la consola también puede hablar con internet.

## Bloque 4 — Programar desde la consola: Python

```bash
apt install python3        # instala Python 3
python3 --version          # verifica la versión instalada
```

Creá un archivo `app.py` con `echo` o con el editor que prefieras:

```bash
echo 'print("mi primer script desde la consola")' > app.py
python3 app.py             # lo ejecuta e imprime el mensaje
```

**Ejercicio 4.1**: modificá el script para que imprima tu nombre y el resultado de `2 + 2`.

## Bloque 5 — Un servidor web en una línea

```bash
mkdir sitio && cd sitio
echo "<h1>Hola desde Linux en el navegador</h1>" > index.html
python3 -m http.server 8000     # levanta un servidor web en el puerto 8000
```

En unkernel.dev, el puerto se previsualiza desde **Settings → Network → Preview**. Un servidor web completo corriendo dentro de una pestaña del navegador.

## Cierre y demo del video (opcional, con tiempo)

El video cierra instalando Firefox *dentro* del Linux que corre en el navegador:

```bash
apt update && apt install firefox
firefox --version          # confirma la instalación
```

Es la demo «inception»: un navegador que corre Linux que a su vez abre otro navegador. Sirve para mostrar hasta dónde llega la emulación; no es parte obligatoria de la práctica.

## Glosario mínimo

| Término | Significado |
| --- | --- |
| Prompt | El texto que espera tu orden (ej. `root@unkernel:~#`). |
| `~` | Tu carpeta personal (home). |
| `cd`, `mkdir`, `ls` | Moverse, crear carpetas, listar contenido. |
| `cat`, `echo`, `>` | Mostrar archivo, imprimir texto, redirigir a archivo. |
| `apt` | Gestor de paquetes de Debian/Ubuntu (`update` lista, `install` instala). |
| `sudo` | Ejecutar como administrador (en unkernel.dev sos root, no hace falta). |

## Tarea sugerida

En unkernel.dev (o cualquier terminal Linux): crear una carpeta `reporte`, generar dentro un `sistema.txt` con la salida de `uname -a`, y escribir en `notas.txt` tres cosas que te sorprendieron de la clase. Todo desde la consola, sin usar el mouse.
