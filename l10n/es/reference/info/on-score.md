# en puntaje

Ejecuta código una vez cuando la puntuación del jugador llegue al valor indicado. Este código también se ejecuta una vez si la puntuación se "salta" el valor indicado porque ha cambiado en más de 1.

```sig
info.onScore(100, function () {})
```

## Parámetros

* **score**: la puntuación objetivo con la que se ejecuta este evento
* **handler**: el código que se ejecuta cuando la puntuación llega al valor objetivo o lo supera.

## Ejemplo #example

### Juego de clics #ex1

¡Cambia la puntuación del jugador en 1 cada vez que pulse el botón y muestra un texto cuando la puntuación llegue a 100!

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(1)
})
info.onScore(100, function () {
    game.splash("Score is " + info.score())
})

```

### Multijugador #ex2

En cada actualización del juego, da un punto al azar al jugador 1 o al jugador 2. ¡Quien llegue primero a 100, gana!

```blocks
info.player2.onScore(100, function () {
    game.splash("Player 2 wins!")
    game.reset()
})
info.player1.onScore(100, function () {
    game.splash("Player 1 wins!")
    game.reset()
})
game.onUpdate(function () {
    if (Math.percentChance(50)) {
        info.player1.changeScoreBy(1)
    } else {
        info.player2.changeScoreBy(1)
    }
})

```

### Superar la puntuación objetivo #ex3

Este ejemplo muestra qué pasa cuando la puntuación cambia en un valor mayor que 1. Cuando se pulsa el botón A, la puntuación
del jugador cambia en 10. ¡El evento se ejecuta igualmente, aunque espera una puntuación de 5!

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(10)
})
info.onScore(5, function () {
    game.splash("Score is " + info.score())
})

```

## Véase también #seealso

[puntuación](/reference/info/score),
[fijar puntaje](/reference/info/set-score),
[cambiar puntaje por](/reference/info/change-score-by)
