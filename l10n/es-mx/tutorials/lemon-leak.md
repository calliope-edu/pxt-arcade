# Fuga de limón

### ~button /#tutorial:/tutorials/lemon-leak

¡Prueba este tutorial!

### ~

## {Introducción @unplugged}

![Animación del juego](/static/tutorials/lemon-leak.gif)

¡Hola! Vamos a crear un juego en el que unas fresas salvajes atacan a nuestro limón. El objetivo es que el limón no pierda su jugo esquivando las fresas que vuelan hacia él. Cada vez que una fresa choca con el limón, este pierde un poco de jugo.

## {Paso 1  @fullscreen}

Coloca el bloque ``||scene:establecer color de fondo a||`` de ``||scene:Escenario||`` dentro del bloque ``||loops:al inicio||``. Elige ``morado`` como color. Toma de ``||sprites:Objetos||`` un bloque ``||variables(sprites):fijar miSprite a||``. Haz clic en el recuadro gris y elige el limón de la galería. Toma de ``||controller:Controles||`` un bloque ``||controller:mover miSprite con los botones||`` para que podamos mover el limón.

![Elige la imagen del limón](/static/tutorials/lemon-leak/pick-a-lemon.gif)

```blocks
scene.setBackgroundColor(10)
let miSprite = sprites.create(img`
    4 4 4 . . 4 4 4 4 4 . . . . . .
    4 5 5 4 4 5 5 5 5 5 4 4 . . . .
    b 4 5 5 1 5 1 1 1 5 5 5 4 . . .
    . b 5 5 5 5 1 1 5 5 1 1 5 4 . .
    . b d 5 5 5 5 5 5 5 5 1 1 5 4 .
    b 4 5 5 5 5 5 5 5 5 5 5 1 5 4 .
    c d 5 5 5 5 5 5 5 5 5 5 5 5 5 4
    c d 4 5 5 5 5 5 5 5 5 5 5 1 5 4
    c 4 5 5 5 d 5 5 5 5 5 5 5 5 5 4
    c 4 d 5 4 5 d 5 5 5 5 5 5 5 5 4
    . c 4 5 5 5 5 d d d 5 5 5 5 5 b
    . c 4 d 5 4 5 d 4 4 d 5 5 5 4 c
    . . c 4 4 d 4 4 4 4 4 d d 5 d c
    . . . c 4 4 4 4 4 4 4 4 5 5 5 4
    . . . . c c b 4 4 4 b b 4 5 4 4
    . . . . . . c c c c c c b b 4 .
`, SpriteKind.Player)
controller.moveSprite(miSprite)
```

## {Paso 2}

Para que el limón no salga de la pantalla, añade un bloque ``||sprites:establecer miSprite permanecer en pantalla||``. Busca el bloque ``||info:iniciar cuenta atrás||`` y engánchalo al final. Cambia el tiempo de `10` a `30` segundos.

```blocks
scene.setBackgroundColor(10)
let miSprite = sprites.create(img`
    4 4 4 . . 4 4 4 4 4 . . . . . .
    4 5 5 4 4 5 5 5 5 5 4 4 . . . .
    b 4 5 5 1 5 1 1 1 5 5 5 4 . . .
    . b 5 5 5 5 1 1 5 5 1 1 5 4 . .
    . b d 5 5 5 5 5 5 5 5 1 1 5 4 .
    b 4 5 5 5 5 5 5 5 5 5 5 1 5 4 .
    c d 5 5 5 5 5 5 5 5 5 5 5 5 5 4
    c d 4 5 5 5 5 5 5 5 5 5 5 1 5 4
    c 4 5 5 5 d 5 5 5 5 5 5 5 5 5 4
    c 4 d 5 4 5 d 5 5 5 5 5 5 5 5 4
    . c 4 5 5 5 5 d d d 5 5 5 5 5 b
    . c 4 d 5 4 5 d 4 4 d 5 5 5 4 c
    . . c 4 4 d 4 4 4 4 4 d d 5 d c
    . . . c 4 4 4 4 4 4 4 4 5 5 5 4
    . . . . c c b 4 4 4 b b 4 5 4 4
    . . . . . . c c c c c c b b 4 .
`, SpriteKind.Player)
controller.moveSprite(miSprite)
miSprite.setStayInScreen(true)
info.startCountdown(30)
```

## {Paso 3}

