# cambiar escala

Cambia el factor de escala de un objeto aumentándolo o reduciéndolo en un valor.

```sig
sprites.create(null).changeScale(1, ScaleAnchor.Middle)
```

Puedes agrandar o encoger un objeto en una cantidad determinada a partir de su tamaño actual. Si la escala de un objeto es `2` y la cambias en `1`, el objeto ahora es `3` veces más grande que su tamaño original. El objeto se hace más pequeño si indicas un valor negativo. Si usas `-2` como valor de cambio (**value**), el nuevo tamaño del objeto es la mitad que antes.

El punto de anclaje (**anchor**) determina en qué dirección crece o se encoge el objeto. Si aumentas la escala desde el centro (`middle`), el objeto crece de forma uniforme desde su centro. Si escalas desde abajo a la izquierda (`bottom left`), el objeto crece hacia la esquina superior derecha de la pantalla.

## Parámetros

* **value**: un [número](/types/number) en el que se cambia la escala del objeto.
* **anchor**: un punto de anclaje desde el que se escala el objeto:
>* `middle` (centro)
>* `top` (arriba)
>* `left` (izquierda)
>* `right` (derecha)
>* `bottom` (abajo)
>* `top left` (arriba a la izquierda)
>* `top right` (arriba a la derecha)
>* `bottom right` (abajo a la derecha)
>* `bottom left` (abajo a la izquierda)

## Ejemplos #example

### Volver a escalar un objeto

Crea un objeto con una imagen cuadrada. Haz que el objeto crezca y se encoja sin parar en un evento de actualización del juego.

```blocks
let scaleFactor = 0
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
    if (miSprite.scale == 1) {
        scaleFactor = 1
    } else if (miSprite.scale == 7) {
        scaleFactor = -1
    }
    miSprite.changeScale(scaleFactor, ScaleAnchor.Middle)
})
```

## Véase también #seealso

[fijar escala](/reference/sprites/sprite/set-scale)
