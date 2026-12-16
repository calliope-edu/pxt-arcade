# shift

Quita el primer elemento del arreglo y lo devuelve.

```sig
[""].shift()
```

Se quita el primer elemento del arreglo, así que el arreglo tiene un elemento menos.

Si tienes un arreglo con 4 números, como 1, 2, 3 y 4, quitas el primer número del arreglo desplazándolo por delante; a esto se le llama *shifting*. Para quitar el número del arreglo con bloques, haz esto:

```block
let thoseNumbers = [1, 2, 3, 4];
let firstNumber = thoseNumbers.shift();
```

## Devuelve

* el primer elemento del arreglo.

## Ejemplo

Averigua cuántos números impares hay mientras quitas todos los números de la lista.

```blocks
let odds = 0;
let ints = [45, 78, 98, 3, 5, 6, 12, 643, 0, 34, 4];
while (ints.length > 0) {
    if ((ints.shift() % 2) > 0) {
        odds++;
    }
}
```

## Véase también

[unshift](/reference/arrays/unshift), [pop](/reference/arrays/pop)