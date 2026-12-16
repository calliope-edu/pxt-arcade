# is Connected

Comprueba si un jugador está conectado al juego.

```sig
mp.isConnected(mp.playerSelector(mp.PlayerNumber.One))
```

## Parámetros

* **player**: el jugador cuyo estado de conexión se comprueba.

## Devuelve

* un valor [booleano](/types/boolean) con el estado de conexión del jugador: `true` si está conectado y `false` si está desconectado.

## Ejemplo #example

Si `player 2` ya no está conectado al juego, `player 1` gana automáticamente.

```blocks
let pressCount = 0
game.onUpdateInterval(10000, function () {
    if (mp.isConnected(mp.playerSelector(mp.PlayerNumber.Two))) {
        mp.gameOverPlayerWin(mp.playerSelector(mp.PlayerNumber.One))
    }
})
```

## Véase también #seealso

[obtener estado del jugador](/reference/multiplayer/get-player-state)

```package
multiplayer
```
