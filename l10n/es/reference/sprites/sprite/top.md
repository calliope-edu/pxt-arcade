# top (propiedad)

Obtén o fija la posición superior del objeto en la pantalla.

## Obtener

Obtén la posición superior del objeto.

```block
let miSprite: Sprite = null

let topPosition = miSprite.top
```

```typescript-ignore
let topPosition = miSprite.top
```

### Devuelve

* un [número](/types/number) que es la posición superior actual del objeto en la pantalla.

## Fijar

```block
let miSprite: Sprite = null

miSprite.top = 0
```

```typescript-ignore
miSprite.top = 0
```

### Parámetros

* **value**: la nueva posición superior del objeto en la pantalla.

## Posiciones de los objetos

La imagen del objeto forma un rectángulo con un número determinado de filas de píxeles. **top** (arriba) es la posición vertical en la pantalla de la primera fila de píxeles del objeto. El borde superior del objeto puede tener un valor mayor que la altura de la pantalla. También puede tener un valor menor que el borde superior de la pantalla (el borde superior de la pantalla es `0`, y en ese caso el valor de la parte de arriba del objeto es negativo). Cuando pasa eso, el objeto no se ve en la pantalla, o solo se ve una parte.

## Ejemplos #example

### De lado a lado #ex1

Mueve un objeto al borde inferior de la pantalla. Espera 2 segundos y luego muévelo al borde superior.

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
    miSprite.bottom = scene.screenHeight()
    pause(2000)
    miSprite.top = 0
    pause(2000)
})
```

### Quedarse dentro de los límites #ex2

Haz que un objeto suba desde el borde izquierdo de la pantalla. En un bucle ``||game:al actualizar el juego||``, comprueba si el objeto ha tocado el borde superior de la pantalla. Si es así, vuelve a poner el objeto en el borde izquierdo de la pantalla.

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
miSprite.top = 0
miSprite.vy = 40
game.onUpdateInterval(500, function () {
    if (miSprite.top > scene.screenHeight()) {
        miSprite.top = 0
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

