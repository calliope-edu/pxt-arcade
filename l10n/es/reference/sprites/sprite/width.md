# width (propiedad)

Obtén el ancho del objeto en píxeles.

## Obtener

Obtén el ancho del objeto en píxeles.

```block
let miSprite: Sprite = null

let xPixels = miSprite.width
```

```typescript-ignore
let xPixels = miSprite.width
```

### Devuelve

* un [número](/types/number) que es el ancho actual del objeto en píxeles.

## Tamaño de los objetos

El tamaño del objeto es el mismo que el de la imagen que contiene. El tamaño del objeto solo cambia cuando cambia su imagen. El ancho del objeto también es igual a la diferencia entre el lado izquierdo y el derecho.

```block
let miSprite: Sprite = null

let width = miSprite.right - miSprite.left
```

## Ejemplo #example

Crea una imagen de `16` píxeles de ancho. Crea un objeto con esa imagen. Haz que el objeto diga cuánto mide de ancho.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let blockImage = image.create(16, 16)
blockImage.fill(4)
let miSprite: Sprite = null
miSprite = sprites.create(blockImage, SpriteKind.Example)
miSprite.say("I'm " + miSprite.width + " pixels wide") 
```

## Véase también #seealso

[altura](/reference/sprites/sprite/height),
[izquierda](/reference/sprites/sprite/left),
[derecha](/reference/sprites/sprite/right)
