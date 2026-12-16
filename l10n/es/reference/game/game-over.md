# fin del juego

Termina el juego y muestra la puntuación.

```sig
game.gameOver(false)
```

Cuando terminas el juego, se detiene todo el control del juego y aparece un mensaje de que el juego ha terminado. La última escena se queda en la pantalla y se muestran la puntuación actual y la más alta. El programa del juego vuelve a empezar cuando pulsas una tecla o un botón.

Si hay un mensaje de fin del juego para la victoria o la derrota, se muestra. Si hay un efecto de fin del juego, también se muestra, y también suena un sonido de fin del juego si lo hay. Si no hay mensaje, efecto ni sonido para la victoria o la derrota, se usa uno predeterminado.

## Parámetros

* **win**: un valor [booleano](/types/boolean) opcional que indica si se ha ganado el juego.

## Ejemplo #example

### ¿Sin vidas? Fin del juego #ex1

Comprueba cada segundo si quedan vidas. Si no quedan, ¡termina el juego!

```blocks
game.onUpdateInterval(1000, function () {
	if (info.life() < 1) {
        game.setGameOverEffect(false, effects.dissolve)
        game.gameOver(false)
    }
})
```

### Mostrar un efecto de fin del juego #ex2

Cuando la puntuación llegue a `20`, termina el juego y muestra el efecto ``bubbles``.

```blocks
game.onUpdateInterval(100, function () {
    info.changeScoreBy(1)
})
game.onUpdate(function () {
    if (info.score() > 20) {
        game.setGameOverEffect(false, effects.bubbles)
        game.gameOver(false)
    }
})
```

## Véase también #seealso

[iniciar cuenta atrás](/reference/info/start-countdown),
[usar efecto de fin del juego](/reference/game/set-game-over-effect),
[usar mensaje de fin del juego](/reference/game/set-game-over-message),
[usar sonido de fin del juego](/reference/game/set-game-over-playable)
