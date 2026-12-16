# is Button Pressed

Comprueba si un botón del control de un jugador está pulsado o no.

```sig
mp.isButtonPressed(mp.playerSelector(mp.PlayerNumber.One), mp.MultiplayerButton.A)
```

## Parámetros

* **player**: el jugador cuyo estado de botón se comprueba.
* **button**: el botón del control que se comprueba si está pulsado.

## Devuelve

* un valor [booleano](/types/boolean) con el estado del botón **button** de **player**. Es `true` si el botón está pulsado y `false` si no lo está.

## Ejemplo #example

Si `player 2` mantiene pulsada la flecha hacia arriba demasiado tiempo, gana `player 1`.

```blocks
let pressCount = 0
game.onUpdateInterval(500, function () {
    if (mp.isButtonPressed(mp.playerSelector(mp.PlayerNumber.Two), mp.MultiplayerButton.Up)) {
        pressCount += 1
        if (pressCount > 1) {
            mp.gameOverPlayerWin(mp.playerSelector(mp.PlayerNumber.One))
        }
    } else {
        pressCount = 0
    }
})
```

## Véase también #seealso

[cuando botón pulsado](/reference/multiplayer/on-button-pressed),
[mover con botones](/reference/multiplayer/move-with-buttons)


```package
multiplayer
```
