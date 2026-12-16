# Pala

## {Introducción @unplugged}

¡**Pala** es una versión del famoso juego Pong para 2 jugadores!

![Una pelota rebota en las palas](/static/tutorials/paddle.gif)

## {Paso 1}

Empecemos con la pelota. Usa ``||variables(sprites):fijar miSprite a objeto||`` para crear un sprite de pelota. Cambia el nombre de la variable ``||variables(noclick):miSprite||`` a ``||variables(noclick):ball||``.

```blocks
let ball = sprites.create(img`
    . . 6 6 6 6 . .
    . 6 d 4 4 4 b .
    . c b 1 1 4 4 b
    . c b b 4 4 d b
    . . c b b d 1 c
    . . . c c b b .
`, SpriteKind.Player)
```

## {Paso 2}

Añade código para ``||sprites:ajustar la velocidad de ball a||`` ``||sprites:vx||`` ``100`` y ``||sprites:vy||`` ``100``. Añade también ``||sprites:fijar ball rebotar en la pared||``.

```blocks
let ball = sprites.create(img`
    . . 6 6 6 6 . .
    . 6 d 4 4 4 b .
    . c b 1 1 4 4 b
    . c b b 4 4 d b
    . . c b b d 1 c
    . . . c c b b .
`, SpriteKind.Player)
ball.setVelocity(100, 100)
ball.setBounceOnWall(true)
```

## {Paso 3}

Con un poco más de código, fija la ``||sprites:y||`` de ``||variables(noclick):ball||`` con ``||math:elegir al azar||`` a un valor entre ``0`` y ``120``.

```blocks
let ball = sprites.create(img`
    . . 6 6 6 6 . .
    . 6 d 4 4 4 b .
    . c b 1 1 4 4 b
    . c b b 4 4 d b
    . . c b b d 1 c
    . . . c c b b .
`, SpriteKind.Player)
ball.setVelocity(100, 100)
ball.setBounceOnWall(true)
ball.y = randint(0, 120)
```

## {Paso 4}

Crea una ``||functions:función||`` llamada ``create_ball`` y mueve el código de los pasos anteriores
de ``||loops:al inicio||`` a esta función. Ahora añade ``||functions:llamar create_ball||`` dentro de ``||loops:al inicio||``.

```blocks
function create_ball () {
    ball = sprites.create(img`
        . . 6 6 6 6 . .
        . 6 d 4 4 4 b .
        . c b 1 1 4 4 b
        . c b b 4 4 d b
        . . c b b d 1 c
        . . . c c b b .
    `, SpriteKind.Player)
    ball.setVelocity(100, 100)
    ball.setBounceOnWall(true)
    ball.y = randint(0, 120)
}
let ball: Sprite = null
create_ball()
```

## {Paso 5}

Ahora viene la pala izquierda. Añade un nuevo bloque ``||variables(sprites):fijar miSprite a objeto||`` dentro de ``||loops:al inicio||`` y cambia el nombre de la variable a ``||variables(noclick):left_paddle||``. Cambia el tipo a ``||sprites:LeftPaddles||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
let left_paddle = sprites.create(img`
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
`, SpriteKind.LeftPaddles)
```

## {Paso 6}

Haz que ``||variables(noclick):left_paddle||`` se mueva arriba y abajo con
``||controller:mover left_paddle con los botones||``. Usa la velocidad `0` para ``||controller:vx||`` y `150`
para ``||controller:vy||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
let left_paddle = sprites.create(img`
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
`, SpriteKind.LeftPaddles)
controller.moveSprite(left_paddle, 0, 150)
```

## {Paso 7}

Añade código para ``||sprites:fijar left_paddle izquierda||`` a la posición ``0``.
Además necesitas ``||sprites:establecer left_paddle permanecer en pantalla||`` para que la pala no desaparezca.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
let left_paddle = sprites.create(img`
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    a 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
    8 8 1
`, SpriteKind.LeftPaddles)
controller.moveSprite(left_paddle, 0, 150)
left_paddle.left = 0
left_paddle.setStayInScreen(true)
```

## {Paso 8}

Crea una ``||functions:función||`` llamada ``create_left_paddle`` y mueve a esta función el código que añadiste en ``||loops:al inicio||``. Ahora añade ``||functions:llamar create_left_paddle||`` dentro de ``||loops:al inicio||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
let left_paddle: Sprite = null
function create_left_paddle() {
    left_paddle = sprites.create(img`
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
    `, SpriteKind.LeftPaddles)
    controller.moveSprite(left_paddle, 0, 150)
    left_paddle.left = 0
    left_paddle.setStayInScreen(true)
}
create_left_paddle()
```

## {Paso 9}

