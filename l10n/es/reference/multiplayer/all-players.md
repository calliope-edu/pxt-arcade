# all Players

Obtén todos los jugadores de la lista de jugadores del juego multijugador.

```sig
mp.allPlayers()
```

Si quieres acceder a la lista de todos los jugadores del juego, puedes obtener la lista completa como un arreglo.

## Devuelve

* una lista de [jugadores](/types/player) con todos los jugadores del juego multijugador.

## Ejemplo #example

Busca todos los jugadores cuya puntuación sea mayor que `20` y dales un bonus de `5` puntos.

```blocks
for (let player of mp.allPlayers()) {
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
