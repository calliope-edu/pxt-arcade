# usar efecto de fin del juego

Establece un efecto que se muestra cuando termina el juego.

```sig
game.setGameOverEffect(true, effects.confetti)
```

## Parámetros

* **win**: un valor [booleano](/types/boolean). Ponlo a `true` para iniciar el efecto cuando el jugador gana el juego. Ponlo a `false` para iniciar el efecto cuando el jugador pierde.
* **effect**: el efecto que se muestra cuando termina el juego, por ejemplo `confettti`, `hearts` o `smiles`.

## Ejemplo #example

Termina el juego cuando el objeto gatito toque el borde izquierdo de la pantalla. Muestra el efecto de salpicadura cuando termine el juego.

```blocks
game.setGameOverEffect(true, effects.splatter)
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . 
    e e e . . . . e e e . . . . 
    c d d c . . c d d c . . . . 
    c b d d f f d d b c . . . . 
    c 3 b d d b d b 3 c . . . . 
    f b 3 d d d d 3 b f . . . . 
    e d d d d d d d d e . . . . 
    e d f d d d d f d e . b f b 
    f d d f d d f d d f . f d f 
    f b d d b b d d 2 b f f d f 
    . f 2 2 2 2 2 2 d b b d b f 
    . f d d d d d d d f f f f . 
    . . f d b d f d f . . . . . 
    . . . f f f f f f . . . . . 
    `, SpriteKind.Player)
miSprite.vx = -20
game.onUpdateInterval(500, function () {
    if (miSprite.left < 0) {
        game.gameOver(true)
    }
})
```

## Véase también #seealso

[usar mensaje de fin del juego](/reference/game/set-game-over-message),
[usar sonido de fin del juego](/reference/game/set-game-over-playable)
