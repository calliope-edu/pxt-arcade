# get Player State

Obtén el valor de un estado del jugador.

```sig
mp.getPlayerState(mp.playerSelector(mp.PlayerNumber.One), MultiplayerState.score)
```

La información como la puntuación y las vidas del jugador está en el objeto de juego [jugador](/types/player). El objeto jugador ya tiene añadidos los estados ``||mp:score||`` y ``||mp:life||``.

## Parámetros

* **player**: el [jugador](/types/player) cuyo valor de estado se obtiene.
* **state**: el [estado](/reference/multiplayer/multiplayer-state) cuyo **valor** se obtiene, por ejemplo `score` o `life`.

## Devuelve

* **value**: un [número](/types/number) que es el valor de **state**.

## Ejemplo #example

Obtén la propiedad ``||mp:número||`` de `player 3`.

```blocks
scene.setBackgroundColor(10)
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.One), sprites.create(img`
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
mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).sayText("I'm player " + mp.getPlayerProperty(mp.playerSelector(mp.PlayerNumber.One), mp.PlayerProperty.Number))
```

## Véase también #seealso

[fijar estado del jugador](/refernece/multiplayer/set-player-state),
[cambiar estado del jugador por](/reference/multiplayer/change-player-state-by),
[obtener propiedad del jugador](/reference/multiplayer/get-player-property)

```package
multiplayer
```
