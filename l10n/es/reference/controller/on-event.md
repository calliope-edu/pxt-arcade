# al ocurrir evento

Ejecuta código cuando un jugador se conecta o se desconecta.

```sig
controller.player2.onEvent(ControllerEvent.Connected, function () {})
```

## Parámetros

* **event**: la acción de conexión que se espera. Las acciones de conexión (eventos) son:
> * ``connected``: el jugador está conectado
> * ``disconnected``: el jugador ya no está conectado
* **handler**: el código que se ejecuta cuando ocurre un evento de conexión de un jugador

## Ejemplo #example

Haz que el cuadrado amarillo muestre un mensaje cuando se conecte el jugador 2.

```blocks
let yellowBox = sprites.create(img`
e e e e e e
e 1 1 1 1 e
e 1 6 6 1 e
e 1 6 6 1 e
e 1 1 1 1 e
e e e e e e
`)
controller.player2.onEvent(ControllerEvent.Connected, function () {
    yellowBox.say("Player2 is on!")
})
```

## Véase también #seealso

[cuando botón](/reference/controller/on-button-event)
