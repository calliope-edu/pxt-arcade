# on Score

Ejecuta código cuando la puntuación de un jugador llegue a un valor determinado.

```sig
mp.onScore(100, function (player) {})
```

## Parámetros

* **score**: un [número](/types/number) que es la puntuación que activa el evento.
* **handler**: el código que se ejecuta cuando la puntuación de un jugador llega al valor de **score**.

## Ejemplo #example

Premia con `1` vida extra a cada jugador que llegue a una puntuación de `100`.

```blocks
mp.onScore(100, function (player) {
    mp.changePlayerStateBy(player, MultiplayerState.score, 1)
})
```

## Véase también #seealso

[cuando se quede sin vidas](/reference/multiplayer/on-life-zero)

```package
multiplayer
```
