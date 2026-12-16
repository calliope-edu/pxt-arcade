# fijar escala

Fija el factor de escala de un objeto a partir de un punto de anclaje.

```sig
sprites.create(null).setScale(1, ScaleAnchor.Middle)
```

Puedes agrandar o achicar un objeto desde su tamaño actual a un tamaño nuevo fijando un valor de escala. Si la escala de un objeto se fija en `2`, el objeto pasa a ser el doble de grande que su tamaño original. El objeto se hace más pequeño si indicas un valor negativo. Si usas `-3` como valor de escala, el objeto se hace tres veces más pequeño que su tamaño original.

El **anchor** (ancla) decide en qué dirección crece o se encoge el objeto. Si aumentas la escala desde el centro (`middle`), el objeto crece por igual desde su punto central. Si escalas desde abajo a la izquierda (`bottom left`), el objeto crece hacia la esquina superior derecha de la pantalla.

## Parámetros

* **value**: un [número](/types/number) que es el factor de escala del objeto.
* **anchor**: un punto de anclaje desde el que se escala el objeto:
>* `middle`
>* `top`
>* `left`
>* `right`
>* `bottom`
>* `top left`
>* `top right`
>* `bottom right`
>* `bottom left`

## Ejemplos #example

### Escalar en 4 direcciones

Crea un objeto con una imagen cuadrada. Haz que el objeto crezca y se encoja `3` veces hacia cada una de las 4 esquinas.

```blocks
let scaleZone = 0
let miSprite = sprites.create(img`
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    2 5 5 5 7 7 7 7 7 7 7 7 5 5 5 2 
    2 5 5 7 7 7 7 7 7 7 7 7 7 5 5 2 
    2 5 7 7 7 7 7 7 7 7 7 7 7 7 5 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 8 8 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 8 8 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 2 
    2 5 7 7 7 7 7 7 7 7 7 7 7 7 5 2 
    2 5 5 7 7 7 7 7 7 7 7 7 7 5 5 2 
    2 5 5 5 7 7 7 7 7 7 7 7 5 5 5 2 
    2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 
    `, SpriteKind.Player)
game.onUpdateInterval(500, function () {
    if (scaleZone == 0) {
        miSprite.setScale(3, ScaleAnchor.TopLeft)
    } else if (scaleZone == 1) {
        miSprite.setScale(1, ScaleAnchor.TopLeft)
    } else if (scaleZone == 2) {
        miSprite.setScale(3, ScaleAnchor.TopRight)
    } else if (scaleZone == 3) {
        miSprite.setScale(1, ScaleAnchor.TopRight)
    } else if (scaleZone == 4) {
        miSprite.setScale(3, ScaleAnchor.BottomRight)
    } else if (scaleZone == 5) {
        miSprite.setScale(1, ScaleAnchor.BottomRight)
    } else if (scaleZone == 6) {
        miSprite.setScale(3, ScaleAnchor.BottomLeft)
    } else if (scaleZone == 7) {
        miSprite.setScale(1, ScaleAnchor.BottomLeft)
    } else {
        scaleZone = -1
    }
    scaleZone += 1
})
```

## Véase también #seealso

[cambiar escala](/reference/sprites/sprite/change-scale)
