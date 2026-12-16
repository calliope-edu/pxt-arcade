# vy (propiedad)

Obtén o fija la velocidad vertical de un objeto en píxeles por segundo.

## Obtener

Obtén la velocidad vertical del objeto.

```block
let miSprite: Sprite = null

let vertSpeed = miSprite.vy
```
```typescript-ignorelet
vertSpeed = miSprite.vy
```

### Devuelve

* un [número](/types/number) que es la velocidad vertical actual del objeto en píxeles por segundo.

## Fijar

```block
let miSprite: Sprite = null

miSprite.vy = 0
```

```typescript-ignore
miSprite.vy = 0
```

### Parámetros

* **value**: la nueva velocidad vertical del objeto en píxeles por segundo.

## Movimiento de los objetos

Un objeto que no es un proyectil no se mueve cuando se crea. Pones el objeto en movimiento fijando su velocidad (_velocity_) en la dirección **x**, en la dirección **y** o en las dos. En la dirección **y**, el objeto se mueve hacia abajo con un valor positivo. Para que el objeto se mueva hacia arriba, usa un valor negativo.

Si no sigues al objeto con la _cámara_ o no compruebas cuándo llega al borde de la pantalla, el objeto se saldrá de la pantalla.

### ~ hint

**¿Qué es en realidad la velocidad?**

La velocidad indica qué distancia recorre algo en un tiempo determinado. Un coche puede recorrer 50 kilómetros en una hora, así que se mueve a 50 kilómetros por hora (50 km/h). Un avión a reacción puede volar hasta a 913 km/h y cruzar algunos continentes en 3 o 4 horas.

En tu juego, las distancias se miden en píxeles, por eso la velocidad de un objeto se indica en _píxeles por segundo_. Si la pantalla mide 120 píxeles de alto, un objeto con una velocidad de 40 píxeles por segundo cruza la pantalla en 3 segundos.

### ~

## Ejemplos #example

### A cada lado

Haz que un objeto se mueva hacia abajo a `40` píxeles por segundo. Cuando llegue al borde inferior de la pantalla, envíalo de vuelta al borde superior.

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
	if (miSprite.y < 0 || miSprite.y > scene.screenWidth()) {
        miSprite.vy = miSprite.vy * -1
    }
})
```

### ¿Cuántos píxeles ha recorrido?

Pon un objeto en movimiento. Después de más o menos `1` segundo, comprueba cuánto se ha movido el objeto.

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
miSprite.vy = 60
game.onUpdateInterval(1000, function () {
    if (interval == 1) {
        miSprite.vy = 0
        miSprite.say("I went " + miSprite.top + " pixels")
    }
    interval += 1
})
```

## Véase también #seealso

[vx](/reference/sprites/sprite/vx),
[cámara sigue al objeto](/reference/scene/camera-follow-sprite)