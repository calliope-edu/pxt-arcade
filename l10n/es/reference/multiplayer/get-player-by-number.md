# get Player By Number

Obtén un jugador por su número de jugador.

```sig
mp.getPlayerByNumber(0)
```

En lugar de usar un [selector de jugador](/reference/multiplayer/player-selector), se devuelve un [jugador](/types/player) para un **número** de jugador. Los números de jugador empiezan en `1` y llegan hasta el número máximo de jugadores (ahora `4`).

## Parámetros

* **number**: un [número](/types/number) de jugador.

## Devuelve

* el [jugador](/types/player) que corresponde a **number**.

## Ejemplo #example

Dale a `player 4` `5` vidas más.

```blocks
mp.changePlayerStateBy(mp.getPlayerByNumber(4), MultiplayerState.life, 5)
```

## Véase también #seealso

[selector de jugador](/reference/multiplayer/player-selector),
[jugador por índice](/reference/multiplayer/get-player-by-index)

```package
multiplayer
```
