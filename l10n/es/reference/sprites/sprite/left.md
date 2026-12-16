# left (propiedad)

Obtén o fija la posición izquierda del objeto en la pantalla.

## Obtener

Obtén la posición izquierda del objeto.

```block
let miSprite: Sprite = null

let leftPosition = miSprite.left
```

```typescript-ignore
let leftPosition = miSprite.left
```

### Devuelve

* un [número](/types/number) que es la posición izquierda actual del objeto en la pantalla.

## Fijar

Fija la posición izquierda del objeto.

```block
let miSprite: Sprite = null

miSprite.left = 0
```

```typescript-ignore
miSprite.left = 0
```

### Parámetros

* **value**: la nueva posición izquierda del objeto en la pantalla.

## Posiciones de los objetos

La imagen del objeto forma un rectángulo con un número determinado de columnas de píxeles. **left** es la posición horizontal de la primera columna de píxeles del objeto en la pantalla. El borde izquierdo del objeto puede tener un valor mayor que el ancho de la pantalla. También puede tener un valor menor que el borde izquierdo de la pantalla (el borde izquierdo de la pantalla es `0`, y en ese caso el valor del borde izquierdo del objeto es negativo). Entonces el objeto no se ve en la pantalla, o solo se ve una parte.

## Ejemplos #example

### De lado a lado #ex1

Mueve un objeto al borde derecho de la pantalla. Espera 2 segundos y luego muévelo al borde izquierdo.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let miSprite = sprites.create(img`
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
7 7 2 2 2 2 2 2 2 2 2 2 2 2 7 7 
7 5 7 2 2 2 2 2 2 2 2 2 2 7 4 7 
7 5 5 7 2 2 2 2 2 2 2 2 7 4 4 7 
7 5 5 5 7 2 2 2 2 2 2 7 4 4 4 7 
7 5 5 5 5 7 2 2 2 2 7 4 4 4 4 7 
7 5 5 5 5 5 7 2 2 7 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 7 8 8 7 4 4 4 4 4 7 
7 5 5 5 5 7 8 8 8 8 7 4 4 4 4 7 
7 5 5 5 7 8 8 8 8 8 8 7 4 4 4 7 
7 5 5 7 8 8 8 8 8 8 8 8 7 4 4 7 
7 5 7 8 8 8 8 8 8 8 8 8 8 7 4 7 
7 7 8 8 8 8 8 8 8 8 8 8 8 8 7 7 
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
`, SpriteKind.Example)
forever(function () {
    miSprite.right = scene.screenWidth()
    pause(2000)
    miSprite.left = 0
    pause(2000)
})
```

### Quedarse en la pantalla #ex2

Haz que un objeto se mueva desde el borde derecho de la pantalla hacia la izquierda. Comprueba en un bucle ``||game:al actualizar el juego||`` si el objeto ha tocado el borde izquierdo de la pantalla. Si es así, devuelve el objeto al borde derecho de la pantalla.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let miSprite = sprites.create(img`
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
7 7 2 2 2 2 2 2 2 2 2 2 2 2 7 7 
7 5 7 2 2 2 2 2 2 2 2 2 2 7 4 7 
7 5 5 7 2 2 2 2 2 2 2 2 7 4 4 7 
7 5 5 5 7 2 2 2 2 2 2 7 4 4 4 7 
7 5 5 5 5 7 2 2 2 2 7 4 4 4 4 7 
7 5 5 5 5 5 7 2 2 7 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 5 7 7 4 4 4 4 4 4 7 
7 5 5 5 5 5 7 8 8 7 4 4 4 4 4 7 
7 5 5 5 5 7 8 8 8 8 7 4 4 4 4 7 
7 5 5 5 7 8 8 8 8 8 8 7 4 4 4 7 
7 5 5 7 8 8 8 8 8 8 8 8 7 4 4 7 
7 5 7 8 8 8 8 8 8 8 8 8 8 7 4 7 
7 7 8 8 8 8 8 8 8 8 8 8 8 8 7 7 
7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 
`, SpriteKind.Example)
miSprite.right = scene.screenWidth()
miSprite.vx = -40
game.onUpdateInterval(500, function () {
    if (miSprite.left < 0) {
        miSprite.right = scene.screenWidth()
        miSprite.say("Reset!", 500)
    }
})

```

## Véase también #seealso

[right](/reference/sprites/sprite/right),
[top](/reference/sprites/sprite/top),
[bottom](/reference/sprites/sprite/bottom),
[x](/reference/sprites/sprite/x),
[y](/reference/sprites/sprite/y)
