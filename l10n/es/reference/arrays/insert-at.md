# insert At

Inserta un elemento en una posición determinada de un arreglo.

```sig
[0].insertAt(0, 0)
```

El tamaño del arreglo crece en uno. El elemento se añade al arreglo en la posición que quieras. Si ya hay un elemento en ese lugar, ese y todos los demás elementos se desplazan a la siguiente posición más alta. Así, un arreglo con los números `4, 5, 9, 3` será `4, 5, 9, 2, 3` si se inserta `2` en la posición 3. En bloques se ve así:

```block
let myNumbers = [4, 5, 9, 3];
myNumbers.insertAt(3, 2);
```

## Parámetros

* **index**: un [número](/types/number) que indica la posición del arreglo en la que se inserta el elemento.
* **value**: un valor que se inserta en el arreglo en la posición de **index**. El valor tiene el mismo [tipo](/types) que el tipo con el que se creó el arreglo: [número](/types/number), [booleano](/types/boolean), [cadena de texto](/types/string), etc.

## Ejemplo

Crea un arreglo ordenado que contenga los números de un arreglo desordenado, del valor más bajo al más alto.

```blocks
let removed = 0
let jumbled = [4, 5, 2, 1, 6, 9, 0, 3, 8, 7]
let ordered = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
for (let item of jumbled) {
    ordered.insertAt(item, item)
    removed = ordered.removeAt(item + 1)
}
```

## Véase también

[remove at](/reference/arrays/remove-at)