# % probabilidad

Devuelve un valor booleano que es verdadero con una probabilidad en porcentaje determinada.

```sig
Math.percentChance(0)
```

## Parámetros

* **percentage**: un [número](/types/number) que indica la probabilidad en porcentaje de que el valor devuelto sea `true`. El porcentaje está entre `0` y `100`.

## Devuelve

* un [valor booleano](/types/boolean) que es `true` con la probabilidad **percentage** indicada.

## Ejemplo #example

Simula que al tirar un dado sale el número `1`. Usa una probabilidad en porcentaje para ver
si sale tu número.

```blocks
let isOne = Math.percentChance(100 / 6)
```

## Véase también

[escoger al azar](/reference/math/random-range)
