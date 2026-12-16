# sx (propiedad)

Lee o fija el factor de escala del ancho de un objeto.

## Leer

Lee la escala del ancho del objeto.

```block
let miSprite: Sprite = null

let xScale = miSprite.sx
```

```typescript-ignorelet
xScale = miSprite.sx
```

### Devuelve

* un [número](/types/number) que es la escala actual del ancho del objeto.

## Fijar

Fija la escala del ancho del objeto.

```block
let miSprite: Sprite = null

miSprite.sx = 2
```

```typescript-ignore
miSprite.sx = 2
```

### Parámetros

* **value**: el nuevo factor de escala del ancho del objeto.

## Ejemplos #example

### Estirar y encoger el ancho #ex1

Aumenta en `1` la escala del ancho de un objeto cada segundo. Estíralo mientras es pequeño y encógelo cuando es grande.

```blocks
let expand = 0
let miSprite = sprites.create(img`
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    `, SpriteKind.Player)
game.onUpdateInterval(1000, function () {
    if (miSprite.sx == 1) {
        expand = 1
    } else if (miSprite.sx == 6) {
        expand = -1
    }
    miSprite.sx += expand
})
```

## Véase también #seealso

[sy](/reference/sprites/sprite/sy),
[escala](/reference/sprites/sprite/scale)