Ahora saca un bloque ``||game:actualizar juego cada||`` de ``||game:Juego||``. Pon el tiempo en `1000` ms, es decir, 1 segundo. Arrastra de ``||sprites:Objetos||`` el bloque ``||variables(sprites):fijar proyectil a||`` ``||sprites:proyectil desde el lado||`` y colócalo dentro de ``||game:actualizar juego cada||``. Haz clic en el recuadro gris de la imagen y elige la fresa de la galería.

```blocks
let proyectil: Sprite = null
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . . 6 . . . . . . . .
        . . . . . . 8 6 6 . . . 6 8 . .
        . . . e e e 8 8 6 6 . 6 7 8 . .
        . . e 2 2 2 2 e 8 6 6 7 6 . . .
        . e 2 2 4 4 2 7 7 7 7 7 8 6 . .
        . e 2 4 4 2 6 7 7 7 6 7 6 8 8 .
        e 2 4 5 2 2 6 7 7 6 2 7 7 6 . .
        e 2 4 4 2 2 6 7 6 2 2 6 7 7 6 .
        e 2 4 2 2 2 6 6 2 2 2 e 7 7 6 .
        e 2 4 2 2 4 2 2 2 4 2 2 e 7 6 .
        e 2 4 2 2 2 2 2 2 2 2 2 e c 6 .
        e 2 2 2 2 2 2 2 4 e 2 e e c . .
        e e 2 e 2 2 4 2 2 e e e c . . .
        e e e e 2 e 2 2 e e e c . . . .
        e e e 2 e e c e c c c . . . . .
        . c c c c c c c . . . . . . . .
    `, 50, 50)
})
```

## {Paso 4}

Toma del cajón ``||math:Matemáticas||`` un bloque ``||math: elegir al azar||`` y ponlo en el campo ``vx`` del proyectil. En ``||math:elegir al azar||``, cambia el primer `0` por `-50` y el segundo número de `10` a `50`. Duplica este bloque y pon la copia en el campo ``vy``.

```blocks
let proyectil: Sprite = null
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . . 6 . . . . . . . .
        . . . . . . 8 6 6 . . . 6 8 . .
        . . . e e e 8 8 6 6 . 6 7 8 . .
        . . e 2 2 2 2 e 8 6 6 7 6 . . .
        . e 2 2 4 4 2 7 7 7 7 7 8 6 . .
        . e 2 4 4 2 6 7 7 7 6 7 6 8 8 .
        e 2 4 5 2 2 6 7 7 6 2 7 7 6 . .
        e 2 4 4 2 2 6 7 6 2 2 6 7 7 6 .
        e 2 4 2 2 2 6 6 2 2 2 e 7 7 6 .
        e 2 4 2 2 4 2 2 2 4 2 2 e 7 6 .
        e 2 4 2 2 2 2 2 2 2 2 2 e c 6 .
        e 2 2 2 2 2 2 2 4 e 2 e e c . .
        e e 2 e 2 2 4 2 2 e e e c . . .
        e e e e 2 e 2 2 e e e c . . . .
        e e e 2 e e c e c c c . . . . .
        . c c c c c c c . . . . . . . .
    `, randint(-50, 50), randint(-50, 50))
})
```

## {Paso 5}

Arrastra de ``||sprites:Objetos||`` un bloque ``||sprites:cuando el sprite de tipo coincide con||`` al área de trabajo. Cambia el tipo de ``otroSprite`` a ``Proyectil``. Arrastra de ``||sprites:Objetos||`` un bloque ``||sprites:miSprite empieza efecto||`` y colócalo dentro del bloque ``||sprites:coincide con||``. Haz clic en el símbolo **(+)** para ampliar el bloque y pon la duración del efecto en ``200`` ms.

```blocks
let miSprite: Sprite = null
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    miSprite.startEffect(effects.spray, 200)
})
```

## {Paso 6}

Para contar los impactos de las fresas en el limón, arrastra por último un bloque ``||info:cambiar puntaje por||`` de ``||info:Información||`` debajo del bloque ``||sprites:miSprite empieza efecto||``.

```blocks
let miSprite: Sprite = null
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    miSprite.startEffect(effects.spray, 200)
    info.changeScoreBy(1)
})
```

## {¡Lo lograste! @fullscreen}

¡Eso es todo! Ahora mueve el limón sin parar e intenta no perder demasiado jugo. Cada vez que una fresa golpea tu limón, se escapa un poco de jugo y el equipo de las fresas gana puntos. A ver si consigues mantener bajos los puntos de jugo durante los `30` segundos de juego.

![Jugar a Fuga de limón](/static/tutorials/lemon-leak/play-lemon-leak.jpg)
