# Crear proyectil

Crea un nuevo objeto en movimiento a partir de una imagen de píxeles.

```sig
sprites.createProjectile(img``, 0, 0, 0)
```

Un proyectil es un objeto que se aleja del lugar donde se creó. Se mueve con una velocidad que tú fijas para la dirección horizontal y la vertical. El objeto empieza en la coordenada de pantalla (0, 0), a no ser que lo hagas salir de otro objeto. En ese caso, el proyectil empieza en el centro del objeto que indiques como origen.

El proyectil tiene todas las propiedades de un objeto que no se mueve. Puede superponerse con otros objetos y chocar con teselas.

Los proyectiles se destruyen cuando salen de la pantalla.

## Parámetros

* **img**: una [imagen](/types/image) para la que se crea un objeto.
* **vx**: la velocidad a la que se mueve el objeto en dirección horizontal.
* **vy**: la velocidad a la que se mueve el objeto en dirección vertical.
* **kind**: el tipo de objeto que se crea: ``Player``, ``Enemy``, etc.
* **sprite**: un [objeto](/types/sprite) opcional desde el que se dispara.

## Devuelve

* un nuevo [objeto](/types/sprite) del juego que se mueve a una velocidad fijada.

## Ejemplos #example

### Sprint de la carita sonriente #ex1

Envía un objeto con una carita sonriente de una esquina de la pantalla a la otra.

```blocks
let smiley: Sprite = null
let xSpeed = 50
let ySpeed = xSpeed * scene.screenHeight() / scene.screenWidth()
smiley = sprites.createProjectile(img`
. . . . . f f f f f f f . . . . 
. . . f f e e e e e e e f . . . 
. . f e e e e e e e e e e f . . 
. f e e e e e e e e e e e e f . 
f e e e e f f e e e f f e e e f 
f e e e e f f e e e f f e e e f 
f e e e e e e e e e e e e e e f 
f e e e e e e e e e e e e e e f 
f e e e e e e e f e e e e e e f 
f e e e e e e e e e e e e e e f 
f e e e e f e e e e e f e e e f 
f e e e e e f f f f f e e e e f 
. f e e e e e e e e e e e e f . 
. . f e e e e e e e e e e f . . 
. . . f f e e e e e e e f . . . 
. . . . . f f f f f f f . . . . 
`, xSpeed, ySpeed, SpriteKind.Player)
```

### Lanzador de fotones

Dispara fotones desde una nave espacial cuando se pulsa el botón ``B``.

```blocks
namespace SpriteKind {
    export const Photon = SpriteKind.create()
}
let photon: Sprite = null

let ship = sprites.create(img`
. . . . . b b b b b b b b b b . . . . . . . . . . .
b b b b b b d d d d d d d d b b b b . . . . . . . .
b b d d d d d d d d d d d d d d d b b b b . . . . .
. b d d d d d f f f f f f d d d d d d d b b b b . .
. b d d d d d d d d d d d d d d d f f d d d d b b .
. b b d d d d d d d d d d d d d d f f d d d d d b b
. . b d d d f f f f f f f f f d d d d d d d d b b .
. . b d d d d d d d d d d d d d d d d b b b b b . .
. b b d d d d d d d d d d d d d b b b b . . . . . .
. b d d d d d d d d d d b b b b . . . . . . . . . .
b b d d b b b b b d b b b . . . . . . . . . . . . .
b b b b b . . . b b b . . . . . . . . . . . . . . .
`, SpriteKind.Player)
ship.x = 20
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    photon = sprites.createProjectile(img`
. . . . . . 1 1 1 . .
. . . 1 1 1 1 1 1 1 .
1 1 1 1 1 1 1 1 1 1 1
. . . 1 1 1 1 1 1 1 .
. . . . . . 1 1 1 . .
`, 150, 0, SpriteKind.Photon, ship)
})
```

## Véase también #seealso

[crear](/reference/sprites/create)
