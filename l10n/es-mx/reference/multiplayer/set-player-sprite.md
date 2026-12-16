# set Player Sprite

Asigna un objeto de personaje a un jugador.

```sig
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.Two), sprites.create(img``))
```

El objeto fijado para un [jugador](/types/player) se mueve cuando los botones del control están activados para ese jugador. Además, los [indicadores]() de jugador se muestran con el objeto.

## Parámetros

* **player**: el [jugador](/types/player) al que se asigna un objeto.
* **sprite**: el objeto que se fija como objeto de personaje de **player**.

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

[sprite del jugador](/reference/multiplayer/get-player-sprite),
[fijar indicadores de jugador](/reference/multiplayer/set-player-indicators-visible)

```package
multiplayer
```
