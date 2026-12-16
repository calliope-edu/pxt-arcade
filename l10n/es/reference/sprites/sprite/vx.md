# vx (propiedad)

Obtén o fija la velocidad horizontal de un objeto en píxeles por segundo.

## Obtener

Obtén la velocidad horizontal del objeto.

```block
let miSprite: Sprite = null

let horzSpeed = miSprite.vx
```
```typescript-ignorelet
horzSpeed = miSprite.vx
```

### Devuelve

* un [número](/types/number) que es la velocidad horizontal actual del objeto en píxeles por segundo.

## Fijar

Fija la velocidad horizontal del objeto.

```block
let miSprite: Sprite = null

miSprite.vx = 0
```

```typescript-ignore
miSprite.vx = 0
```

### Parámetros

* **value**: la nueva velocidad horizontal del objeto en píxeles por segundo.

## Movimiento de los objetos

Un objeto que no es un proyectil no se mueve cuando se crea. Pones el objeto en movimiento fijando su velocidad (_velocity_) en la dirección **x**, en la dirección **y** o en las dos. En la dirección **x**, el objeto se mueve hacia la derecha con un valor positivo. Para que el objeto se mueva hacia la izquierda, usa un valor negativo.

Si no sigues al objeto con la _cámara_ o no compruebas cuándo llega al borde de la pantalla, el objeto se saldrá de la pantalla.

### ~ hint

**¿Qué es en realidad la velocidad?**

La velocidad indica qué distancia recorre algo en un tiempo determinado. Un coche puede recorrer 50 kilómetros en una hora, así que se mueve a 50 kilómetros por hora (50 km/h). Un avión a reacción puede volar hasta a 913 km/h y cruzar algunos continentes en 3 o 4 horas.

En tu juego, las distancias se miden en píxeles, por eso la velocidad de un objeto se indica en _píxeles por segundo_. Si la pantalla mide 160 píxeles de ancho, un objeto con una velocidad de 40 píxeles por segundo cruza la pantalla en 4 segundos.

### ~

## Ejemplos #example

### A cada lado

Haz que un objeto se mueva hacia la derecha a `40` píxeles por segundo. Cuando llegue al borde derecho de la pantalla, envíalo de vuelta al borde izquierdo.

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
miSprite.vx = 40
game.onUpdateInterval(500, function () {
	if (miSprite.x < 0 || miSprite.x > scene.screenWidth()) {
        miSprite.vx = miSprite.vx * -1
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
miSprite.left = 0
miSprite.vx = 60
game.onUpdateInterval(1000, function () {
    if (interval == 1) {
        miSprite.vx = 0
        miSprite.say("I went " + miSprite.left + " pixels")
    }
    interval += 1
})
```

## Véase también #seealso

[vy](/reference/sprites/sprite/vy),
[cámara sigue al objeto](/reference/scene/camera-follow-sprite)