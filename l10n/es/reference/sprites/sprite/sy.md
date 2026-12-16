# sy (propiedad)

Lee o fija el factor de escala de la altura de un objeto.

## Leer

Lee la escala de la altura del objeto.

```block
let miSprite: Sprite = null

let xScale = miSprite.sy
```

```typescript-ignorelet
xScale = miSprite.sy
```

### Devuelve

* un [número](/types/number) que es la escala actual de la altura del objeto.

## Fijar

Fija la escala de la altura del objeto.

```block
let miSprite: Sprite = null

miSprite.sy = 2
```

```typescript-ignore
miSprite.sy = 2
```

### Parámetros

* **value**: el nuevo factor de escala de la altura del objeto.

## Ejemplos #example

### Estirar y encoger la altura #ex1

Aumenta en `1` la escala de la altura de un objeto cada segundo. Estíralo mientras es pequeño y encógelo cuando es grande.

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
    if (miSprite.sy == 1) {
        expand = 1
    } else if (miSprite.sy == 6) {
        expand = -1
    }
    miSprite.sy += expand
})
```

## Véase también #seealso

[sx](/reference/sprites/sprite/sx),
[escala](/reference/sprites/sprite/scale)
