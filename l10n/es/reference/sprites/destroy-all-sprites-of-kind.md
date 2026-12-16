# destruir todos los objetos del tipo

Destruye todos los objetos de un tipo determinado.

```sig
sprites.destroyAllSpritesOfKind(SpriteKind.Enemy)
```

Puedes destruir todos los objetos actuales de un tipo determinado. Por ejemplo, puedes hacer explotar todos los objetos `Enemy` de tu juego destruyéndolos con un efecto de partículas de desintegración.

## Parámetros

* **kind**: el tipo de los objetos que quieres destruir, por ejemplo `Player` o `Enemy`.
* **effect**: un efecto de partículas que se muestra cuando se destruye un objeto.
* **duration**: el tiempo en milisegundos que se muestra el **effect**.

## Ejemplo #example

Crea un juego en el que tu jugador tenga que evitar tocar los objetos `Blob` para seguir con vida. Envía los blobs desde el lado derecho de la pantalla con velocidades al azar. Dale a tu jugador un superpoder con el que pueda eliminar todos los blobs actuales pulsando el botón `A`.

```blocks
namespace SpriteKind {
    export const Blob = SpriteKind.create()
}
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    sprites.destroyAllSpritesOfKind(SpriteKind.Blob, effects.disintegrate, 100)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Blob, function (sprite, otroSprite) {
    info.changeLifeBy(-1)
})
let blob: Sprite = null
info.setLife(3)
let miSprite = sprites.create(img`
    . . . . . f f f f . . . . . 
    . . . f f 5 5 5 5 f f . . . 
    . . f 5 5 5 5 5 5 5 5 f . . 
    . f 5 5 5 5 5 5 5 5 5 5 f . 
    . f 5 5 5 d b b d 5 5 5 f . 
    f 5 5 5 b 4 4 4 4 b 5 5 5 f 
    f 5 5 c c 4 4 4 4 c c 5 5 f 
    f b b f b f 4 4 f b f b b f 
    f b b 4 1 f d d f 1 4 b b f 
    . f b f d d d d d d f b f . 
    . f e f e 4 4 4 4 e f e f . 
    . e 4 f 6 9 9 9 9 6 f 4 e . 
    . 4 d c 9 9 9 9 9 9 c d 4 . 
    . 4 f b 3 b 3 b 3 b b f 4 . 
    . . f f 3 b 3 b 3 3 f f . . 
    . . . . f f b b f f . . . . 
    `, SpriteKind.Player)
controller.moveSprite(miSprite)
miSprite.left = 10
game.onUpdateInterval(500, function () {
    blob = sprites.create(img`
        . 2 2 2 . 2 2 . 
        2 2 5 2 2 2 2 2 
        2 f 2 2 5 2 2 . 
        2 2 2 2 2 2 2 2 
        2 2 2 2 2 2 2 2 
        2 2 f 2 f 2 2 2 
        . 2 2 2 2 2 2 . 
        . 2 . 2 2 5 2 . 
        `, SpriteKind.Blob)
    blob.setFlag(SpriteFlag.AutoDestroy, true)
    blob.setPosition(scene.screenWidth(), randint(0, scene.screenHeight()))
    blob.vx = randint(-10, -50)
})
```

## Véase también #seealso

[iniciar efecto](/reference/sprites/sprite/start-effect),
[destruir](/reference/sprites/sprite/destroy),
[al destruir](/reference/sprites/on-destroyed),
