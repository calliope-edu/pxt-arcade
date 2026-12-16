# Paseo de domingo

## {Introducción @unplugged}

En los juegos, muchas cosas tienen que pasar una y otra vez: hay que crear enemigos y objetos que recoger, comprobar las condiciones para ganar, etc. Con el evento ``||game:al actualizar el juego cada||`` puedes ejecutar código a intervalos fijos de tiempo, de forma que se repita siempre.

## {Paso 1 @fullscreen}

Quita todo lo que haya ahora en el área de trabajo y busca ``||game:al actualizar el juego cada 500 ms||`` en ``||game:Juego||``. Arrástralo al área de trabajo.

```blocks
game.onUpdateInterval(500, function () {

})
```

## {Paso 2 @fullscreen}

En ``||game:al actualizar el juego cada 500 ms||``, cambia el 500 por 1000. Así el evento ocurre una vez por segundo, porque 1 ms es una milésima de segundo.

```blocks
game.onUpdateInterval(1000, function () {

})
```

## {Paso 3 @fullscreen}

Busca ``||sprites:proyectil desde el lado||`` en ``||sprites:Objetos||`` y arrástralo dentro de ``||game:al actualizar el juego cada||``. Abre el editor de imágenes de ``||variables:proyectil||`` y elige o dibuja un coche que mire hacia la **derecha**.

```blocks
let proyectil: Sprite = null;
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . 2 2 2 2 2 2 2 2 . . . .
. . . 2 4 2 2 2 2 2 2 c 2 . . .
. . 2 c 4 2 2 2 2 2 2 c c 2 . .
. 2 c c 4 4 4 4 4 4 2 c c 4 2 d
. 2 c 2 e e e e e e e b c 4 2 2
. 2 2 e b b e b b b e e b 4 2 2
. 2 e b b b e b b b b e 2 2 2 2
. e e 2 2 2 e 2 2 2 2 2 e 2 2 2
. e e e e e e f e e e f e 2 d d
. e e e e e e f e e f e e e 2 d
. e e e e e e f f f e e e e e e
. e f f f f e e e e f f f e e e
. . f f f f f e e f f f f f e .
. . . f f f . . . . f f f f . .
. . . . . . . . . . . . . . . .
`, 50, 50)
})
```

## {Paso 4 @fullscreen}

En ``||sprites:proyectil||``, fija el valor de ``||sprites:vy||`` en `0` para que los coches vayan **solo** hacia la derecha.

```blocks
let proyectil: Sprite = null;
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . 2 2 2 2 2 2 2 2 . . . .
. . . 2 4 2 2 2 2 2 2 c 2 . . .
. . 2 c 4 2 2 2 2 2 2 c c 2 . .
. 2 c c 4 4 4 4 4 4 2 c c 4 2 d
. 2 c 2 e e e e e e e b c 4 2 2
. 2 2 e b b e b b b e e b 4 2 2
. 2 e b b b e b b b b e 2 2 2 2
. e e 2 2 2 e 2 2 2 2 2 e 2 2 2
. e e e e e e f e e e f e 2 d d
. e e e e e e f e e f e e e 2 d
. e e e e e e f f f e e e e e e
. e f f f f e e e e f f f e e e
. . f f f f f e e f f f f f e .
. . . f f f . . . . f f f f . .
. . . . . . . . . . . . . . . .
`, 50, 0)
})
```

## {Paso 5 @fullscreen}

Busca ``||sprites:fijar miSprite x a 0||`` en ``||sprites:Objetos||`` y arrástralo debajo de ``||variables:fijar proyectil a||``. Cambia ``||variables:miSprite||`` por ``||variables:proyectil||`` y cambia ``||sprites:x||`` por ``||sprites:y||``.

```blocks
let proyectil: Sprite = null;
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . 2 2 2 2 2 2 2 2 . . . .
. . . 2 4 2 2 2 2 2 2 c 2 . . .
. . 2 c 4 2 2 2 2 2 2 c c 2 . .
. 2 c c 4 4 4 4 4 4 2 c c 4 2 d
. 2 c 2 e e e e e e e b c 4 2 2
. 2 2 e b b e b b b e e b 4 2 2
. 2 e b b b e b b b b e 2 2 2 2
. e e 2 2 2 e 2 2 2 2 2 e 2 2 2
. e e e e e e f e e e f e 2 d d
. e e e e e e f e e f e e e 2 d
. e e e e e e f f f e e e e e e
. e f f f f e e e e f f f e e e
. . f f f f f e e f f f f f e .
. . . f f f . . . . f f f f . .
. . . . . . . . . . . . . . . .
`, 50, 0)
    proyectil.y = 0
})
```

## {Paso 6 @fullscreen}

Busca ``||math:escoger al azar de 0 a 10||`` en ``||math:Matemática||`` y úsalo para sustituir el 0 de ``||sprites:fijar proyectil y a 0||``.

Así ``||variables:proyectil||`` se coloca en una posición ``||sprites:y||`` aleatoria entre `0` y `10`.

```blocks
let proyectil: Sprite = null;
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . 2 2 2 2 2 2 2 2 . . . .
. . . 2 4 2 2 2 2 2 2 c 2 . . .
. . 2 c 4 2 2 2 2 2 2 c c 2 . .
. 2 c c 4 4 4 4 4 4 2 c c 4 2 d
. 2 c 2 e e e e e e e b c 4 2 2
. 2 2 e b b e b b b e e b 4 2 2
. 2 e b b b e b b b b e 2 2 2 2
. e e 2 2 2 e 2 2 2 2 2 e 2 2 2
. e e e e e e f e e e f e 2 d d
. e e e e e e f e e f e e e 2 d
. e e e e e e f f f e e e e e e
. e f f f f e e e e f f f e e e
. . f f f f f e e f f f f f e .
. . . f f f . . . . f f f f . .
. . . . . . . . . . . . . . . .
`, 50, 0)
    proyectil.y = randint(0, 10)
})
```

## {Paso 7 @fullscreen}

Busca ``||scene:altura de pantalla||`` en ``||scene:Escenario||``. Úsalo para sustituir el 10 de ``||math:escoger al azar de 0 a 10||``.

``||scene:altura de pantalla||`` es la altura de la pantalla (120). Así ``||variables:proyectil||`` se coloca en una posición aleatoria del borde izquierdo de la pantalla.

```blocks
let proyectil: Sprite = null;
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . 2 2 2 2 2 2 2 2 . . . .
. . . 2 4 2 2 2 2 2 2 c 2 . . .
. . 2 c 4 2 2 2 2 2 2 c c 2 . .
. 2 c c 4 4 4 4 4 4 2 c c 4 2 d
. 2 c 2 e e e e e e e b c 4 2 2
. 2 2 e b b e b b b e e b 4 2 2
. 2 e b b b e b b b b e 2 2 2 2
. e e 2 2 2 e 2 2 2 2 2 e 2 2 2
. e e e e e e f e e e f e 2 d d
. e e e e e e f e e f e e e 2 d
. e e e e e e f f f e e e e e e
. e f f f f e e e e f f f e e e
. . f f f f f e e f f f f f e .
. . . f f f . . . . f f f f . .
. . . . . . . . . . . . . . . .
`, 50, 0)
    proyectil.y = randint(0, scene.screenHeight())
})
```

## {¡Lo has conseguido!}

¡Enhorabuena, ahora hay coches que cruzan la pantalla al azar! Con esto puedes crear tu propia versión de un juego en el que hay que cruzar una carretera, por ejemplo con una gallina o un pato. Solo recuerda que los ``||sprites:proyectiles||`` son por defecto del tipo ``||sprites:Proyectil||``.
