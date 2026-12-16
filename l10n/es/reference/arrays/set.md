# set

Guarda un valor en un arreglo en un índice.

```block
[""][0] = "item";
```

Si ya hay un elemento en el índice elegido del arreglo, se sustituye por el valor nuevo. Si usas un índice mayor que la longitud del arreglo, el arreglo se amplía para colocar el valor en el lugar que quieres. Todos los lugares entre el último elemento anterior y el nuevo último elemento tienen el valor `0`.

## Parámetros

* **index**: un [número](/types/number) que indica la posición del arreglo en la que se guarda el elemento.

## Ejemplo

Cambia de opinión y haz que el verde, en lugar del marrón, sea uno de tus colores favoritos.

```blocks
let favorColors = ["Naranja", "Azul", "Rojo", "Marrón", "Amarillo"];
favorColors[3] = "Verde";
```

## Véase también

[insert-at](/reference/arrays/insert-at)