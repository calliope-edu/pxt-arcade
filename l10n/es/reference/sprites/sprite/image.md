# image (propiedad)

Obtén la imagen actual del objeto.

```block
let miSprite: Sprite = null

let currentImage = miSprite.image
```

```typescript-ignore
let currentImage = miSprite.image
```

La imagen de un objeto se fija al crear el objeto o cuando se pone otra imagen con [setImage](/reference/sprites/sprite/set-image).

### Devuelve

* la [imagen](/types/image) que está fijada ahora para el objeto.

## Ejemplo #example

Crea un objeto con una casilla de verificación que tiene un borde verde. Copia la imagen de la casilla y cambia el color del borde. Muestra un objeto nuevo con la copia de la casilla.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let sprite1 = sprites.create(img`
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
7 . . . . . . . . . . . . . . 7 
7 . 2 . . . . . . . . . . 2 . 7 
7 . . 2 . . . . . . . . 2 . . 7 
7 . . . 2 . . . . . . 2 . . . 7 
7 . . . . 2 . . . . 2 . . . . 7 
7 . . . . . 2 . . 2 . . . . . 7 
7 . . . . . . 2 2 . . . . . . 7 
7 . . . . . . 2 2 . . . . . . 7 
7 . . . . . 2 . . 2 . . . . . 7 
7 . . . . 2 . . . . 2 . . . . 7 
7 . . . 2 . . . . . . 2 . . . 7 
7 . . 2 . . . . . . . . 2 . . 7 
7 . 2 . . . . . . . . . . 2 . 7 
7 . . . . . . . . . . . . . . 7 
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
`, SpriteKind.Example)
sprite1.y = 40
let imgInside = sprite1.image
let imgCopy = imgInside.clone()
imgCopy.drawRect(0, 0, sprite1.width, sprite1.height, 11)
let sprite2 = sprites.create(imgCopy, 0)
sprite2.y = 80
```

## Véase también #seealso

[fijar imagen](/reference/sprites/sprite/set-image)
