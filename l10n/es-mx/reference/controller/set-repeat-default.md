# establecer repetición predeterminada

Establece el tiempo de los eventos de botón repetidos para todos los botones del control.

```sig
controller.setRepeatDefault(0, 0)
```

Si usas un evento de botón repetido, quizá quieras decidir cuándo y con qué frecuencia se avisa a tu juego de que se pulsa un botón cuando un botón del control se mantiene pulsado mucho tiempo. Puedes establecer el tiempo entre la primera pulsación de un botón y el momento en que tu programa se entera de que el botón está pulsado. Así decides a partir de cuánto tiempo cuenta una pulsación para tu juego. Si el jugador mantiene pulsado el botón, seguramente tu juego solo quiera enterarse de vez en cuando para hacer actualizaciones. Por eso también puedes establecer el tiempo entre los eventos que avisan a tu programa de que un botón sigue pulsado.

## Parámetros

* **delay**: el [número](/types/number) de milisegundos que se espera entre la pulsación de un botón y la recepción del evento de botón por parte del programa.
* **interval**: el [número](/types/number) de milisegundos entre varios eventos de botón mientras un botón sigue pulsado.

## Ejemplo #example

Crea un objeto con una imagen redonda. Establece el tiempo de repetición de los eventos de botón en `200` milisegundos cuando se mantiene pulsado un botón del control. Mueve el objeto hacia abajo a la derecha cuando se pulsa el botón **A**. Cuando se pulsa el botón **B**, envía el objeto más rápido en la dirección contraria.

```blocks
controller.A.onEvent(ControllerButtonEvent.Repeated, function () {
    miSprite.top += 1
    miSprite.left += 1
})
controller.B.onEvent(ControllerButtonEvent.Repeated, function () {
    miSprite.top += -4
    miSprite.left += -4
})
let miSprite: Sprite = null
miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . 7 7 7 7 7 7 . . . . .
    . . . 7 7 7 7 7 7 7 7 7 7 . . .
    . . . 7 7 7 7 7 7 7 7 7 7 . . .
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . .
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . .
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . .
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . .
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . .
    . . 7 7 7 7 7 7 7 7 7 7 7 7 . .
    . . . 7 7 7 7 7 7 7 7 7 7 . . .
    . . . 7 7 7 7 7 7 7 7 7 7 . . .
    . . . . . 7 7 7 7 7 7 . . . . .
    . . . . . . . . . . . . . . . .
    . . . . . . . . . . . . . . . .
`, SpriteKind.Player)
miSprite.top = 0
miSprite.left = 0
controller.setRepeatDefault(500, 200)
```

## Véase también #seealso

[al ocurrir evento](/reference/controller/on-event)
