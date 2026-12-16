# cambiar vidas

Aumenta o disminuye el número de vidas del jugador en esta cantidad.

```sig
info.changeLifeBy(0)
```

El número de vidas aumenta en el valor del cambio si es mayor que cero (positivo). Si el número es menor que cero (negativo), el número de vidas disminuye en ese valor.

## Parámetros

* **value**: un [número](/types/number) que cambia el número de vidas. Los números positivos añaden vidas, los negativos quitan vidas.

## Ejemplo #example

Añade `20` vidas cuando el jugador llegue a `10000` puntos.

### Un jugador

```blocks
let giveLives = true

if (info.score() > 9999) {
    if (giveLives) {
        info.changeLifeBy(20)
        giveLives = false
    }
}
```

### Multijugador

```blocks
let giveLives = true

if (info.player2.score() > 9999) {
    if (giveLives) {
        info.player2.changeLifeBy(20)
        giveLives = false
    }
}
```

## Véase también #seealso

[fijar vidas](/reference/info/set-life),
[vidas](/reference/info/life)
