# z (propiedad)

Obtén o fija el nivel de profundidad (orden Z) de un objeto en la pantalla.

## Obtener

Obtén el nivel de profundidad del objeto.

```block
let miSprite: Sprite = null

let depth = miSprite.z
```

### Devuelve

* un [número](/types/number) que es la profundidad actual del objeto en la pantalla.

## Fijar

```block
let miSprite: Sprite = null

miSprite.z = 0
```

### Parámetros

* **value**: la nueva profundidad del objeto en la pantalla.

## Profundidad de los objetos

La imagen de un objeto es un rectángulo de dos dimensiones. Puedes asignar a un objeto un nivel de profundidad para que aparezca por encima o por debajo de objetos que están en otros niveles. Así los objetos tienen una tercera dimensión, aunque no sean cuerpos sólidos de verdad. El nivel de profundidad se llama _orden Z_, por la tercera dimensión **z**.

Los objetos tienen una profundidad de `0` al crearse. En objetos del mismo nivel de profundidad, la superposición de sus píxeles depende de cuándo se crearon. Los objetos creados más tarde tapan a los creados antes en el mismo nivel. Para controlar la superposición, puedes asignar los objetos a distintos niveles del orden Z. Los objetos con un valor **z** más alto tapan a los objetos con un valor **z** más bajo.

## Ejemplos #example

### Pasar por encima y por debajo #ex1

Crea dos objetos de bloque, uno verde y otro naranja. Haz que el objeto naranja pase sobre el verde. Cada vez que el objeto naranja pasa junto al verde, cambia su orden Z, de modo que pasa o bien por debajo o bien por encima.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let greenBlock = image.create(32, 48)
greenBlock.fill(7)
let orangeBlock = image.create(48, 16)
orangeBlock.fill(4)
let greenSprite = sprites.create(greenBlock, SpriteKind.Example)
let orangeSprite = sprites.create(orangeBlock, SpriteKind.Example)
greenSprite.z = 0
orangeSprite.left = 0
orangeSprite.z = 1
orangeSprite.vx = 40

game.onUpdateInterval(500, function () {
    if (orangeSprite.x < 0 || orangeSprite.x > scene.screenWidth()) {
        orangeSprite.vx = orangeSprite.vx * -1
        if (orangeSprite.z < 0) {
            orangeSprite.z = 1
            greenSprite.say("over")
        } else {
            orangeSprite.z = -1
            greenSprite.say("under")
        }
    }
})
```

### Cuadrados superpuestos #ex2

Usa un arreglo para guardar una fila de objetos de bloque superpuestos de distintos colores. Da a cada objeto un valor **Z** que sea uno más que el del objeto anterior. Cuando se pulse un botón, invierte el orden Z de los objetos para que se superpongan en la dirección contraria.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let colorBlocks: Sprite[] = []
let blockImg: Image = null
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    for (let i = 0; i <= 8 - 1; i++) {
        colorBlocks[i].z = colorBlocks[i].z * -1
    }
})
for (let j = 0; j <= 8 - 1; j++) {
    blockImg = image.create(32, 32)
    blockImg.fill(j + 2)
    blockImg.drawRect(0, 0, 32, 32, 1)
    colorBlocks[j] = sprites.create(blockImg, 0)
    colorBlocks[j].left = j * 16 + 8
    colorBlocks[j].top = j * 10 + 8
    colorBlocks[j].z = j
}
```

## Véase también #seealso

[x](/reference/sprites/sprite/x),
[y](/reference/sprites/sprite/y)