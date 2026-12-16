# player Selector

Obtén un jugador con un selector de jugador.

```sig
mp.playerSelector(mp.PlayerNumber.One)
```

Los jugadores de un juego multijugador se representan con el objeto de juego [jugador](/types/player). Normalmente se accede a los objetos jugador con un selector de jugador. Los selectores llevan el nombre del número de jugador, por ejemplo `player 1`, `player 2`, etc. Muchos bloques multijugador necesitan un selector para indicar con qué jugador o jugadores usas el bloque.

## Parámetros

* **player**: un [jugador](/types/player) que se obtiene con el selector.

## Devuelve

* el [jugador](/types/player) elegido con el selector en **player**.

## Ejemplo #example

Pon un objeto de personaje para el jugador elegido con ``||mp:jugador 2||``.

```blocks
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.Two), sprites.create(img`
    . . . . f f f f f . . . . . . . 
    . . . f e e e e e f . . . . . . 
    . . f d d d d e e e f . . . . . 
    . c d f d d f d e e f f . . . . 
    . c d f d d f d e e d d f . . . 
    c d e e d d d d e e b d c . . . 
    c d d d d c d d e e b d c . . . 
    c c c c c d d e e e f c . . . . 
    . f d d d d e e e f f . . . . . 
    . . f f f f f e e e e f . . . . 
    . . . . f f e e e e e e f . f f 
    . . . f e e f e e f e e f . e f 
    . . f e e f e e f e e e f . e f 
    . f b d f d b f b b f e f f e f 
    . f d d f d d f d d b e f f f f 
    . . f f f f f f f f f f f f f . 
    `, SpriteKind.Player))
```

## Véase también #seealso

[jugador por número](/reference/multiplayer/get-player-by-number),
[jugador por índice](/reference/multiplayer/get-player-by-index)

```package
multiplayer
```
