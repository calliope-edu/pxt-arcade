# cuenta regresiva

Obtiene el tiempo actual de la cuenta atrás del juego.

```sig
info.countdown()
```

## Devuelve

* un [número](/types/number) que es el tiempo que le queda a la cuenta atrás del juego, en segundos.

## Ejemplo #example

Haz que un objeto muestre un aviso cuando a la cuenta atrás le queden menos de `5` segundos.

```blocks
info.startCountdown(30)
let miSprite = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . 4 4 4 . . . . 4 4 4 . . . . 
    . 4 5 5 5 e . . e 5 5 5 4 . . . 
    4 5 5 5 5 5 e e 5 5 5 5 5 4 . . 
    4 5 5 4 4 5 5 5 5 4 4 5 5 4 . . 
    e 5 4 4 5 5 5 5 5 5 4 4 5 e . . 
    . e e 5 5 5 5 5 5 5 5 e e . . . 
    . . e 5 f 5 5 5 5 f 5 e . . . . 
    . . f 5 5 5 4 4 5 5 5 f . f f . 
    . . . 4 5 5 f f 5 5 6 f f 5 f . 
    . . . f 6 6 6 6 6 6 4 f 5 5 f . 
    . . . f 5 5 5 5 5 5 5 4 5 f . . 
    . . . . f 5 4 5 f 5 f f f . . . 
    . . . . . f f f f f f f . . . . 
    `, SpriteKind.Player)
game.onUpdateInterval(500, function () {
    if (info.countdown() < 5) {
        miSprite.sayText("Short on time!")
    }
})
```

## Véase también #seealso

[iniciar cuenta atrás](/reference/info/start-countdown),
[cambiar cuenta regresiva por](/reference/info/change-countdown-by),
[cuando termine de la cuenta regresiva](/reference/info/on-countdown-end)
