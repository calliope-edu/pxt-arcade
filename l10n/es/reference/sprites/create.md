# crear

Crea un sprite nuevo con una imagen de píxeles.

```sig
sprites.create(null)
```

Los sprites ofrecen todas las funciones para mover y animar imágenes. Tus sprites pueden detectar choques y superposiciones con otros objetos. Al principio, los sprites están en el centro de la pantalla y no se mueven. La posición y el movimiento de un sprite los fijas en tu código. Los sprites tienen un **tipo** (kind) para que se puedan reconocer como parte de un grupo o clase, por ejemplo ``Player`` y ``Enemy``.

## Parámetros

* **img**: una [imagen](/types/image) para la que se crea un sprite.
* **kind**: el tipo del sprite que se crea. Ya hay tipos de sprite predefinidos como ``Player``, ``Enemy``, ``Food``, etc. También puedes añadir tus propios tipos a los tipos `SpriteKind` ya definidos (espacio de nombres).

## Devuelve

* un [sprite](/types/sprite) del juego que contiene una imagen.


## Ejemplos #example

### Carita sonriente #ex1

Crea un sprite con una imagen de carita sonriente y muéstralo en la pantalla.

```blocks
let smiley: Sprite = null
smiley = sprites.create(img`
. . . . . 1 1 1 1 1 1 1 . . . . 
. . . 1 1 e e e e e e e 1 . . . 
. . 1 e e e e e e e e e e 1 . . 
. 1 e e e e e e e e e e e e 1 . 
1 e e e e 1 1 e e e 1 1 e e e 1 
1 e e e e 1 1 e e e 1 1 e e e 1 
1 e e e e e e e e e e e e e e 1 
1 e e e e e e e e e e e e e e 1 
1 e e e e e e e 1 e e e e e e 1 
1 e e e e e e e e e e e e e e 1 
1 e e e e 1 e e e e e 1 e e e 1 
1 e e e e e 1 1 1 1 1 e e e e 1 
. 1 e e e e e e e e e e e e 1 . 
. . 1 e e e e e e e e e e 1 . . 
. . . 1 1 e e e e e e e 1 . . . 
. . . . . 1 1 1 1 1 1 1 . . . . 
`, SpriteKind.Player)
```

### Conduce el coche #ex2

Fija el color de fondo del escenario y crea un sprite con la imagen de un coche. Haz que el coche cruce la pantalla hacia la derecha.

```blocks
let theCar: Sprite = null
scene.setBackgroundColor(3)
theCar = sprites.create(img`
. . . . . f f f f f f f f f f f f f f f f . . . . . . . . . . . 
. . . . f d d d d d d d d d d d d d d d d f . . . . . . . . . . 
. . . f d d d d f f f f f f d d f f f f f f f . . . . . . . . . 
. . . f d d d d f . . . . f d d f . . . . . f f . . . . . . . . 
. . . f d d d d f . . . . f d d f . . . . . . f . . . . . . . . 
. . f d d d d d f f . . . f d d f . . . f f f d f f f f f . . . 
. f d d d d d d d f f f f f d d f f f f d d d d d d d d f . . . 
. f d d d f f f d d d d d d d d d d d d d d f f f d d d f . . . 
. f d d f f f f f d d d d d d d d d d d d f f f f f d d f . . . 
. f f . f f f f f . f f f f f f f f f f . f f f f f . f f . . . 
. . . . f f f f f . . . . . . . . . . . . f f f f f . . . . . . 
. . . . . f f f . . . . . . . . . . . . . . f f f . . . . . . . 

`, SpriteKind.Player)
theCar.vx = 20
game.onUpdate(function () {
    if (theCar.x > scene.screenWidth() + 16) {
        theCar.x = -16
    }
})
```

## #seealso

[crear proyectil](/reference/sprites/create-projectile)
