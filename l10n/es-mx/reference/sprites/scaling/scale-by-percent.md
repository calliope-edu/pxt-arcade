# escalar en porcentaje

Escala un objeto en un porcentaje de su tamaño actual en una dirección desde un punto de anclaje.

```sig
scaling.scaleByPercent(null, 50, ScaleDirection.Uniformly, ScaleAnchor.Middle)
```

Un objeto se puede escalar en un porcentaje de su tamaño original en una dirección desde un punto de anclaje. El escalado puede hacerse solo en una dirección o el objeto se puede escalar de forma uniforme.

## Escalado uniforme

Si la dirección de escalado **direction** está fijada en `uniformly`, el objeto se escala de forma que el ancho y el alto cambian en el mismo porcentaje **value**. Si un objeto mide ahora `64` x `32` y se escala de forma uniforme en `50` por ciento, el nuevo ancho es `32` y el nuevo alto es `16`.

## Parámetros

* **sprite**: el objeto que se escala en un porcentaje de su tamaño original.
* **value**: el [número](/types/number) que indica el porcentaje en que se escala el objeto.
* **direction**: la dirección del escalado:
>* `horizontally`
>* `vertically`
>* `uniformly`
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

## Ejemplo #example

### Probador de escalado #ex1

Crea un programa que pruebe el escalado de un objeto agrandándolo y encogiéndolo de forma uniforme. Usa los botones del control para aumentar y reducir el escalado de un objeto en un porcentaje de su tamaño actual.

```blocks
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleByPercent(miSprite, -50, ScaleDirection.Uniformly, ScaleAnchor.Middle)
    info.setScore(miSprite.width)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleByPercent(miSprite, 50, ScaleDirection.Uniformly, ScaleAnchor.Middle)
    info.setScore(miSprite.width)
})
let miSprite: Sprite = null
miSprite = sprites.create(img`
    22222222222222222222222222222222
    25557777777777777777777777775552
    25577777777777777777777777777552
    25777777777777777777777777777752
    27777777777777777777777777777772
    27777777777777777777777777777772
    27777777777777777777777777777772
    27777777777777888877777777777772
    27777777777777888877777777777772
    27777777777777777777777777777772
    27777777777777777777777777777772
    27777777777777777777777777777772
    25777777777777777777777777777752
    25577777777777777777777777777552
    25557777777777777777777777775552
    22222222222222222222222222222222
    `, SpriteKind.Player)
info.setScore(miSprite.width)
```

## Véase también #seealso

[escalar a porcentaje](/reference/sprites/scaling/scale-to-percent)

```package
sprite-scaling
```
