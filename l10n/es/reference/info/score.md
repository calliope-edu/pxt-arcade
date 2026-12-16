# puntuación

Obtiene la puntuación actual del jugador.

```sig
info.score()
```

Tu programa tiene un contador de puntos con el que puedes llevar la cuenta de la puntuación actual de un jugador.

## Devuelve

* un [número](/types/number) que es la puntuación actual del jugador.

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

[fijar puntaje](/reference/info/set-score),
[cambiar puntaje por](/reference/info/change-score-by),
[en puntaje](/reference/info/on-score)
