# pop

Quita el último elemento del arreglo y lo devuelve.

```sig
["Hola"].pop()
```

Se quita el último elemento del arreglo, así que el arreglo tiene un elemento menos.

Si tienes un arreglo con 4 números, por ejemplo 1, 2, 3 y 4, quitas el último número del arreglo «sacándolo» del final. Para quitar el número del arreglo con bloques, haz lo siguiente:

```block
let thoseNumbers = [1, 2, 3, 4];
let lastNumber = thoseNumbers.pop();
```

## Devuelve

* El último elemento del arreglo.

## Ejemplo

Vacía el cajón de los trastos y comprueba si las tijeras están dentro. Hazlo quitando los elementos de la lista del cajón.

```blocks
let found = false;
let junk = ["paper clip", "pencil", "notepad", "glue", "scissors", "screw driver"];
while (junk.length > 0) {
    if (junk.pop() == "scissors") {
        found = true;
    }
}
```

## Véase también

[push](/reference/arrays/push), [shift](/reference/arrays/shift)