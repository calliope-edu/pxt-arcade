# eliminar en la posición (sin valor devuelto)

Quita un elemento de una posición determinada de un arreglo.

```sig
[""]._removeAtStatement(0)
```

El tamaño del arreglo disminuye en uno. El elemento se quita del arreglo en la posición que quieras. Todos los elementos que estaban detrás del eliminado bajan a la siguiente posición más baja. Así, un arreglo con los números
`4, 5, 9, 3, 2` pasa a ser `4, 5, 3, 2` si se quita `9` del índice `2` del arreglo. En bloques se ve así:

```block
let myNumbers = [4, 5, 9, 3, 2]
myNumbers.removeAt(2)
```

## Parámetros

- **index**: la posición del arreglo en la que se quita el elemento.

## Ejemplo

Quita el animal más grande de la lista de primates.

```block
let primates = ["chimpanzee", "baboon", "gorilla", "macaque"]
let largest = primates.indexOf("gorilla")
primates.removeAt(largest)
```

## Véase también

[eliminar en la posición](/reference/arrays/remove-at), [insertar en la posición](/reference/arrays/insert-at)