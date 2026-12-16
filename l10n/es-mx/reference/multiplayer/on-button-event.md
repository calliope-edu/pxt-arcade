# on Button Event

Ejecuta código cuando se pulsa o se suelta un botón del control de un jugador.

```sig
mp.onButtonEvent(mp.MultiplayerButton.B, ControllerButtonEvent.Pressed, function (player) {})
```

Puedes detectar una acción de botón en el control de un jugador y ejecutar código como respuesta. Para ello eliges un botón y un tipo de evento.

## Parámetros

* **button**: el botón cuya acción se quiere detectar:
>* botón `A`
>* botón `B`
>* flecha `up` (arriba)
>* flecha `down` (abajo)
> * flecha `left` (izquierda)
> * flecha `right` (derecha)
* **event**: el evento de botón que se quiere detectar:
> * `pressed`: se pulsa un botón o una flecha
> * `released`: se suelta un botón o una flecha
> * `repeat`: se pulsa un botón o una flecha varias veces rápido
* **handler**: el código que se ejecuta cuando ocurre el evento de botón.

## Ejemplo #example

```blocks
mp.onButtonEvent(mp.MultiplayerButton.A, ControllerButtonEvent.Pressed, function (player2) {
    mp.getPlayerSprite(player2).sayText("I'm pressed!", 500, false)
})
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.One), sprites.create(img`
    . . . . . f f f f f . . . . . . 
    . . . . f e e e e e f . . . . . 
    . . . f d d d d d d e f . . . . 
    . . f d f f d d f f d f f . . . 
    . c d d d e e d d d d e d f . . 
    . c d c d d d d c d d e f f . . 
    . c d d c c c c d d d e f f f f 
    . . c d d d d d d d e f f b d f 
    . . . c d d d d e e f f f d d f 
    . . . . f f f e e f e e e f f f 
    . . . . f e e e e e e e f f f . 
    . . . f e e e e e e f f f e f . 
    . . f f e e e e f f f f f e f . 
    . f b d f e e f b b f f f e f . 
    . f d d f f f f d d b f f f f . 
    . f f f f f f f f f f f f f . . 
    `, SpriteKind.Player))
mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).setBounceOnWall(true)
mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One)).setVelocity(40, -30)
```
## Véase también #seealso

[botón presionado](/reference/multiplayer/is-button-pressed),
[mover con botones](/reference/multiplayer/move-with-buttons)

```package
multiplayer
```
