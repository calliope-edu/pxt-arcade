# para siempre

Ejecuta una parte del programa en segundo plano y repítela una y otra vez.

```sig
forever(() => {
})
```

El código dentro de un bucle ``||loops:para siempre||`` se ejecuta y se repite todo el tiempo mientras tu
programa esté activo. El código de otras partes de tu programa no se detiene mientras tu bucle ``||loops:para siempre||``
se ejecuta. Esto también vale para otros bucles ``||loops:para siempre||`` y para el bloque [``||control:ejecutar en paralelo||``](/reference/control/run-in-parallel).

## Parámetros

* **a**: el código que se debe ejecutar una y otra vez.

## Ejemplo #example

Crea un generador de estados de ánimo que escriba un estado de ánimo en la consola cada `5` segundos.

```blocks
let mood = ["happy", "sad", "joyful", "angry"]
forever(function () {
    console.log("mood = " + mood[Math.randomRange(0, 3)])
    pause(5000)
})
```

## Véase también #seealso

[mientras](/blocks/loops/while), [repetir](/blocks/loops/repeat),
[ejecutar en paralelo](/reference/control/run-in-parallel)
