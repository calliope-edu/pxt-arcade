# si no quedan vidas

Ejecuta código cuando el número de vidas del jugador llegue a cero.

```sig
info.onLifeZero(function () {})
```

Si has fijado un número de vidas para tu juego, puedes hacer algo cuando el número de vidas llegue a `0`. Según las reglas de tu juego, quizás quieras terminar el juego o quitar un objeto de jugador.

Si fijas un número de vidas (con [setLife](/reference/info/set-life)) y baja hasta `0`, pero no tienes ninguna función **onLifeZero** en tu programa, el juego termina automáticamente.

## ~ hint

Cada objeto tiene su propio [tiempo de vida](/reference/sprites/sprite/lifespan). Se destruye cuando se ha fijado su tiempo de vida y luego llega a `0`. Eso es algo distinto del número de [vidas](/reference/info/life) del juego. Las vidas del juego se dan y se quitan según tus propias reglas.

## ~

## Parámetros

* **handler**: el código que se ejecuta cuando el número de vidas llega a `0`.

## Ejemplo #example

### Mensaje cuando no quedan vidas #ex1

Pon el número de vidas en `3`. En la función de actualización del juego, resta `1` vida cada segundo. Muestra un mensaje cuando el número de vidas llegue a `0`.

#### Un jugador

```blocks
info.setLife(3)
game.onUpdateInterval(1000, function() {
    info.changeLifeBy(-1)
})
info.onLifeZero(function () {
    game.showLongText("Life is zero!", DialogLayout.Bottom)
})
```

#### Multijugador

```blocks
info.player2.setLife(3)
game.onUpdateInterval(1000, function() {
    info.player2.changeLifeBy(-1)
})
info.player2.onLifeZero(function () {
    game.showLongText("Life is zero!", DialogLayout.Bottom)
})
```

### Sin vidas, fin del juego #ex2

Pon el número de vidas en `9`. Gasta todas las vidas para terminar el juego.

```blocks
info.setLife(9)
game.onUpdateInterval(300, function() {
    info.changeLifeBy(-1)
})
```

## Véase también #seealso

[vidas](/reference/info/life),
[fijar vidas](/reference/info/set-life),
[cambiar vidas](/reference/info/change-life-by)
