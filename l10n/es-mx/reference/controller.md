# Controles

Reacciona a los botones del control de juego.

## ~ hint

Los botones del control están asignados a teclas del teclado cuando se juega a un juego de @boardname@ en un dispositivo con teclado. En un teclado con formato **QWERTY**, las teclas asignadas a los botones del control para un solo jugador se muestran en el diagrama de **Player #1**. Si dos jugadores usan el mismo dispositivo, se usan las teclas marcadas para **Player #2**.

![Asignación del teclado a los botones del control](https://cdn.makecode.com/blob/d3103fbe8ee470984cc0e45d0efb543ce6bebc42/static/hardware/key-assign.jpg)

## ~

## Un jugador

```cards
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {})
controller.A.isPressed()
controller.moveSprite(null, 0, 0)
controller.dx(100)
controller.dy(100)
```

## Multijugador

```cards
controller.player2.onButtonEvent(ControllerButton.A, ControllerButtonEvent.Pressed, function () {})
controller.player2.moveSprite(null)
controller.player2.onEvent(ControllerEvent.Connected, function () {})
controller.player2.isPressed(ControllerButton.A)
controller.player2.dx()
controller.player2.dy()
```

## Configuración

* [Intervalo de repetición del botón](/reference/controller/button/repeat-interval)
* [Retardo de repetición del botón](/reference/controller/button/repeat-delay)

## Véase también

[al evento](/reference/controller/button/on-event), [está pulsado](/reference/controller/button/is-pressed), [al evento de botón](/reference/controller/button/on-button-event), [mover objeto](/reference/controller/move-sprite), [dx](/reference/controller/dx), [dy](/reference/controller/dy)