## Contar puntos

Contar puntos forma parte de casi todos los juegos. Se consiguen puntos por los logros, por eliminar enemigos o por acertar a otro jugador.

Normalmente los puntos se cuentan cuando pasa un evento concreto. Por ejemplo, cuando un proyectil toca otro sprite o cuando un sprite llega a una tesela concreta del escenario del juego.

La puntuación del juego se fija y se cambia con los bloques ``||info:fijar puntaje a||`` y ``||info:cambiar puntaje por||``.

```block
info.setScore(0)
info.changeScoreBy(1)
```

En cuanto se usan los bloques ``||info:fijar puntaje a||`` o ``||info:cambiar puntaje por||``, la puntuación actual se muestra en la pantalla. Con ``||info:fijar puntaje a||`` puedes fijar una puntuación inicial o volver a ponerla en otro valor. El bloque ``||info:cambiar puntaje por||`` suma una cantidad a la puntuación; si quieres, puede cambiarla en más de `1` punto. Las puntuaciones también pueden ser negativas, y puedes restar puntos con un valor negativo en ``||info:cambiar puntaje por||``.

### Ejemplo

Como ejemplo sencillo de contar puntos, en el siguiente juego el jugador dispara un proyectil a un sprite enemigo. Cuando el proyectil alcanza al sprite enemigo, algo que se detecta en el evento de superposición de los sprites, la puntuación sube `1` punto.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proyectil = sprites.createProjectileFromSprite(img`
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . 5 5 5 5 5 5 . . . . . 
        . . . . 5 5 5 5 5 5 5 5 . . . . 
        . . . . 5 5 5 5 5 5 5 5 . . . . 
        . . . . . 5 5 5 5 5 5 . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        `, blaster, 100, 0)
})
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Projectile, function (sprite, otroSprite) {
    info.changeScoreBy(1)
    sprite.startEffect(effects.confetti, 500)
    sprite.x = randint(100, 150)
    sprite.y = randint(0, scene.screenHeight())
})
let proyectil: Sprite = null
let blaster: Sprite = null
info.setScore(0)
blaster = sprites.create(img`
    e e . . . . . . . . . . . . . . 
    e e . . . . . . . . . . . . . . 
    e e e . . . . . . . . . . . . . 
    e e e . . . . . . . . . . . . . 
    e e e e . . . . . . . . . . . . 
    e e e e e . . . . . . . . . . . 
    e e e e e e . . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e . . . . . . . . . . 
    e e e e e . . . . . . . . . . . 
    e e e e . . . . . . . . . . . . 
    e e e . . . . . . . . . . . . . 
    e e e . . . . . . . . . . . . . 
    e e . . . . . . . . . . . . . . 
    e e . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
controller.moveSprite(blaster, 0, 100)
blaster.left = 0
let ball = sprites.create(img`
    . . . . . 2 2 2 2 2 2 . . . . . 
    . . . 2 2 2 2 2 2 2 2 2 2 . . . 
    . . 2 2 2 2 2 2 2 2 2 2 2 2 . . 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    . 2 2 2 2 2 2 2 2 2 2 2 2 2 2 . 
    . . 2 2 2 2 2 2 2 2 2 2 2 2 . . 
    . . . 2 2 2 2 2 2 2 2 2 2 . . . 
    . . . . . 2 2 2 2 2 2 . . . . . 
    `, SpriteKind.Enemy)
ball.x = 140
```

### Consultar la puntuación actual

Si quieres usar la puntuación actual en el código de tu juego, el bloque ``||info:puntuación||`` te da el valor actual.

```blocks
let bonus = 0
game.onUpdateInterval(500, function () {
    if (info.score() == 20) {
        info.changeScoreBy(bonus)
    }
})
```

### ¿Cuál es la puntuación más alta?

A veces quizá quieras anunciar que se ha conseguido una nueva puntuación más alta. Tu juego recuerda la puntuación más alta conseguida, y la obtienes con el bloque ``||info:mayor puntaje||``.

```blocks
let showOnce = true
let miSprite = sprites.create(img`
    . . . . . 5 5 5 5 5 5 5 . . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    5 5 5 5 5 f 5 5 5 5 f 5 5 5 5 5 
    5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
    5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
    5 5 5 5 5 5 5 5 f 5 5 5 5 5 5 5 
    5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
    5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 
    5 5 5 5 5 f 5 5 5 5 5 f 5 5 5 5 
    . 5 5 5 5 5 f f f f f 5 5 5 5 . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 5 . 
    . . . 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . . . . 5 5 5 5 5 5 5 . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
sprites.onOverlap(SpriteKind.Player, SpriteKind.Player, function (sprite, otroSprite) {
	if ((info.score() == info.highScore()) && showOnce) {
        miSprite.say("High score!")
        showOnce = false
    }
    info.changeScoreBy(1)
})
```
