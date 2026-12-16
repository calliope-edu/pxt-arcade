# scale (propiedad)

Obtén o fija el factor de escala del ancho y el alto de un objeto.

## Obtener

Obtén la escala del objeto.

```block
let miSprite: Sprite = null

let xScale = miSprite.scale
```

```typescript-ignorelet
xScale = miSprite.scale
```

### Devuelve

* un [número](/types/number) que indica la escala actual del objeto.

## Fijar

Fija la escala del objeto.

```block
let miSprite: Sprite = null

miSprite.scale = 2
```

```typescript-ignore
miSprite.scale = 2
```

### Parámetros

* **value**: el nuevo factor de escala para el tamaño del objeto.

## Ejemplos #example

### Agrandar y encoger #ex1

Cambia la escala del tamaño de un objeto en `1` cada segundo. Agrándalo mientras sea pequeño y encógelo cuando sea grande.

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
    if (miSprite.scale == 1) {
        expand = 1
    } else if (miSprite.scale == 6) {
        expand = -1
    }
    miSprite.scale += expand
})
```

## Véase también #seealso

[sx](/reference/sprites/sprite/sx),
[sy](/reference/sprites/sprite/sy)
