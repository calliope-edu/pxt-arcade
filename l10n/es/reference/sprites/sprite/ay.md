# ay (propiedad)

Obtén o fija la aceleración vertical de un objeto en píxeles por segundo por segundo.

## Obtener

Obtén la aceleración vertical del objeto.

```block
let miSprite: Sprite = null

let horzAccel = miSprite.ay
```

```typescript-ignorelet
horzAccel = miSprite.ay
```

### Devuelve

* un [número](/types/number) que es la aceleración vertical actual del objeto.

## Fijar

```block
let miSprite: Sprite = null

miSprite.ay = 0
```

```typescript-ignore
miSprite.ay = 0
```

### Parámetros

* **value**: la nueva aceleración vertical del objeto en píxeles por segundo por segundo.

## Aceleración vertical de los objetos

El valor de la aceleración determina lo rápido que cambia la velocidad del objeto. Con la aceleración, un objeto se mueve cada vez más rápido hacia abajo o hacia arriba. Un valor positivo aumenta la velocidad del objeto hacia abajo (`bottom`). Un valor negativo aumenta la velocidad del objeto hacia arriba (`top`).

La aceleración también se puede usar como fuerza contraria. Si un objeto se mueve hacia abajo a una velocidad determinada y actúa una aceleración vertical negativa, el objeto sigue moviéndose hacia abajo, pero cada vez más despacio. Cuando la velocidad del objeto llega a `0`, empieza a moverse hacia arriba.

### ~ hint

#### Cómo cambia la velocidad

La velocidad es la distancia que recorre un objeto en un tiempo determinado. En tu juego, las distancias se miden en píxeles, así que la velocidad de un objeto se indica en _píxeles por segundo_. La velocidad cambia cuando un objeto se _acelera_. En tu juego, un objeto se acelera en un cambio de velocidad determinado por segundo. Por eso la aceleración se mide en _píxeles por segundo por segundo_.

Si la velocidad de un objeto es ahora `0` y su aceleración se fija en `2`, después de un segundo el objeto se mueve a 2 píxeles por segundo. Después de dos segundos se mueve a 4 píxeles por segundo, y así sucesivamente.

### ~

## Ejemplos #example

### A cada lado #ex1

Acelera un objeto mientras se mueve del borde superior de la pantalla al inferior y vuelve.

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
miSprite.vy = 0
miSprite.ay = 10
game.onUpdateInterval(500, function () {
    if (miSprite.y < 0 || miSprite.y > scene.screenHeight()) {
        miSprite.vy = miSprite.vy * -1
        miSprite.ay = miSprite.ay * -1

    }
})
```

### ¿Qué velocidad tenía? #ex2

Acelera un objeto con `100`, empezando con una velocidad de `0`. Comprueba después de `1` segundo más o menos qué velocidad tenía el objeto.

```blocks
namespace SpriteKind {
    export const Example = SpriteKind.create()
}
let interval = 0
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
miSprite.vy = 0
miSprite.ay = 100
game.onUpdateInterval(1000, function () {
    if (interval == 1) {
        miSprite.say("My speed is " + miSprite.vy + " pixels/sec")
        miSprite.ay = 0
        miSprite.vy = 0
    }
    interval += 1
})
```

### Fuerza contraria #ex3

Haz que un objeto se mueva del borde superior de la pantalla hacia abajo. Aplica una aceleración en la dirección contraria para frenar el objeto y enviarlo de vuelta hacia arriba.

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
miSprite.vy = 80
miSprite.ay = -35
```

## Véase también #seealso

[ax](/reference/sprites/sprite/ax),
[vx](/reference/sprites/sprite/vx),
[vy](/reference/sprites/sprite/vy)
