# Esquiva los barriles

## {Introducción @unplugged}

Crea un juego de acción en el que el personaje tiene que reaccionar rápido para esquivar barriles que van a toda velocidad. Si te golpea uno, ¡**FIN DEL JUEGO**!

![El juego Esquiva los barriles en acción](/static/lessons/barrel-dodger/barrel-dodger.gif)

## {Paso 1}

Vamos a construir una plataforma abajo del todo que sirva de suelo.

Coge ``||scene:fijar mapa de teselas a||`` y ponlo en ``||loops:al iniciar||``.
Haz clic en el cuadro gris para abrir el ``tilemap editor``.
Abajo a la izquierda, cambia el tamaño del mapa de teselas a ``10x8``
y dibuja una plataforma en las dos filas de abajo del mapa de teselas.
Por último, haz clic en el botón `Wall` y rellena esas dos filas con teselas de pared.

![Ejemplo: dibujar un mapa de teselas](/static/lessons/barrel-dodger/draw-tilemap.gif)

```blocks
namespace myTiles {
    //% blockIdentity=images._tile
    export const tile0 = img`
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
    `
}
// @highlight
tiles.setTilemap(tiles.createTilemap(
    hex`0a0008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000303030303030303030303030303030303030303`,
    img`
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        2 2 2 2 2 2 2 2 2 2
        2 2 2 2 2 2 2 2 2 2
    `,
    [myTiles.tile0,sprites.builtin.brick,sprites.builtin.oceanDepths0,sprites.builtin.oceanDepths3],
    TileScale.Sixteen
))
```

## {Paso 2}

Busca ``||variables(sprites):fijar miSprite a||`` en ``||sprites:Objetos||``. Arrástralo a ``||loops:al iniciar||`` y dibuja a tu personaje.

```blocks
namespace myTiles {
    //% blockIdentity=images._tile
    export const tile0 = img`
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
    `
}
// @highlight
tiles.setTilemap(tiles.createTilemap(
    hex`0a0008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000303030303030303030303030303030303030303`,
    img`
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        2 2 2 2 2 2 2 2 2 2
        2 2 2 2 2 2 2 2 2 2
    `,
    [myTiles.tile0,sprites.builtin.brick,sprites.builtin.oceanDepths0,sprites.builtin.oceanDepths3],
    TileScale.Sixteen
))
// @highlight
let miSprite: Sprite = sprites.create(img`
    . . . . . . 5 . 5 . . . . . . .
    . . . . . f 5 5 5 f f . . . . .
    . . . . f 1 5 2 5 1 6 f . . . .
    . . . f 1 6 6 6 6 6 1 6 f . . .
    . . . f 6 6 f f f f 6 1 f . . .
    . . . f 6 f f d d f f 6 f . . .
    . . f 6 f d f d d f d f 6 f . .
    . . f 6 f d 3 d d 3 d f 6 f . .
    . . f 6 6 f d d d d f 6 6 f . .
    . f 6 6 f 3 f f f f 3 f 6 6 f .
    . . f f d 3 5 3 3 5 3 d f f . .
    . . f d d f 3 5 5 3 f d d f . .
    . . . f f 3 3 3 3 3 3 f f . . .
    . . . f 3 3 5 3 3 5 3 3 f . . .
    . . . f f f f f f f f f f . . .
    . . . . . f f . . f f . . . . .
`, SpriteKind.Player)
```

## {Paso 3}

Abre el editor de mapas de teselas y busca la posición de la tesela donde quieres colocar tu sprite (pista: ¡es 1, 5!). La posición aparece abajo a la izquierda del editor.

Usa el bloque ``||scene:colocar miSprite encima de mapa de teselas col fila||`` para poner a tu personaje en esa tesela.

