# incluye

Determina si una cadena de texto contiene los caracteres de otra cadena determinada.

```sig
"hello world".include("world")
```

## Parámetros

* **item**: el elemento que quieres encontrar en algún lugar del arreglo.
* **from**: un [número](/types/number) que es la posición del arreglo donde empieza la búsqueda. Usa esta opción si quieres que la búsqueda empiece en un lugar después de `0`, la primera posición.

## Devuelve

* un [número](/types/number) que es la posición de la cadena en la que se encuentra el elemento. Este número es `-1` si no se encuentra ningún elemento que coincida en el arreglo.

## Ejemplo

Determina si `popcorn` está en la lista de aperitivos.

```blocks
let movieSnacks = "mints cola pretzel popcorn peanuts";
let popcorn = movieSnacks.includes("popcorn");
```