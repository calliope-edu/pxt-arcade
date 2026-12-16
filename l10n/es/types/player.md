# Jugador

Un **Player** (jugador) es un objeto del juego que representa a uno de los jugadores en un juego
[multijugador](/reference/multiplayer). Un objeto Player tiene asociados elementos, información y acciones que se refieren al estado real de un jugador en el juego.

Normalmente, a un objeto Player se le asigna un [sprite](/types/sprite) de personaje, y guarda la puntuación actual, las vidas, etc. También se registran para cada jugador acciones como las entradas del mando y el estado de la conexión.

Los objetos Player se suelen indicar con un selector que lleva el número del jugador.

```block
let myPlayer = mp.playerSelector(mp.PlayerNumber.One)
```

Del mismo modo, en JavaScript `myPlayer` es un objeto `Player` y se fija con el selector de ``||mp:jugador 1||``:

```typescript-ignore
let myPlayer: mp.Player = null

myPlayer = mp.playerSelector(mp.PlayerNumber.One)
```

## Ejemplo #example

```blocks
namespace MultiplayerState {
    export const gems = MultiplayerState.create()
}
mp.onControllerEvent(ControllerEvent.Connected, function (player) {
    if (player == mp.playerSelector(mp.PlayerNumber.Two)) {
        mp.getPlayerSprite(player).sayText("Player 2 is on!")
    }
})
mp.onScore(100, function (player) {
    if (player == mp.playerSelector(mp.PlayerNumber.One)) {
        mp.gameOverPlayerWin(mp.playerSelector(mp.PlayerNumber.One))
    }
})
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.Two), sprites.create(img`
    . . 4 4 4 . . . . 4 4 4 . . . . 
    . 4 5 5 5 e . . e 5 5 5 4 . . . 
    4 5 5 5 5 5 e e 5 5 5 5 5 4 . . 
    4 5 5 4 4 5 5 5 5 4 4 5 5 4 . . 
    e 5 4 4 5 5 5 5 5 5 4 4 5 e . . 
    . e e 5 5 5 5 5 5 5 5 e e . . . 
    . . e 5 f 5 5 5 5 f 5 e . . . . 
    . . f 5 5 5 4 4 5 5 5 f . . f f 
    . . f 4 5 5 f f 5 5 6 f . f 5 f 
    . . . f 6 6 6 6 6 6 4 4 f 5 5 f 
    . . . f 4 5 5 5 5 5 5 4 4 5 f . 
    . . . f 5 5 5 5 5 4 5 5 f f . . 
    . . . f 5 f f f 5 f f 5 f . . . 
    . . . f f . . f f . . f f . . . 
    `, SpriteKind.Player))
mp.moveWithButtons(mp.playerSelector(mp.PlayerNumber.One))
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
mp.moveWithButtons(mp.playerSelector(mp.PlayerNumber.Two))
```

# Véase también #seealso

[multijugador](/reference/multiplayer)

```package
multiplayer
```
