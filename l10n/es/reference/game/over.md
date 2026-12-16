# fin del juego

Termina el juego y muestra la puntuación.

```sig
game.over(false, effects.confetti)
```

Cuando terminas el juego, se detiene todo el control del juego y aparece un mensaje de que el juego ha terminado. La última escena se queda en la pantalla y se muestran la puntuación actual y la más alta. El programa del juego vuelve a empezar cuando pulsas una tecla o un botón.

Además, puedes elegir un efecto de pantalla opcional que se muestra al terminar el juego.

## Parámetros

* **win**: un valor [booleano](/types/boolean) opcional que indica si se ha ganado el juego. Si es `true`, se muestra un mensaje de que se ha ganado el juego.
* **effect**: un efecto integrado opcional que se muestra al terminar el juego.

## Ejemplo #example

### ¿Sin vidas? Fin del juego #ex1

Comprueba cada segundo si quedan vidas. Si no quedan, ¡termina el juego!

```blocks
game.onUpdateInterval(1000, function () {
	if (info.life() < 1) {
        game.over(false)
    }
})
```

### Mostrar un efecto de fin del juego

Cuando la puntuación llegue a `20`, termina el juego y muestra el efecto ``bubbles``.

```blocks
game.onUpdateInterval(100, function () {
    info.changeScoreBy(1)
})
game.onUpdate(function () {
    if (info.score() > 20) {
        game.over(false, effects.bubbles)
    }
})
```

## Véase también #seealso

[iniciar cuenta atrás](/reference/info/start-countdown)
