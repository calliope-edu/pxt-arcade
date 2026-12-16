# escalar a píxeles

Escala un objeto desde un punto de anclaje en una dirección hasta un número de píxeles.

```sig
scaling.scaleToPixels(null, 1, ScaleDirection.Uniformly, ScaleAnchor.Middle)
```

Un objeto se puede escalar desde un punto de anclaje en una dirección hasta un número de píxeles. El escalado puede hacerse solo en la dirección elegida, o el objeto también se puede escalar de forma proporcional en la otra dirección.

## Escalado proporcional

Si la dirección de escalado es `vertically` o `horizontally` pero **proportional** está en `false`, el objeto solo se escala en la dirección elegida hasta el número de píxeles indicado en **value**. El objeto se hace más alto mientras el ancho no cambia, o se hace más ancho mientras el alto no cambia.

Si la dirección de escalado es `vertically` y el parámetro `proportional` es `true`, el ancho también aumenta en la misma proporción que el alto. Con este ajuste, si un objeto de `32` x `16` se agranda verticalmente hasta `32` píxeles, el ancho también aumenta hasta `64`. El mismo escalado proporcional pasa con el alto cuando la dirección es `horizontally`.

## Escalado uniforme

Si la dirección de escalado (**direction**) está fijada en `uniformly`, el objeto se escala de forma que el ancho y el alto sean iguales en el nuevo tamaño. Si un objeto mide ahora `64` x `16` y se escala de forma uniforme a `128`, el nuevo ancho y el nuevo alto son los dos `128`.

## Parámetros

* **sprite**: el objeto que se debe escalar a un número de píxeles.
* **value**: el [número](/types/number) de píxeles al que se debe escalar el objeto.
* **direction**: la dirección en la que se escala:
>* `horizontally` (horizontal)
>* `vertically` (vertical)
>* `uniformly` (uniforme)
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
* **proportional**: un valor [booleano](/types/boolean) que, si es `true`, escala el objeto de forma proporcional. Si es `false`, el objeto solo se escala en la dirección **direction**. Este parámetro no tiene efecto si **direction** está fijado en `uniformly`.

## Ejemplo #example

### Probador de escalado #ex1

Escribe un programa que pruebe cómo se agrandan y se encogen los objetos en las dos direcciones. Usa los botones del control para agrandar y encoger el escalado. Usa botones para poner **proportional** en `true` o `false`.

```blocks
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    proportion = false
    game.showLongText("Proportional = FALSE", DialogLayout.Bottom)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    proportion = true
    game.showLongText("Proportional = TRUE", DialogLayout.Bottom)
})
controller.left.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPixels(miSprite, pixelMin, ScaleDirection.Horizontally, ScaleAnchor.Middle, proportion)
})
controller.right.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPixels(miSprite, pixelMax, ScaleDirection.Horizontally, ScaleAnchor.Middle, proportion)
})
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPixels(miSprite, pixelMax, ScaleDirection.Vertically, ScaleAnchor.Middle, proportion)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPixels(miSprite, pixelMin, ScaleDirection.Vertically, ScaleAnchor.Middle, proportion)
})
let proportion = false
let pixelMax = 0
let pixelMin = 0
let miSprite: Sprite = null
miSprite = sprites.create(img`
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
pixelMin = miSprite.width
pixelMax = pixelMin * 5
game.showLongText("Proportional = FALSE", DialogLayout.Bottom)
```

### Probador de uniformidad #ex2

Prueba el escalado uniforme de un objeto que no es cuadrado. Usa los botones `up` y `down` del control para agrandar y encoger el escalado.

```blocks
controller.up.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPixels(miSprite, pixelMax, ScaleDirection.Uniformly, ScaleAnchor.Middle)
    info.setScore(miSprite.width)
})
controller.down.onEvent(ControllerButtonEvent.Pressed, function () {
    scaling.scaleToPixels(miSprite, pixelMin, ScaleDirection.Uniformly, ScaleAnchor.Middle)
    info.setScore(miSprite.width)
})
let pixelMax = 0
let pixelMin = 0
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
pixelMin = miSprite.height
pixelMax = pixelMin * 5
info.setScore(miSprite.width)
```

## Véase también #seealso

[escalar en píxeles](/reference/sprites/scaling/scale-by-pixels)

```package
sprite-scaling
```