```blocks
namespace myTiles {
    //% blockIdentity=images._tile
    export const tile0 = img`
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
    `
}
// @highlight
tiles.setTilemap(tiles.createTilemap(
    hex`0a0008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000303030303030303030303030303030303030303`,
    img`
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        2 2 2 2 2 2 2 2 2 2
        2 2 2 2 2 2 2 2 2 2
    `,
    [myTiles.tile0,sprites.builtin.brick,sprites.builtin.oceanDepths0,sprites.builtin.oceanDepths3],
    TileScale.Sixteen
))
let miSprite: Sprite = sprites.create(img`
    . . . . . . 5 . 5 . . . . . . .
    . . . . . f 5 5 5 f f . . . . .
    . . . . f 1 5 2 5 1 6 f . . . .
    . . . f 1 6 6 6 6 6 1 6 f . . .
    . . . f 6 6 f f f f 6 1 f . . .
    . . . f 6 f f d d f f 6 f . . .
    . . f 6 f d f d d f d f 6 f . .
    . . f 6 f d 3 d d 3 d f 6 f . .
    . . f 6 6 f d d d d f 6 6 f . .
    . f 6 6 f 3 f f f f 3 f 6 6 f .
    . . f f d 3 5 3 3 5 3 d f f . .
    . . f d d f 3 5 5 3 f d d f . .
    . . . f f 3 3 3 3 3 3 f f . . .
    . . . f 3 3 5 3 3 5 3 3 f . . .
    . . . f f f f f f f f f f . . .
    . . . . . f f . . f f . . . . .
`, SpriteKind.Player)
// @highlight
tiles.placeOnTile(miSprite, tiles.getTileLocation(1, 5))
```

## {Paso 4}

Vamos a hacer que el sprite salte cuando pulsemos un botón. Para eso, moveremos
al personaje hacia arriba en el evento ``||controller:cuando botón A presionado||``. Dentro de ese evento, haz que el sprite suba con ``||sprites:vy (velocidad y)||``. Usa `-200` como valor de `vy`.

```blocks
let miSprite: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    miSprite.vy = -200
})
```

## {Paso 5}

Arrastra ``||sprites:fijar miSprite x||`` a ``||loops:al iniciar||``, haz clic en el menú desplegable y elige ``||sprites:ay (aceleración y)||``. Pon el valor en `500` para que la "gravedad" tire del personaje hacia abajo.

```blocks
namespace myTiles {
    //% blockIdentity=images._tile
    export const tile0 = img`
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
    `
}
// @highlight
tiles.setTilemap(tiles.createTilemap(
    hex`0a0008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000303030303030303030303030303030303030303`,
    img`
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        . . . . . . . . . .
        2 2 2 2 2 2 2 2 2 2
        2 2 2 2 2 2 2 2 2 2
    `,
    [myTiles.tile0,sprites.builtin.brick,sprites.builtin.oceanDepths0,sprites.builtin.oceanDepths3],
    TileScale.Sixteen
))
let miSprite: Sprite = sprites.create(img`
    . . . . . . 5 . 5 . . . . . . .
    . . . . . f 5 5 5 f f . . . . .
    . . . . f 1 5 2 5 1 6 f . . . .
    . . . f 1 6 6 6 6 6 1 6 f . . .
    . . . f 6 6 f f f f 6 1 f . . .
    . . . f 6 f f d d f f 6 f . . .
    . . f 6 f d f d d f d f 6 f . .
    . . f 6 f d 3 d d 3 d f 6 f . .
    . . f 6 6 f d d d d f 6 6 f . .
    . f 6 6 f 3 f f f f 3 f 6 6 f .
    . . f f d 3 5 3 3 5 3 d f f . .
    . . f d d f 3 5 5 3 f d d f . .
    . . . f f 3 3 3 3 3 3 f f . . .
    . . . f 3 3 5 3 3 5 3 3 f . . .
    . . . f f f f f f f f f f . . .
    . . . . . f f . . f f . . . . .
`, SpriteKind.Player)
tiles.placeOnTile(miSprite, tiles.getTileLocation(1, 5))
// @highlight
miSprite.ay = 500
```

## {Paso 6}

El sprite solo debe saltar cuando esté en el suelo. Arrastra una condición ``||logic:si entonces||`` a ``||controller:cuando botón A presionado||``. Cambia `true` por ``||scene:miSprite choca con la pared||`` y cambia el lado ``left`` por ``bottom``. Ahora arrastra el bloque ``||sprites:vy (velocidad y)||`` que añadiste antes dentro de la condición ``||logic:si entonces||``.

