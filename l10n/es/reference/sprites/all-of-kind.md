# todos los de tipo

Obtén todos los sprites de un tipo concreto.

```sig
sprites.allOfKind(SpriteKind.Player)
```

Puedes obtener un arreglo con los sprites actuales de un tipo concreto. Por ejemplo, si quieres saber dónde están todos los sprites `Enemy` de tu juego, puedes obtener un arreglo con ellos y comprobar su posición.

## Parámetros

* **kind**: el tipo de los sprites de los que quieres un arreglo, por ejemplo `Player` o `Enemy`.

## Ejemplo #example

Pon un personaje en el centro de la pantalla. Haz que aparezcan muchas manchas en posiciones al azar. Si hay manchas demasiado cerca del personaje, deben destruirse en cuanto se pulse el botón `A`.

```blocks
namespace SpriteKind {
    export const Blob = SpriteKind.create()
}
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    for (let icky of sprites.allOfKind(SpriteKind.Blob)) {
        x2 = (icky.x - miSprite.x) ** 2
        y2 = (icky.y - miSprite.y) ** 2
        if (Math.sqrt(x2 + y2) < miSprite.width * 2) {
            sprites.destroy(icky, effects.disintegrate, 500)
        }
    }
})
let y2 = 0
let x2 = 0
let blob: Sprite = null
let miSprite: Sprite = null
miSprite = sprites.create(img`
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
for (let index = 0; index < 40; index++) {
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
    blob.setPosition(randint(0, scene.screenWidth()), randint(0, scene.screenHeight()))
}
```

## Véase también #seealso

[destruir todos los sprites de tipo](/reference/sprites/sprite/destroy-all-sprites-of-kind)
