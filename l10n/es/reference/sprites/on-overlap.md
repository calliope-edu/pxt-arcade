# al superponerse

Ejecuta código cuando un objeto de un tipo determinado se superpone con otro objeto.

```sig
sprites.onOverlap(0, 0, function (sprite, otroSprite) {
	
})
```

Se detecta la superposición con un objeto del mismo tipo o de otro tipo. Si quieres saber cuándo un objeto ``Player`` se superpone con un objeto ``Enemy``, fija el primer tipo de objeto en ``Player`` y el segundo tipo de objeto en **otherKind** en ``Enemy``. Por ejemplo, la superposición de dos objetos jugador la detectas fijando **kind** y **otherKind** los dos en ``Player``.

Cuando se detecta una superposición, recibes el objeto del primer tipo en el parámetro **sprite** de **handler**. El objeto del segundo tipo está en **otroSprite**.

La superposición de dos objetos se detecta cuando el primer píxel no transparente de la imagen del primer objeto se superpone con el primer píxel no transparente del segundo objeto. Si un objeto tiene activado el indicador ``ghost``, no se nota ninguna superposición con otro objeto. Además, la superposición también ocurre aunque los valores **Z** de los objetos sean distintos.

## Parámetros

* **kind**: el primer tipo de objeto que se comprueba para ver si se superpone.
* **otherKind**: el segundo tipo de objeto que se comprueba para ver si se superpone.
* **handler**: el código que se ejecuta cuando los objetos se superponen.
>* **sprite**: el primer objeto que se superpone.
>* **otroSprite**: el segundo objeto que se superpone.

## Ejemplo #example

Crea un objeto ``Ghost`` al que le disparan pelotas amarillas. Deja que las pelotas atraviesen el objeto hasta que se quite su estado de fantasma pulsando el botón **A**. Cuando el objeto ``Ghost`` está desprotegido, cada contacto con las pelotas se detecta en ``||sprites:cuando el objeto de tipo se superpone||``. Haz que las pelotas empujen al objeto ``Ghost`` fuera de la pantalla.

```blocks
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    ghost.setFlag(SpriteFlag.Ghost, false)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function (sprite, otroSprite) {
    otroSprite.setVelocity(-50, 50)
    sprite.sayText("Ouch!", 200, false)
    sprite.setPosition(sprite.x + 2, sprite.y + 2)
})
sprites.onDestroyed(SpriteKind.Player, function (sprite) {
    game.gameOver(false)
})
let proyectil: Sprite = null
let ghost: Sprite = null
ghost = sprites.create(img`
    . . . . . . d d d d d . . . . . 
    . . . d d d d 1 1 1 d d d . . . 
    . . d d 1 1 1 1 1 1 1 1 d d . . 
    . . d 1 1 1 1 1 1 1 1 1 1 d . . 
    . . d 1 1 1 1 1 1 1 1 1 1 d d . 
    . d d 1 1 1 f 1 1 1 f 1 1 1 d . 
    . d 1 1 1 1 1 1 1 1 1 1 1 1 d d 
    . d 1 1 1 1 1 1 1 1 1 1 1 1 1 d 
    . d 1 1 1 1 1 1 1 1 1 1 1 1 1 d 
    d d 1 1 1 1 1 1 f f 1 1 1 1 1 d 
    d 1 1 1 1 1 1 1 f f 1 1 1 1 1 d 
    d 1 1 1 1 1 1 1 1 1 1 1 1 1 1 d 
    d 1 1 1 1 1 1 1 d 1 1 1 1 1 1 d 
    d 1 d d d 1 1 d d d d 1 d 1 1 d 
    d d d . d d d d . . d d d d d d 
    d d . . . d d . . . . d . . d d 
    `, SpriteKind.Player)
ghost.setPosition(60, 60)
ghost.setFlag(SpriteFlag.AutoDestroy, true)
ghost.setFlag(SpriteFlag.Ghost, true)
game.onUpdateInterval(1000, function () {
    proyectil = sprites.createProjectileFromSide(img`
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . 5 5 . . . . . . . 
        . . . . . . 5 5 5 5 . . . . . . 
        . . . . . 5 5 5 5 5 5 . . . . . 
        . . . . . 5 5 5 5 5 5 . . . . . 
        . . . . . . 5 5 5 5 . . . . . . 
        . . . . . . . 5 5 . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        . . . . . . . . . . . . . . . . 
        `, 50, 50)
})
```

## Véase también #seealso

[se superpone con](/reference/sprites/sprite/overlaps-with),
[fijar indicador](/reference/sprites/sprite/set-flag)
