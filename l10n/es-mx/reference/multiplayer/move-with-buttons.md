# move With Buttons

Controla el movimiento de un objeto de jugador con los botones de flecha del control.

```sig
mp.moveWithButtons(mp.playerSelector(mp.PlayerNumber.One))
```

El objeto de un jugador se mueve en vertical o en horizontal con los botones de flecha del control. Los valores `vx` (horizontal) y `vy` (vertical) son las velocidades (píxeles por segundo) a las que se mueve el objeto cuando se pulsa un botón de flecha. Si no se fijan valores para `vx` y `vy`, se usa el valor por defecto `100`.

## Parámetros

* **player**: el jugador al que se le pone el control de movimiento.
* **vx**: una velocidad opcional a la que el jugador se mueve hacia la izquierda o la derecha. El valor por defecto es `100`.
* **vy**: una velocidad opcional a la que el jugador se mueve hacia arriba o hacia abajo. El valor por defecto es `100`.

## Ejemplo #example

Pon un objeto de personaje para `player 2` y haz que se mueva con los botones del control.

```blocks
scene.setBackgroundColor(10)
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.Two), sprites.create(img`
    . . . . . f f f f f . . . . . . 
    . . . . f e e e e e f . . . . . 
    . . . f d d d d d d e f . . . . 
    . . f d f f d d f f d f f . . . 
    . c d d d e e d d d d e d f . . 
    . c d c d d d d c d d e f f . . 
    . c d d c c c c d d d e f f f f 
    . . c d d d d d d d e f f b d f 
    . . . c d d d d e e f f f d d f 
    . . . . f f f e e f e e e f f f 
    . . . . f e e e e e e e f f f . 
    . . . f e e e e e e f f f e f . 
    . . f f e e e e f f f f f e f . 
    . f b d f e e f b b f f f e f . 
    . f d d f f f f d d b f f f f . 
    . f f f f f f f f f f f f f . . 
    `, SpriteKind.Player))
mp.moveWithButtons(mp.playerSelector(mp.PlayerNumber.Two))
```

## Véase también #seealso

[botón presionado](/reference/multiplayer/is-button-pressed)

```package
multiplayer
```
