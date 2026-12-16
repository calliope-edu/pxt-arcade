# right (propiedad)

Obtén o fija la posición derecha del objeto en la pantalla.

## Obtener

Obtén la posición derecha del objeto.

```block
let miSprite: Sprite = null

let rightPosition = miSprite.right
```

```typescript-ignore
let rightPosition = miSprite.right
```

### Devuelve

* un [número](/types/number) que es la posición derecha actual del objeto en la pantalla.

## Fijar

```block
let miSprite: Sprite = null

miSprite.right = 0
```

```typescript-ignore
miSprite.right = 0
```

### Parámetros

* **value**: la nueva posición derecha del objeto en la pantalla.

## Posiciones de los objetos

La imagen del objeto forma un rectángulo con un número determinado de columnas de píxeles. **right** es la posición horizontal de la última columna de píxeles del objeto en la pantalla. El borde derecho del objeto puede tener un valor mayor que el ancho de la pantalla. También puede tener un valor menor que el borde izquierdo de la pantalla (el borde izquierdo de la pantalla es `0`, y en ese caso el valor del borde derecho del objeto es negativo). Entonces el objeto no se ve en la pantalla, o solo se ve una parte.

## Ejemplos #example

### De lado a lado #ex1

Mueve un objeto al borde izquierdo de la pantalla. Espera 2 segundos y luego muévelo al borde derecho.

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
    miSprite.left = 0
    pause(2000)
    miSprite.right = scene.screenWidth()
    pause(2000)
})
```

### Quedarse en la pantalla #ex2

Haz que un objeto se mueva desde el borde izquierdo de la pantalla hacia la derecha. Comprueba en un bucle ``||game:al actualizar el juego||`` si el objeto ha tocado el borde derecho de la pantalla. Si es así, devuelve el objeto al borde izquierdo de la pantalla.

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
miSprite.left = 0
miSprite.vx = 40
game.onUpdateInterval(500, function () {
    if (miSprite.right > scene.screenWidth()) {
        miSprite.left = 0
        miSprite.say("Reset!", 500)
    }
})
```

## Véase también #seealso

[left](/reference/sprites/sprite/left),
[top](/reference/sprites/sprite/top),
[bottom](/reference/sprites/sprite/bottom),
[x](/reference/sprites/sprite/x),
[y](/reference/sprites/sprite/y)
