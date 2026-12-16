# Campo de estrellas

## {Introducción @unplugged}

Las estrellas que se mueven en el fondo de tu escena muestran muy bien el movimiento en un juego ambientado en el espacio. Si las estrellas cruzan la pantalla como proyectiles en movimiento, parece que el sprite de tu jugador surca el espacio a toda velocidad, aunque se quede en el mismo lugar de la pantalla.

![Fondo de campo de estrellas en acción](/static/concepts/star-field/star-field-background.gif)

## {Paso 1}

Toma un bloque ``||game:al actualizar el juego||`` de la categoría ``||game:Juego||`` de la caja de herramientas y arrástralo al área de trabajo.

```blocks
game.onUpdate(function () {

})
```

## {Paso 2}

Busca en ``||sprites:Objetos||`` el bloque ``||variables(sprites):fijar proyectil a||`` que lleva dentro un ``||sprites:proyectil desde el lado||``. Arrástralo dentro de ``||game:al actualizar el juego||``. Cambia `vx` a `0` y `vy` a `100`.

```blocks
game.onUpdate(function () {
    let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, 100)
})
```

## {Paso 3 @fullscreen}

Haz clic en el recuadro gris de ``||sprites:proyectil desde el lado||`` y pinta un único píxel blanco como estrella.

![Crear la imagen de la estrella](/static/concepts/star-field/creating-star-image.gif)

```blocks
game.onUpdate(function () {
    let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, 100)
})
```

## {Paso 4 @fullscreen}

Toma un ``||Math:elegir al azar entre 0 y 10||`` de ``||Math:Matemáticas||``. Colócalo en el campo ``||sprites:vy||`` del ``||sprites:proyectil||``, justo encima del ``100``. En ``||Math:elegir al azar entre 0 y 10||``, cambia el ``0`` a ``20`` y el ``10`` a ``30``.

```blocks
game.onUpdate(function () {
    let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, randint(20, 30))
})
```

## {Paso 5}

Vuelve a ``||sprites:Objetos||`` y busca ``||sprites:establecer miSprite en la posición||``. Colócalo debajo de ``||variables(sprites):fijar proyectil a||`` y cambia ``||variables:miSprite||`` por ``||variables:proyectil||``.

```blocks
game.onUpdate(function () {
    let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, randint(20, 30))
    proyectil.setPosition(0, 0)
})
```

## {Paso 6}

Toma otro ``||Math:elegir al azar entre 0 y 10||`` y ponlo como valor de ``||sprites:x||`` en ``||sprites:establecer proyectil en la posición||``. Busca ``||scene:ancho de pantalla||`` en ``||scene:Escenario||`` y úsalo para sustituir el ``10`` de ``||Math:elegir al azar entre 0 y 10||``.

```blocks
game.onUpdate(function () {
    let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, randint(20, 30))
    proyectil.setPosition(randint(0, scene.screenWidth()), 0)
})
```

## {Paso 7 @fullscreen}

Ahora se crean demasiadas estrellas. Puedes arreglarlo rodeando los bloques de ``||game:al actualizar el juego||`` con un bloque ``||logic:si entonces||``.

![Rodear con si entonces](/static/concepts/star-field/surround-if-then.gif)

```blocks
game.onUpdate(function () {
    if (true) {
        let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, randint(20, 30))
        proyectil.setPosition(randint(0, scene.screenWidth()), 0)
    }
})
```

## {Paso 8}

Toma un bloque ``||Math:0 % probabilidad||`` de ``||math:Matemáticas||`` y úsalo para sustituir la condición ``true`` de ``||logic: si entonces||``. Cambia el porcentaje de ``0`` a ``25``.

```blocks
game.onUpdate(function () {
    if (Math.percentChance(25)) {
        let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, randint(20, 30))
        proyectil.setPosition(randint(0, scene.screenWidth()), 0)
    }
})
```

## {¡Lo has conseguido!}

¡Genial, tu campo de estrellas está terminado! Construye sobre él el juego que quieras o sigue con el siguiente paso: allí te espera un desafío con el que puedes mejorar tu código.

## {Desafío extra @fullscreen}

En realidad, las estrellas del espacio están a millones de años luz de todo lo demás. Por eso no deberían chocar con otros objetos de ahí fuera.

Busca ``||sprites:fijar miSprite autodestruir||`` en ``||sprites:Objetos||``. Colócalo debajo de ``||variables(sprites):fijar proyectil a||`` y cambia ``||variables:miSprite||`` por ``||variables:proyectil||``. Cambia ``||sprites:autodestruir||`` por ``||sprites:fantasma||`` y haz clic en ``OFF`` para cambiarlo a ``ON``.

Esto también mejora mucho la velocidad de fotogramas, porque el juego ya no tiene que comprobar si las estrellas se superponen con otros sprites del juego.

```blocks
game.onUpdate(function () {
    if (Math.percentChance(25)) {
        let proyectil = sprites.createProjectileFromSide(img`
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . 1 . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . .
`, 0, randint(20, 30))
        proyectil.setPosition(randint(0, scene.screenWidth()), 0)
        proyectil.setFlag(SpriteFlag.Ghost, true)
    }
})
```
