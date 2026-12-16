# fy (propiedad)

Obtén o fija el rozamiento que frena el movimiento de un objeto en dirección vertical.

## Obtener

Obtén el rozamiento vertical del objeto.

```block
let miSprite: Sprite = null

let horzAccel = miSprite.fy
```

```typescript-ignorelet
horzAccel = miSprite.fy
```

### Devuelve

* un [número](/types/number) que es el rozamiento vertical actual del objeto.

## Fijar

Fija el rozamiento vertical del objeto.

```block
let miSprite: Sprite = null

miSprite.fy = 0
```

```typescript-ignore
miSprite.fy = 0
```

### Parámetros

* **value**: el nuevo rozamiento vertical que frena el movimiento del objeto, en píxeles por segundo por segundo.

## Rozamiento vertical de los objetos

El rozamiento es una fuerza que frena el movimiento de un objeto. Si un objeto tiene una velocidad vertical (`vy`), el rozamiento lo frena hasta que su velocidad vertical llega a `0`. Se parece a una aceleración vertical contraria, pero esa aceleración contraria desaparece en cuanto el objeto se detiene.

## Ejemplos #example

### Medir el tiempo de frenado #ex1

Mueve el objeto por la pantalla de arriba abajo. Usa el rozamiento (`fy`) justo para que el objeto se detenga después de `3` segundos.

```blocks
let stopTime = 0
let counting = true
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . 5 5 5 5 5 5 . . . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . . . 5 5 5 5 5 5 . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
miSprite.setStayInScreen(true)
miSprite.top = 0
miSprite.fy = 20
miSprite.vy = 60
game.onUpdateInterval(100, function () {
    if (counting) {
        stopTime += 0.1
        if (miSprite.vy == 0) {
            counting = false
            miSprite.sayText("" + stopTime + "sec", 5000, false)
        }
    }
})
```

### Objeto saltarín #ex2

Haz que un objeto se mueva de arriba abajo. Haz que salte hacia delante una vez por segundo.

```blocks
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . 5 5 5 5 5 5 . . . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . 5 5 5 5 5 5 5 5 5 5 5 5 . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . 5 5 5 5 5 5 5 5 5 5 . . . 
    . . . . . 5 5 5 5 5 5 . . . . . 
    . . . . . . . . . . . . . . . . 
    . . . . . . . . . . . . . . . . 
    `, SpriteKind.Player)
miSprite.setStayInScreen(true)
miSprite.top = 0
miSprite.fy = 60
miSprite.vy = 60
for (let index = 0; index < 3; index++) {
    miSprite.vy = 60
    pause(1000)
}
```

## Véase también #seealso

[fx](/reference/sprites/sprite/fx),
[ay](/reference/sprites/sprite/ay)
