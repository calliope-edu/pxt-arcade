# ax (propiedad)

Obtén o fija la aceleración horizontal de un objeto en píxeles por segundo por segundo.

## Obtener

Obtén la aceleración horizontal del objeto.

```block
let miSprite: Sprite = null

let horzAccel = miSprite.ax
```

```typescript-ignorelet
horzAccel = miSprite.ax
```

### Devuelve

* un [número](/types/number) que es la aceleración horizontal actual del objeto.

## Fijar

```block
let miSprite: Sprite = null

miSprite.ax = 0
```

```typescript-ignore
miSprite.ax = 0
```

### Parámetros

* **value**: la nueva aceleración horizontal del objeto en píxeles por segundo por segundo.

## Aceleración horizontal de los objetos

El valor de la aceleración determina lo rápido que cambia la velocidad del objeto. Con la aceleración, un objeto se mueve cada vez más rápido hacia la derecha o hacia la izquierda. Un valor positivo aumenta la velocidad del objeto hacia la derecha (`right`). Un valor negativo aumenta la velocidad del objeto hacia la izquierda (`left`).

La aceleración también se puede usar como fuerza contraria. Si un objeto se mueve hacia la derecha a una velocidad determinada y actúa una aceleración horizontal negativa, el objeto sigue moviéndose hacia la derecha, pero cada vez más despacio. Cuando la velocidad del objeto llega a `0`, empieza a moverse hacia la izquierda.

### ~ hint

#### Cómo cambia la velocidad

La velocidad es la distancia que recorre un objeto en un tiempo determinado. En tu juego, las distancias se miden en píxeles, así que la velocidad de un objeto se indica en _píxeles por segundo_. La velocidad cambia cuando un objeto se _acelera_. En tu juego, un objeto se acelera en un cambio de velocidad determinado por segundo. Por eso la aceleración se mide en _píxeles por segundo por segundo_.

Si la velocidad de un objeto es ahora `0` y su aceleración se fija en `2`, después de un segundo el objeto se mueve a 2 píxeles por segundo. Después de dos segundos se mueve a 4 píxeles por segundo, y así sucesivamente.

### ~

## Ejemplos #example

### A cada lado #ex1

Acelera un objeto mientras se mueve del borde izquierdo de la pantalla al derecho y vuelve.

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
miSprite.vx = 0
miSprite.ax = 10
game.onUpdateInterval(500, function () {
    if (miSprite.x < 0 || miSprite.x > scene.screenWidth()) {
        miSprite.vx = miSprite.vx * -1
        miSprite.ax = miSprite.ax * -1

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
miSprite.left = 0
miSprite.vx = 0
miSprite.ax = 100
game.onUpdateInterval(1000, function () {
    if (interval == 1) {
        miSprite.say("My speed is " + miSprite.vx + " pixels/sec")
        miSprite.ax = 0
        miSprite.vx = 0
    }
    interval += 1
})
```

### Fuerza contraria #ex3

Haz que un objeto se mueva del borde izquierdo de la pantalla al derecho. Aplica una aceleración en la dirección contraria para frenar el objeto y enviarlo de vuelta hacia la izquierda.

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
miSprite.vx = 100
miSprite.ax = -35
```

## Véase también #seealso

[ay](/reference/sprites/sprite/ay),
[vx](/reference/sprites/sprite/vx),
[vy](/reference/sprites/sprite/vy)
