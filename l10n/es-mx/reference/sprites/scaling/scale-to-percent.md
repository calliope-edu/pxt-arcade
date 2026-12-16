# escalar a porcentaje

Escala un objeto a un porcentaje de su tamaño original en una dirección desde un punto de anclaje.

```sig
scaling.scaleToPercent(null, 100, ScaleDirection.Uniformly, ScaleAnchor.Middle)
```

Un objeto se puede escalar a un porcentaje de su tamaño original en una dirección desde un punto de anclaje. El escalado puede hacerse solo en una dirección o el objeto se puede escalar de forma uniforme.

## Escalado uniforme

Si la dirección de escalado **direction** está fijada en `uniformly`, el objeto se escala de forma que el ancho y el alto cambian al mismo porcentaje **value**. Si un objeto medía originalmente `64` x `32` y se escala de forma uniforme al `50` por ciento, el nuevo ancho es `32` y el nuevo alto es `16`.

## Parámetros

* **sprite**: el objeto que se escala a un porcentaje de su tamaño original.
* **value**: el [número](/types/number) que indica el porcentaje al que se escala el objeto.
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

Crea un programa que pruebe cómo se agranda y se encoge un objeto en las dos direcciones. Usa los botones del control para aumentar y reducir el escalado a un porcentaje del objeto original en cada dirección. Usa el botón `A` para devolver el objeto a su tamaño original.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPercent(miSprite, 100, ScaleDirection.Uniformly, ScaleAnchor.Middle)
})
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPercent(miSprite, 200, ScaleDirection.Vertically, ScaleAnchor.Middle)
})
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPercent(miSprite, 50, ScaleDirection.Horizontally, ScaleAnchor.Middle)
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPercent(miSprite, 200, ScaleDirection.Horizontally, ScaleAnchor.Middle)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPercent(miSprite, 50, ScaleDirection.Vertically, ScaleAnchor.Middle)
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
```

## Véase también #seealso

[escalar en porcentaje](/reference/sprites/scaling/scale-by-percent)

```package
sprite-scaling
```
