# al crear

Ejecuta código cuando se crea un objeto.

```sig
sprites.onCreated(0, function (sprite) {

})
```

Los objetos se crean con las funciones [crear](/reference/sprites/sprite/destroy) y [crear proyectil](/reference/sprites/create-projectile). Puedes reaccionar al evento de creación de un objeto y ejecutar código.

Los objetos tienen tres tipos: ``player``, ``food``, ``coin``. Con el parámetro de objeto ``sprite`` puedes seguir la creación de cada objeto de un tipo determinado.

```blocks
sprites.onCreated(SpriteKind.Player, function (sprite) {
    sprite.say("Hello, I'm new here")
})
let smiley = sprites.create(img`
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
    `, SpriteKind.Player)
```

## Parámetros

* **type**: el tipo de objeto para el que se espera un evento de creación. Son ``player``, ``food`` y ``coin``.
* **sprite**: el [objeto](/types/sprite) para el que se espera un evento de creación. Usa ``sprite`` para un evento en todos los objetos de un **type** determinado.
* **handler**: el código que se ejecuta cuando se crea el objeto.

## Ejemplo #example

Crea un objeto ``player`` como "observador" de la creación y destrucción de un objeto ``food``. Haz que el observador diga algo cuando se crea la comida y cuando se destruye.

```blocks
sprites.onDestroyed(SpriteKind.Food, function (sprite) {
    viewer.say("food's gone!!", 1000)
})
sprites.onCreated(SpriteKind.Food, function (sprite) {
    viewer.say("I see food!", 1000)
})
let viewer: Sprite = null
let playerBlock = image.create(16, 16)
playerBlock.fill(7)
viewer = sprites.create(playerBlock, SpriteKind.Player)
viewer.setPosition(8, 32)
let foodBlock = image.create(32, 32)
foodBlock.fill(8)
pause(1000)
let snack = sprites.create(foodBlock, SpriteKind.Food)
snack.say("new food here")
pause(2000)
snack.destroy()
```

## Véase también #seeaslo

[al destruir](/reference/sprites/on-destroyed),
[crear](/reference/sprites/sprite/destroy),
[crear proyectil](/reference/sprites/create-projectile)
