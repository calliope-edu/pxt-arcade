# get Player Sprite

Obtén el objeto de personaje asignado a un jugador.

```sig
mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One))
```

## Parámetros

* **player**: el [jugador](/types/player) cuyo objeto se devuelve.

## Devuelve

* el [objeto](/reference/types/sprite) asignado a **player**.

## Ejemplo #example

Haz que un objeto de jugador se mueva por la pantalla. Cuando el objeto llegue al borde de la pantalla, envíalo de vuelta en la dirección contraria y voltea su imagen.

```blocks
scene.setBackgroundColor(8)
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.One), sprites.create(img`
    .............ccfff..............
    ...........ccddbcf..............
    ..........ccddbbf...............
    ..........fccbbcf...............
    .....fffffccccccff.........ccc..
    ...ffbbbbbbbcbbbbcfff....ccbbc..
    ..fbbbbbbbbcbcbbbbcccff.cdbbc...
    ffbbbbbbffbbcbcbbbcccccfcdbbf...
    fbcbbb11ff1bcbbbbbcccccffbbf....
    fbbb11111111bbbbbcccccccbbcf....
    .fb11133cc11bbbbcccccccccccf....
    ..fccc31c111bbbcccccbdbffbbcf...
    ...fc13c111cbbbfcddddcc..fbbf...
    ....fccc111fbdbbccdcc.....fbbf..
    ........ccccfcdbbcc........fff..
    .............fffff..............
    `, SpriteKind.Player))
mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).vx = -20
game.onUpdateInterval(500, function () {
    if (mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).x < 0 || mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).x > scene.screenWidth()) {
        mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).image.flipX()
        mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).vx = mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).vx * -1
    } else {
        mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).startEffect(effects.bubbles, 100)
    }
})
```

## Véase también #seealso

[fijar sprite del jugador](/reference/multiplayer/set-player-sprite),
[jugador de sprite](/reference/multiplayer/get-player-by-sprite)

```package
multiplayer
```
