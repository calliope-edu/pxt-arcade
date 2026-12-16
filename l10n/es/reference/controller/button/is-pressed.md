# is Pressed

Comprueba si un botón está pulsado ahora mismo o no.

```sig
controller.A.isPressed()
```

## Devuelve

* un valor [booleano](types/boolean): `true` si el botón está pulsado, `false` si el botón no está pulsado.

## Ejemplo #example

Mueve un cuadrado amarillo al azar por la pantalla mientras el botón ``A`` esté pulsado.

### Un jugador

```blocks
let yellowBox = sprites.create(img`
e e e e e e
e 1 1 1 1 e
e 1 6 6 1 e
e 1 6 6 1 e
e 1 1 1 1 e
e e e e e e
`)
game.onUpdate(function () {
    if (controller.A.isPressed()) {
        yellowBox.x = Math.randomRange(3, scene.screenWidth() - 3)
        yellowBox.y = Math.randomRange(3, scene.screenHeight() - 3)
    }
})
```

### Multijugador

```blocks
let yellowBox = sprites.create(img`
e e e e e e
e 1 1 1 1 e
e 1 6 6 1 e
e 1 6 6 1 e
e 1 1 1 1 e
e e e e e e
`)
game.onUpdate(function () {
    if (controller.player2.isPressed(ControllerButton.A)) {

        yellowBox.x = Math.randomRange(3, scene.screenWidth() - 3)
        yellowBox.y = Math.randomRange(3, scene.screenHeight() - 3)
    }
})
```

## Véase también #seealso

[al evento](/reference/controller/button/on-event)
