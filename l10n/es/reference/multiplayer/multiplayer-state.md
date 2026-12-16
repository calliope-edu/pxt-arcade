# multiplayer State

Obtén el valor de un identificador de estado del jugador.

```sig
mp._multiplayerState(0)
```

Para gestionar los distintos estados multijugador, se les asigna un _tipo_. Es un valor que identifica uno de los estados de un [jugador](/types/player). Los estados multijugador de tu juego podrían estar definidos así:

```typescript-ignore
namespace MultiplayerState {
    export const score = create()
    export const life = create()
}
```

En bloques se usa un identificador del tipo de estado para crear un elemento que se puede asignar a una variable o usar como parámetro:

```block
let lifeState = MultiplayerState.life
```

En bloques puedes añadir tus propios identificadores a la lista de estados multijugador. Imagina que quieres dar 'gemas' a los jugadores como premio durante el juego. Si añades `gems` a la lista de estados, también se añade una nueva constante de estado llamada `gems` al código de tu proyecto:

```typescript-ignore
namespace MultiplayerState {
    export const gems = create()
}
```

Ahora puedes fijar valores de estado para el número de `gems` que le das a un jugador.

```blocks
namespace MultiplayerState {
    export const gems = create()
}
mp.setPlayerState(mp.playerSelector(mp.PlayerNumber.One), MultiplayerState.gems, 6)
```

## Parámetros

* **kind**: el identificador del estado multijugador cuyo valor se obtiene.

## Devuelve

* un valor para un identificador de estado del jugador.

## Véase también #seealso

[fijar estado del jugador](/reference/multiplayer/set-player-state)

```package
multiplayer
```
