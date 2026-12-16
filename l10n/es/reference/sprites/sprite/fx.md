# fx (propiedad)

Obtén o fija el rozamiento que frena el movimiento de un objeto en dirección horizontal.

## Obtener

Obtén el rozamiento horizontal del objeto.

```block
let miSprite: Sprite = null

let horzAccel = miSprite.fx
```

```typescript-ignorelet
horzAccel = miSprite.fx
```

### Devuelve

* un [número](/types/number) que es el rozamiento horizontal actual del objeto.

## Fijar

Fija el rozamiento horizontal del objeto.

```block
let miSprite: Sprite = null

miSprite.fx = 0
```

```typescript-ignore
miSprite.fx = 0
```

### Parámetros

* **value**: el nuevo rozamiento horizontal que frena el movimiento del objeto, en píxeles por segundo por segundo.

## Rozamiento horizontal de los objetos

El rozamiento es una fuerza que frena el movimiento de un objeto. Si un objeto tiene una velocidad horizontal (`vx`), el rozamiento lo frena hasta que su velocidad horizontal llega a `0`. Se parece a una aceleración horizontal contraria, pero esa aceleración contraria desaparece en cuanto el objeto se detiene.

## Ejemplos #example

### Medir el tiempo de frenado #ex1

Mueve el objeto por la pantalla de izquierda a derecha. Usa el rozamiento (`fx`) justo para que el objeto se detenga después de `3` segundos.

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
miSprite.left = 0
miSprite.fx = 30
miSprite.vx = 90
game.onUpdateInterval(100, function () {
    if (counting) {
        stopTime += 0.1
        if (miSprite.vx == 0) {
            counting = false
            miSprite.sayText("" + stopTime + "sec", 5000, false)
        }
    }
})
```

### Objeto saltarín #ex2

Haz que un objeto se mueva de izquierda a derecha. Haz que salte hacia la derecha una vez por segundo.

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
miSprite.left = 0
miSprite.fx = 80
miSprite.vx = 80
for (let index = 0; index < 3; index++) {
    miSprite.vx = 80
    pause(1000)
}
```

## Véase también #seealso

[fy](/reference/sprites/sprite/fy),
[ax](/reference/sprites/sprite/ax)
