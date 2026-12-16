# index Of

Obtiene el índice (la posición) del primer elemento del arreglo que coincide con el elemento buscado.

```sig
["hello"].indexOf("hello")
```

## Parámetros

* **item**: el elemento que se quiere encontrar en algún lugar del arreglo.
* **from**: un [número](/types/number) que es la posición del arreglo en la que empieza la búsqueda. Usa esta opción si quieres que la búsqueda empiece en un lugar después de `0`, la primera posición.

## Devuelve

* un [número](/types/number) que es la posición del arreglo en la que se encuentra el elemento. Este número es `-1` si no se encuentra ningún elemento que coincida en el arreglo.

## Ejemplo

Obtén el índice de "Popcorn" en una lista de aperitivos para el cine.

```blocks
let movieSnacks = ["mints", "cola", "pretzel", "popcorn", "peanuts"];
let popcorn = movieSnacks.indexOf("popcorn");
```