# usar como mejor puntuación

Establece el tipo de puntuación con el que se decide la mejor puntuación entre varias partidas.

```sig
game.setGameOverScoringType(game.ScoringType.HighScore)
```

Si con tu programa se juegan varias partidas, puedes decidir cómo se guarda la mejor puntuación. Puedes usar la puntuación más alta, la más baja o ninguna como mejor puntuación.

## Parámetros

* **type**: el tipo de puntuación con el que se guarda la mejor puntuación entre varias partidas:
>* `highest`: se usa la puntuación más alta como mejor puntuación.
>* `lowest`: se usa la puntuación más baja como mejor puntuación.
>* `none`: no se guarda ninguna mejor puntuación.

## Ejemplo #example

Establece el tipo de puntuación a `lowest`. Mueve el objeto del jugador hacia arriba o hacia abajo para esquivar los proyectiles. Si los proyectiles alcanzan a tu jugador, tu puntuación aumenta. Se guarda la puntuación más baja de todas las partidas jugadas.

```blocks
info.onCountdownEnd(function () {
    game.gameOver(true)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    info.changeScoreBy(1)
})
let proyectil: Sprite = null
game.setGameOverScoringType(game.ScoringType.LowScore)
let miSprite = sprites.create(img`
    . . . . . . . . . . b 5 b . . . 
    . . . . . . . . . b 5 b . . . . 
    . . . . . . . . . b c . . . . . 
    . . . . . . b b b b b b . . . . 
    . . . . . b b 5 5 5 5 5 b . . . 
    . . . . b b 5 d 1 f 5 5 d f . . 
    . . . . b 5 5 1 f f 5 d 4 c . . 
    . . . . b 5 5 d f b d d 4 4 . . 
    b d d d b b d 5 5 5 4 4 4 4 4 b 
    b b d 5 5 5 b 5 5 4 4 4 4 4 b . 
    b d c 5 5 5 5 d 5 5 5 5 5 b . . 
    c d d c d 5 5 b 5 5 5 5 5 5 b . 
    c b d d c c b 5 5 5 5 5 5 5 b . 
    . c d d d d d d 5 5 5 5 5 d b . 
    . . c b d d d d d 5 5 5 b b . . 
    . . . c c c c c c c c b b . . . 
    `, SpriteKind.Player)
miSprite.left = 10
controller.moveSprite(miSprite, 0, 100)
info.startCountdown(10)
game.onUpdateInterval(500, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . 2 2 . . . . . . . 
        . . . . . . 3 1 1 3 . . . . . . 
        . . . . . 2 1 1 1 1 2 . . . . . 
        . . . . . 2 1 1 1 1 2 . . . . . 
        . . . . . . 3 1 1 3 . . . . . . 
        . . . . . . . 2 2 . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        `, -60, randint(-30, 30))
})
```

## Véase también #seealso

[usar efecto de fin del juego](/reference/game/set-game-over-effect),
[usar sonido de fin del juego](/reference/game/set-game-over-playable),
[usar mensaje de fin del juego](/reference/game/set-game-over-message)