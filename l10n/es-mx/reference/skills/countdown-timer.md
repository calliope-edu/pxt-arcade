## Temporizador de cuenta regresiva

En muchos juegos, el jugador tiene que conseguir un objetivo en un tiempo determinado. Estos juegos tienen un temporizador que cuenta hacia atrás desde un tiempo inicial y termina una actividad o todo el juego cuando el temporizador llega a cero.

### Iniciar la cuenta regresiva

El temporizador de cuenta regresiva se ajusta e inicia con el bloque ``||info:iniciar cuenta atrás||``. El tiempo se indica en segundos. El temporizador se muestra arriba en la pantalla hasta que se acaba el tiempo.

```blocks
info.startCountdown(10)
```

### ¡Se acabó el tiempo!

Cuando el temporizador llega a cero, quizá quieras pasar a un nivel nuevo o simplemente terminar el juego. El final de la cuenta regresiva se recoge en el evento ``||info:cuando termine de la cuenta regresiva||``.

```blocks
info.onCountdownEnd(function () {
    game.setGameOverEffect(false, effects.melt)
    game.gameOver(false)
})
```

### ¡Espera, para el reloj!

Aunque la cuenta regresiva ya esté en marcha, puedes pararla. ¿Y si el jugador de tu juego consigue un objetivo a tiempo? Entonces puedes parar la cuenta regresiva y seguir el juego con una actividad nueva. Eso lo haces con ``||info:detener cuenta regresiva||``. Por ejemplo, podrías parar la cuenta regresiva cuando el jugador llegue a un sprite de comida.

```blocks
sprites.onOverlap(SpriteKind.Player, SpriteKind.Food, function (sprite, otroSprite) {
    info.stopCountdown()
})
```

### Ejemplo

En este ejemplo, el temporizador de cuenta regresiva se fija en `30` segundos y se para cuando el sprite del jugador llega a su objetivo, el sprite del mono. Si no, el juego termina.

```blocks
info.onCountdownEnd(function () {
    game.setGameOverEffect(false, effects.melt)
    game.gameOver(false)
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Player, function (sprite, otroSprite) {
    info.stopCountdown()
})
let person = sprites.create(img`
    . . . . . . . . . . . . . . . . 
    . . . . . f f f f f f . . . . . 
    . . . . f 2 f e e e e f f . . . 
    . . . f 2 2 2 f e e e e f f . . 
    . . . f e e e e f f e e e f . . 
    . . f e 2 2 2 2 e e f f f f . . 
    . . f 2 e f f f f 2 2 2 e f . . 
    . . f f f e e e f f f f f f f . 
    . . f e e 4 4 f b e 4 4 e f f . 
    . . f f e d d f 1 4 d 4 e e f . 
    . f d d f d d d d 4 e e e f . . 
    . f b b f e e e 4 e e f . . . . 
    . f b b e d d 4 2 2 2 f . . . . 
    . . f b e d d e 4 4 4 f f . . . 
    . . . f f e e f f f f f f . . . 
    . . . . f f f . . . f f . . . . 
    `, SpriteKind.Player)
let monkey = sprites.create(img`
    . . . . f f f f f . . . . . . . 
    . . . f e e e e e f . . . . . . 
    . . f d d d d e e e f . . . . . 
    . . f d d f d d e e f f . . . . 
    . c d d d f d d e e d d f . . . 
    c d e e d d d d e e b d c . . . 
    c d d d d c d d e e b d c . . . 
    c f f f f d d d e e f c f . . . 
    . f b d f f f e e e e f . . . . 
    . f d d f e f f f e e f . . . . 
    . . f f f e e e e f f f . f f . 
    . . f e e f e e e e f f . e f . 
    . f f e e e f f f f f f f e f . 
    . f b d f e e f b b f f f e f . 
    . f d d f f e e d d b f f f f . 
    . f f f f f f f f f f f f f . . 
    `, SpriteKind.Player)
person.left = 0
monkey.right = scene.screenWidth()
controller.moveSprite(person)
info.startCountdown(30)
```
