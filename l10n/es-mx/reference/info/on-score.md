# en puntaje

Ejecuta código una vez cuando la puntaje del jugador llegue al valor indicado. Este código también se ejecuta una vez si la puntaje se "salta" el valor indicado porque ha cambiado en más de 1.

```sig
info.onScore(100, function () {})
```

## Parámetros

* **score**: la puntaje objetivo con la que se ejecuta este evento
* **handler**: el código que se ejecuta cuando la puntaje llega al valor objetivo o lo supera.

## Ejemplo #example

### Juego de clics #ex1

¡Cambia la puntaje del jugador en 1 cada vez que pulse el botón y muestra un texto cuando la puntaje llegue a 100!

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

### Superar la puntaje objetivo #ex3

Este ejemplo muestra qué pasa cuando la puntaje cambia en un valor mayor que 1. Cuando se pulsa el botón A, la puntaje
del jugador cambia en 10. ¡El evento se ejecuta igualmente, aunque espera una puntaje de 5!

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    info.changeScoreBy(10)
})
info.onScore(5, function () {
    game.splash("Score is " + info.score())
})

```

## Véase también #seealso

[puntaje](/reference/info/score),
[fijar puntaje](/reference/info/set-score),
[cambiar puntaje por](/reference/info/change-score-by)
