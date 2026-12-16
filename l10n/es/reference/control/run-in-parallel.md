# run In Parallel

Ejecuta otro código al mismo tiempo que se ejecuta tu programa principal.

```sig
control.runInParallel(() => {})
```

A veces quieres que tu programa trabaje en más de una cosa a la vez. La parte principal de tu programa
va siempre en [``||al iniciar||``](/blocks/on-start). Pero también puedes poner otra parte de tu
programa en ``||control:ejecutar en paralelo||``. Esto es útil si quieres que tu programa siga haciendo cosas importantes
y no quieres esperar a que pasen otras acciones.

## Tareas separadas #tasks

Por ejemplo, podrías tener una pequeña tarea que hace girar un bit en una cadena de texto de 16
ceros. Se pone en un bloque ``||control:ejecutar en paralelo||``:

```blocks
let bitPos = 0
let rorit = true
let zeros = ""

control.runInParallel(function() {
    while (rorit) {
        if (bitPos > 15) {
            bitPos = 0
        }
        zeros = ""
        for (let i = 0; i < 16; i++) {
            if (bitPos == i) {
                zeros = zeros + "1"
            } else {
                zeros = zeros + "0"
            }
        }
        console.log(zeros)
        pause(200)
    }
})
```

En la parte principal del programa se añade código que activa la rotación del bit, hace una pausa de `5` segundos y luego la desactiva. Después hace otra pausa de `5` segundos e intenta volver a activar la rotación del bit. Pero la tarea en paralelo ya ha terminado y
la rotación del bit no vuelve a empezar.

```blocks
let rorit = true
pause(5000)
rorit = false
pause(5000)
rorit = true
```

## Parámetros

* **a**: el código que se ejecuta en segundo plano.

## Ejemplo #example

Usa una tarea en paralelo para crear un número mágico. En el programa principal, comprueba dos veces el valor del número mágico. La primera vez, enseguida. La
segunda vez, `2` segundos después, cuando la tarea en paralelo ya ha tenido tiempo de ejecutarse.

```blocks
let magic = 0

control.runInParallel(function() {
    magic = Math.randomRange(1000, 5000) 
})

console.logValue("magic", magic)
pause(2000)
console.logValue("magic", magic)
```

## #seealso
