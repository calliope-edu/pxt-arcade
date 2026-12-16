# Arreglo

Un *arreglo* es una lista de otros elementos de un tipo sencillo (primitivo).

## #intro

Un arreglo es una lista de elementos que son números, valores booleanos o cadenas. Los arreglos tienen una longitud, que es el número de elementos que contienen. Puedes obtener y cambiar los valores de los elementos en distintos lugares de un arreglo. Encuentras los elementos de un arreglo por su posición.

Los arreglos son flexibles: pueden crecer y encogerse. Puedes añadir y quitar elementos en cualquier lugar.

## Crear un arreglo

Un arreglo se crea haciendo una lista de elementos.

```blocks
let scores = [9, 8, 3, 5, 6, 8];
```

Aquí el arreglo se convierte automáticamente en un arreglo de [números](/types/number), porque se creó con elementos que son números.

Puedes usar otros tipos, como [cadena](/types/string).

```blocks
let directions = ["East", "North", "South", "West"];
```

Si quieres crear un arreglo sin elementos (arreglo vacío), tienes que indicar qué tipo debe tener el arreglo. Es que todavía no hay elementos que fijen el tipo automáticamente.

```typescript
let scores: number[] = [];
```

## Elementos de un arreglo

Cuando se añade una entrada a un arreglo, se convierte en un *elemento* del arreglo. Los elementos de un arreglo se encuentran mediante un *índice*. Es la posición del elemento en el arreglo, o el *orden* de los elementos en el arreglo. Las posiciones de un arreglo empiezan con el índice `0`. El primer lugar del arreglo es `0`, el segundo lugar es `1`, y así sucesivamente.

```blocks
let scores = [9, 8, 3, 5, 6, 8];
let firstScore= scores[0];
let secondScore = scores[1];
```

## Longitud de los arreglos

Los arreglos siempre tienen una longitud. El último elemento de un arreglo tiene el índice *longitud del arreglo - 1*. Los índices empiezan en `0`, por eso el índice del último elemento es uno menos que la longitud del arreglo.

```blocks
let directions = ["East", "North", "South", "West"];
let count = directions.length;
```

## Avanzado

Los arreglos son muy útiles para reunir y ordenar información. Hay más operaciones y funciones avanzadas que puedes usar con los arreglos.

En el ejemplo siguiente se inserta un número en medio de un arreglo con [**insertAt**](/reference/arrays/insert-at).

```blocks
let scores = [8, 5, 9, 3, 2, 4];
scores.insertAt(3, 1);
```

## #examples

### Véase también #seealso
