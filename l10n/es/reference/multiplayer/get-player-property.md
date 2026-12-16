# get Player Property

Obtén el valor de una propiedad del jugador.

```sig
mp.getPlayerProperty(mp.playerSelector(mp.PlayerNumber.One), PlayerProperty.Index)
```

Las propiedades del jugador contienen información de identidad. Se fijan al crear un objeto [jugador](/types/player) para identificarlo de forma única. Ahora hay dos propiedades: ``||mp:índice||`` y ``||mp:número||``.

## Parámetros

* **player**: el [jugador](/types/player) cuya propiedad se obtiene.
* **prop**: la propiedad cuyo **valor** se obtiene:
>* `index`: el índice del jugador, empezando en cero, en la lista de objetos multijugador.
>* `number`: el número de jugador del objeto jugador.

## Devuelve

* un [número](/types/number) que es el valor de la propiedad.

## Ejemplo #example

Obtén el número de jugador de `player 1` y muéstralo con su objeto de personaje.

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

[obtener estado del jugador](/reference/multiplayer/get-player-state)

```package
multiplayer
```
