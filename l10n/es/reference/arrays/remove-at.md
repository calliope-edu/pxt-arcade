# remove At

Quita un elemento de una posición determinada de un arreglo.

```sig
[""].removeAt(0)
```

El tamaño del arreglo disminuye en uno. El elemento se quita del arreglo en la posición que quieras. Todos los elementos que estaban detrás del eliminado bajan a la siguiente posición más baja. Así, un arreglo con los números `4, 5, 9, 3, 2` pasa a ser `4, 5, 3, 2` si se quita `9` en la posición `2`. En bloques se ve así:

```block
let myNumbers = [4, 5, 9, 3, 2]
let item = myNumbers.removeAt(2)
```

## Parámetros

* **index**: la posición del arreglo de la que se quiere sacar el elemento.

## Devuelve

* el elemento del arreglo de la posición elegida.

## Ejemplo

Quita de la lista la exposición a la radiación más peligrosa.

```block
let radLevels = ["alpha", "beta", "gamma"]
let level = radLevels.indexOf("gamma")
let unzapped = radLevels.removeAt(level)
```

## Véase también

[remove at (sin valor devuelto)](/reference/arrays/remove-at-statement), [insert at](/reference/arrays/insert-at)