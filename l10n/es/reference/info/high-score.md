# mayor puntaje

Obtiene la puntuación más alta guardada para el juego.

```sig
info.highScore()
```

La puntuación más alta de tu programa de juego se guarda. Así puedes saber cuál ha sido la mejor puntuación del jugador.

## Devuelve

* un [número](/types/number) que es la puntuación más alta del juego.

## Ejemplo #example

Añade `9` vidas si el jugador ha tenido una puntuación máxima de `100000` puntos.

```blocks
let lifeBonus = true

if (info.highScore() >= 100000) {
    if (lifeBonus) {
        info.changeLifeBy(9)
        lifeBonus = false
    }
}
```

## Véase también #seealso

[fijar puntaje](/reference/info/set-score),
[cambiar puntaje por](/reference/info/change-score-by),
[puntuación](/reference/info/score)
