# bottom (propiedad)

Obtén o fija la posición inferior del objeto en la pantalla.

## Obtener

Obtén la posición inferior del objeto.

```block
let miSprite: Sprite = null

let bottomPosition = miSprite.bottom
```

```typescript-ignore
let bottomPosition = miSprite.bottom
```

### Devuelve

* un [número](/types/number) que es la posición inferior actual del objeto en la pantalla.

## Fijar

```block
let miSprite: Sprite = null

miSprite.bottom = 0
```

```typescript-ignore
miSprite.bottom = 0
```

### Parámetros

* **value**: la nueva posición inferior del objeto en la pantalla.

## Posiciones de los objetos

La imagen del objeto forma un rectángulo con un número determinado de filas de píxeles. El borde inferior (**bottom**) del objeto es la posición vertical de la última fila de píxeles del objeto en la pantalla. El borde inferior puede tener un valor mayor que el alto de la pantalla. También puede tener un valor menor que el borde superior de la pantalla (arriba es `0`, y en ese caso el valor del borde inferior del objeto es negativo). Cuando pasa esto, el objeto no se ve en la pantalla, o solo se ve una parte.

## Ejemplos #example

### De lado a lado #ex1

Mueve un objeto al borde superior de la pantalla. Espera 2 segundos y luego muévelo al borde inferior.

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
    miSprite.top = 0
    pause(2000)
    miSprite.bottom = scene.screenHeight()
    pause(2000)
})
```

### Quedarse dentro de los límites #ex2

Envía un objeto desde el borde inferior de la pantalla hacia arriba. Comprueba en un bucle ``||game:al actualizar el juego||`` si el objeto ha tocado el borde superior de la pantalla. Si es así, devuelve el objeto al borde inferior de la pantalla.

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
miSprite.bottom = scene.screenHeight()
miSprite.vy = -40
game.onUpdateInterval(500, function () {
    if (miSprite.bottom < 0) {
        miSprite.bottom = scene.screenHeight()
        miSprite.say("Reset!", 500)
    }
})
```

## Véase también #seealso

[left](/reference/sprites/sprite/left),
[right](/reference/sprites/sprite/right),
[top](/reference/sprites/sprite/top),
[x](/reference/sprites/sprite/x),
[y](/reference/sprites/sprite/y)