Crea otra ``||functions:función||`` llamada ``create_right_paddle``. Contendrá el código para ``||variables(noclick):right_paddle||``.
Copia todo el código de la función ``create_left_paddle`` y pégalo en esta nueva
función. Cambia todas las variables ``||variables(noclick):left_paddle||`` de esta función por
``||variables(noclick):right_paddle||``. Ahora añade ``||functions:llamar create_right_paddle||`` dentro de ``||loops:al inicio||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
function create_right_paddle() {
    right_paddle = sprites.create(img`
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
    `, SpriteKind.LeftPaddles)
    controller.moveSprite(right_paddle, 0, 150)
    right_paddle.left = 0
    right_paddle.setStayInScreen(true)
}
let right_paddle: Sprite = null
create_right_paddle()
```

## {Paso 10}

Vamos a cambiar algo más en ``create_right_paddle``. Pon el tipo del sprite de la pala en ``||sprites:RightPaddles||``. Cambia el ajuste de posición de la pala de ``||sprites:izquierda||`` a
``||sprites:derecha||`` y pon el valor en `160`. Para convertirlo en un juego de 2 jugadores, sustituye el
código ``||controller:mover||`` ``||variables(noclick):right_paddle||`` por el bloque multijugador ``||controller:jugador 2 mover||`` para
``||variables(noclick):right_paddle||``. Usa los mismos valores para ``||controller:vx||`` y ``||controller:vy||``.

```blocks
namespace SpriteKind {
    export const RightPaddles = SpriteKind.create()
}
function create_right_paddle() {
    right_paddle = sprites.create(img`
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
    `, SpriteKind.RightPaddles)
    controller.player2.moveSprite(right_paddle, 0, 150)
    right_paddle.right = 160
    right_paddle.setStayInScreen(true)
}
let right_paddle: Sprite = null
create_right_paddle()
```

## {Paso 11}

Asegúrate de llamar a 3 funciones en ``||loops:al inicio||``: ``||functions:llamar create_ball||``, ``||functions:llamar create_left_paddle||`` y ``||functions:llamar create_right_paddle||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
    export const RightPaddles = SpriteKind.create()
}
function create_ball () {
    ball = sprites.create(img`
        . . 6 6 6 6 . .
        . 6 d 4 4 4 b .
        . c b 1 1 4 4 b
        . c b b 4 4 d b
        . . c b b d 1 c
        . . . c c b b .
    `, SpriteKind.Player)
    ball.setVelocity(100, 100)
    ball.setBounceOnWall(true)
    ball.y = randint(0, 120)
}
function create_left_paddle() {
    left_paddle = sprites.create(img`
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
    `, SpriteKind.LeftPaddles)
    controller.moveSprite(left_paddle, 0, 150)
    left_paddle.left = 0
    left_paddle.setStayInScreen(true)
}
function create_right_paddle() {
    right_paddle = sprites.create(img`
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        a 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
        8 8 1
    `, SpriteKind.RightPaddles)
    controller.player2.moveSprite(right_paddle, 0, 150)
    right_paddle.right = 160
    right_paddle.setStayInScreen(true)
}
let ball: Sprite = null
let left_paddle: Sprite = null
let right_paddle: Sprite = null
create_ball()
create_left_paddle()
create_right_paddle()
```

## {Paso 12}

Añade un evento que ejecute código cuando ``||variables(noclick):ball||`` toque ``||variables:left_paddle||``. Eso ocurre en el caso ``||sprites:cuando el||`` ``||variables(noclick):sprite||`` ``||sprites:de tipo Player coincide con||`` ``||variables(noclick):otroSprite||`` ``||sprites:de tipo LeftPaddles||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
sprites.onOverlap(SpriteKind.Player, SpriteKind.LeftPaddles, function (sprite, otroSprite) {
})
```

## {Paso 13}

Dentro de este evento, invierte la velocidad horizontal de ``||variables(noclick):sprite||`` para que la pelota rebote en la pala. Para ello usa ``||sprites:fijar sprite vx (velocidad x) a||`` con el valor negativo de la velocidad horizontal, es decir, ``||variables(noclick):sprite||`` ``||sprites:vx (velocidad x)||`` por ``-1``. Añade también ``||info:cambiar puntaje por||`` ``1`` para la persona que controla ``||variables(noclick):left_paddle||``.

```blocks
namespace SpriteKind {
    export const LeftPaddles = SpriteKind.create()
}
sprites.onOverlap(SpriteKind.Player, SpriteKind.LeftPaddles, function (sprite, otroSprite) {
    sprite.vx = sprite.vx * -1
    info.changeScoreBy(1)
})
```

## {Paso 14}

Copia el evento con todo su código del paso anterior. En este evento, cambia el tipo de ``||variables(noclick):otroSprite||`` de ``||sprites:LeftPaddles||`` a ``||sprites:RightPaddles||``. Sustituye ``||info:cambiar puntaje por||`` por el bloque multijugador ``||info:cambiar puntaje de jugador 2 por||`` para la persona que controla ``||variables(noclick):right_paddle||``. Mantén el aumento de ``1``.

```blocks
namespace SpriteKind {
    export const RightPaddles = SpriteKind.create()
}
sprites.onOverlap(SpriteKind.Player, SpriteKind.RightPaddles, function (sprite, otroSprite) {
    sprite.vx = sprite.vx * -1
    info.player2.changeScoreBy(1)
})
```