```blocks
let miSprite: Sprite = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (miSprite.isHittingTile(CollisionDirection.Bottom)) {
        miSprite.vy = -200
    }
})
```

## {Paso 7}

Ahora queremos que vengan barriles con velocidades aleatorias. Salen desde el borde derecho de la pantalla y van hacia el personaje. Arrastra ``||game:al actualizar el juego cada||`` al editor y pon el tiempo en `2000` milisegundos. Mete dentro ``||sprites:proyectil desde el lado||`` y dibuja el barril.

![Dibujar un barril en el editor de imágenes](/static/lessons/barrel-dodger/draw-barrel.gif)

```blocks
game.onUpdateInterval(2000, function () {
    let proyectil = sprites.createProjectileFromSide(img`
    . e e e e e e .
    e e e e e e e e
    1 1 1 1 1 1 1 1
    e e e e e e e e
    e e e e e e e e
    1 1 1 1 1 1 1 1
    e e e e e e e e
    . e e e e e e .
`, 100, 50)
})
```

## {Paso 8}

Arrastra un bloque ``||math:escoger al azar||`` al hueco de ``vx`` y pon el rango de ``-100`` a ``-80``. Pon también la velocidad ``vy`` del proyectil en ``0``.

```blocks
game.onUpdateInterval(2000, function () {
    // @highlight
    let proyectil = sprites.createProjectileFromSide(img`
    . e e e e e e .
    e e e e e e e e
    1 1 1 1 1 1 1 1
    e e e e e e e e
    e e e e e e e e
    1 1 1 1 1 1 1 1
    e e e e e e e e
    . e e e e e e .
`, randint(-100, -80), 0)
})
```

## {Paso 9}

Busca ``||scene:colocar miSprite encima de mapa de teselas col fila||`` y arrástralo a ``||game:al actualizar el juego cada||``, detrás de ``||variables(sprites):fijar proyectil a||``.
Pon ``||scene:col||`` en 9 y ``||scene:fila||`` en 5. Es la tesela del borde derecho de la pantalla, justo encima de la pared.
Cambia ``||variables(noclick):miSprite||`` por ``||variables(noclick):proyectil||`` para que el bloque use el sprite que acabas de crear.

```blocks
game.onUpdateInterval(2000, function () {
    let  proyectil = sprites.createProjectileFromSide(img`
        . e e e e e e .
        e e e e e e e e
        1 1 1 1 1 1 1 1
        e e e e e e e e
        e e e e e e e e
        1 1 1 1 1 1 1 1
        e e e e e e e e
        . e e e e e e .
    `, randint(-100, -80), 0)
    // @highlight
    tiles.placeOnTile(proyectil, tiles.getTileLocation(9, 5))
})
```

## {Paso 10}

Cada vez que salga un barril, la puntuación debe subir. Coge ``||info:cambiar puntaje por||`` y ponlo en ``||game:al actualizar el juego cada||``.

```blocks
game.onUpdateInterval(2000, function () {
    let proyectil = sprites.createProjectileFromSide(img`
        . e e e e e e .
        e e e e e e e e
        1 1 1 1 1 1 1 1
        e e e e e e e e
        e e e e e e e e
        1 1 1 1 1 1 1 1
        e e e e e e e e
        . e e e e e e .
    `, randint(-100, -80), 0)
    tiles.placeOnTile(proyectil, tiles.getTileLocation(9, 5))
    // @highlight
    info.changeScoreBy(1)
})
```

## {Paso 11}

En el último paso, el juego debe terminar cuando un barril toque al personaje. Arrastra ``||sprites:cuando sprite se superpone||`` al editor. Cambia el tipo de ``otroSprite`` a ``Projectile``. Pon dentro un bloque ``||game:fin del juego||`` para terminar el juego.

```blocks
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    game.gameOver(false)
})
```

## {Final}

¡Genial! Enhorabuena, ¡has creado el juego Esquiva los barriles!
