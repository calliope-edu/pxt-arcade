# get Player By Index

Obtén un jugador de la lista de jugadores del juego multijugador mediante un índice.

```sig
mp.getPlayerByIndex(0)
```

Puedes obtener un objeto [jugador](/types/player) del modo multijugador con un índice que indica una posición en la lista. Los índices empiezan en `0` para la primera posición de la lista y llegan hasta el número máximo de jugadores menos `1` (ahora como máximo hay `4` jugadores, así que el índice más grande de la lista es `4 - 1` = `3`).

## Parámetros

* **index**: un [número](/types/number) que es el índice del jugador en la lista multijugador.

## Devuelve

* el [jugador](/types/player) que está en la posición **index** de la lista multijugador.

## Ejemplo #example

Busca todos los jugadores con una puntuación mayor que `20` y dales un bonus de `5` puntos.

```blocks
let player: mp.Player = null
for (let index = 0; index <= 3; index++) {
    player = mp.getPlayerByIndex(index)
    if (mp.getPlayerState(player, MultiplayerState.score) > 20) {
        mp.changePlayerStateBy(player, MultiplayerState.score, 5)
    }
}
```

## Véase también #seealso

[selector de jugador](/reference/multiplayer/player-selector),
[jugador por número](/reference/multiplayer/get-player-by-number)

```package
multiplayer
```
