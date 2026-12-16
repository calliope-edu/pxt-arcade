# cuando botón

Ejecuta código cuando se pulsa o se suelta un botón.

```sig
controller.player2.onButtonEvent(ControllerButton.A, ControllerButtonEvent.Pressed, function () {
	
})
```

## Parámetros

* **event**: la acción del botón que se espera. Las acciones del botón (eventos) son:
> * ``pressed``: se ha pulsado el botón
> * ``released``: se suelta el botón pulsado
> * ``repeated``: este evento se repite mientras el botón esté pulsado
* **handler**: el código que se ejecuta cuando pasa algo con un botón

## Ejemplo #example

Mueve un cuadrado amarillo a un lugar al azar de la pantalla cuando se pulsa un botón.

```blocks
let yellowBox = sprites.create(img`
e e e e e e
e 1 1 1 1 e
e 1 6 6 1 e
e 1 6 6 1 e
e 1 1 1 1 e
e e e e e e
`)
controller.player2.onButtonEvent(ControllerButton.A, ControllerButtonEvent.Pressed, function () {
    yellowBox.x = Math.randomRange(3, scene.screenWidth() - 3)
    yellowBox.y = Math.randomRange(3, scene.screenHeight() - 3)
})
```

## Véase también #seealso

[botón presionado](/reference/controller/button/is-pressed)
