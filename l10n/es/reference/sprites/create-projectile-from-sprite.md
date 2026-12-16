# Crear proyectil desde objeto

Crea un nuevo objeto en movimiento que empieza en el centro de otro objeto.

```sig
sprites.createProjectileFromSprite(img`.`, null, 50, 50)
```

Un proyectil es un objeto en movimiento que se aleja del lugar donde se creó. Se mueve con las velocidades (`vx` y `vy`) que tú fijas para la dirección horizontal y la vertical.

El objeto proyectil empieza en el centro de un `sprite` que tú eliges. Las velocidades `vx` y `vy` tienen valores positivos o negativos que determinan en qué dirección se mueve el proyectil.

El proyectil tiene muchas de las propiedades de un objeto que no se mueve. Puede superponerse con otros objetos y también chocar con teselas y superponerse con ellas.

Los proyectiles se destruyen cuando salen de la pantalla.

## Parámetros

* **img**: una [imagen](/types/image) para el objeto proyectil.
* **sprite**: el [objeto](/types/sprite) desde el que sale el proyectil.
* **vx**: la velocidad a la que se mueve el objeto en dirección horizontal.
* **vy**: la velocidad a la que se mueve el objeto en dirección vertical.

## Devuelve

* un nuevo [objeto](/types/sprite) proyectil que se mueve con las velocidades fijadas.

## Ejemplos #example

### Disparar proyectiles desde la caja #ex1

Crea un objeto con forma de caja. Dispara proyectiles desde el centro de la caja en direcciones al azar.

```blocks
let proyectil: Sprite = null
let miSprite = sprites.create(img`
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 . . . . . . . . . . . . . . 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    `, SpriteKind.Player)
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSprite(img`
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . 8 8 8 8 . . . . . . 
        . . . . . 8 8 8 8 8 8 . . . . . 
        . . . . . 8 8 a a 8 8 . . . . . 
        . . . . . 8 8 a a 8 8 . . . . . 
        . . . . . 8 8 8 8 8 8 . . . . . 
        . . . . . . 8 8 8 8 . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        `, miSprite, randint(-50, 50), randint(-50, 50))
})
```

### Lanzador de fotones #ex2

Dispara fotones desde una nave espacial cuando se pulsa el botón ``B``.

```blocks
let photon: Sprite = null
let target = sprites.create(img`
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    e e e e e e e . . . . . . . . . 
    `, SpriteKind.Enemy)
let ship = sprites.create(img`
    .....bbbbbbbbbb...........
    bbbbbbddddddddbbbb........
    bbdddddddddddddddbbbb.....
    .bdddddffffffdddddddbbbb..
    .bdddddddddddddddffddddbb.
    .bbddddddddddddddffdddddbb
    ..bdddfffffffffddddddddbb.
    ..bddddddddddddddddbbbbb..
    .bbdddddddddddddbbbb......
    .bddddddddddbbbb..........
    bbddbbbbbdbbb.............
    bbbbb...bbb...............
    `, SpriteKind.Player)
ship.x = 20
target.x = scene.screenWidth() - 10
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    photon = sprites.createProjectileFromSprite(img`
        . . . . . . 1 1 1 . . 
        . . . 1 1 1 1 1 1 1 . 
        1 1 1 1 1 1 1 1 1 1 1 
        . . . 1 1 1 1 1 1 1 . 
        . . . . . . 1 1 1 . . 
        `, ship, 150, 0)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite, otroSprite) {
    sprite.startEffect(effects.disintegrate, 100)
})
```

## Véase también #seealso

[crear](/reference/sprites/create), [crear proyectil desde el lado](/reference/sprites/create-projectile-from-side)
