# height (propiedad)

Obtén el alto del objeto en píxeles.

## Obtener

Obtén el alto en píxeles del objeto.

```block
let miSprite: Sprite = null

let yPixels = miSprite.height
```

```typescript-ignore
let yPixels = miSprite.height
```

### Devuelve

* un [número](/types/number) que indica el alto actual del objeto en píxeles.

## Tamaños de los objetos

El tamaño del objeto es igual al tamaño de su imagen. El tamaño del objeto solo cambia si cambia su imagen. El alto del objeto también es igual a la diferencia entre su borde inferior y su borde superior.

```block
let miSprite: Sprite = null

let height = miSprite.bottom - miSprite.top
```

## Ejemplo #example

Crea una imagen de `16` píxeles de ancho. Crea un objeto con esta imagen. Haz que el objeto diga lo alto que es.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let blockImage = image.create(16, 16)
blockImage.fill(4)
let miSprite: Sprite = null
miSprite = sprites.create(blockImage, SpriteKind.Example)
miSprite.say("I'm " + miSprite.height + " pixels high") 
```

## Véase también #seealso

[width](/reference/sprites/sprite/width),
[top](/reference/sprites/sprite/top),
[bottom](/reference/sprites/sprite/bottom)
