# elegir al azar

Elige al azar un elemento de un arreglo.

```sig
[""]._pickRandom()
```

En lugar de crear tú mismo un índice aleatorio para elegir un elemento, puedes obtener un elemento aleatorio del arreglo en un solo paso. El elemento se elige en un índice aleatorio dentro de la longitud del arreglo.

```block
let list: number[] = []
let item = list._pickRandom()
```

Así consigues un elemento aleatorio de forma más cómoda. Si no, primero tienes que crear un índice aleatorio antes de acceder al elemento.


```block
let list: number[] = []
let item = list[Math.randomRange(0, list.length - 1)]
```

## Devuelve

* Un elemento del arreglo elegido al azar.

## Ejemplo #example

Elige al azar un nombre para tu nueva mascota de un arreglo de nombres.

```blocks
let petNames = ["sparky", "fido", "spots", "fluffy", "muffin"]
let newName = petNames._pickRandom()
```

## Véase también

[eliminar en la posición](/reference/arrays/remove-at), [obtener](/reference/arrays/get), [eliminar el último elemento](/reference/arrays/pop), [eliminar el primer elemento](/reference/arrays/shift)