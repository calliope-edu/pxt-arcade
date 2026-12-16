# on Life Zero

Ejecuta código cuando las vidas de un jugador lleguen a cero.

```sig
mp.onLifeZero(function (player) {})
```

## Parámetros

* **handler**: el código que se ejecuta cuando las vidas de un jugador llegan a `0`.

## Ejemplo #example

Haz que el objeto del jugador muestre una llamada de socorro cuando sus vidas lleguen a cero.

```blocks
mp.onLifeZero(function (player) {
    mp.getPlayerSprite(player).sayText("Medic, help!!!")
})
```
## Véase también #seealso

[cuando puntuación](/reference/multiplayer/on-score)

```package
multiplayer
```
