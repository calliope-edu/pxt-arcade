# tiene vidas

```sig
info.player2.hasLife()
```

Devuelve ``true`` (verdadero) si el número de vidas del jugador es mayor que cero.

## Devuelve

* un [valor booleano](/types/boolean) que es ``true`` si al jugador todavía le quedan vidas. Si no, devuelve ``false``.

## Ejemplo #Example

Quita una vida al jugador cada `100` milisegundos. Cuando las vidas del jugador lleguen a 0, termina el juego antes de tiempo.

```blocks
info.player2.setLife(20)
game.onUpdate(function () {
    if (info.player2.hasLife() == false) {
        game.gameOver(false)
    }
}) 

game.onUpdateInterval(100, function () {
    info.player2.changeLifeBy(-1)
})
```

## Véase también

[cambiar vidas](/reference/info/change-life-by),
[si no quedan vidas](/reference/info/on-life-zero)
