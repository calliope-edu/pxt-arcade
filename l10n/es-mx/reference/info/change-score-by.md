# cambiar puntaje por

Aumenta o disminuye la puntaje del jugador en esta cantidad.

```sig
info.changeScoreBy(0)
```

La puntaje total aumenta en el valor del cambio si es mayor que cero (positivo). Si el número es menor que cero (negativo), la puntaje total disminuye en ese valor.

## Parámetros

* **value**: un [número](/types/number) que cambia la puntaje actual.

## Ejemplo #example

Dale al jugador un bonus de `1000` puntos cuando llegue a `9` vidas.

### Un jugador

```blocks
let giveBonus = true

if (info.life() > 8) {
    if (giveBonus) {
        info.changeScoreBy(1000)
        giveBonus = false
    }
}
```

### Multijugador

```blocks
let giveBonus = true

if (info.player2.life() > 8) {
    if (giveBonus) {
        info.player2.changeScoreBy(1000)
        giveBonus = false
    }
}
```

## Véase también #seealso

[fijar puntaje](/reference/info/set-score),
[puntaje](/reference/info/score),
[en puntaje](/reference/info/on-score)
