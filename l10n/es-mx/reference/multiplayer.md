# Multijugador

## Objeto

```cards
mp.setPlayerSprite(mp.playerSelector(mp.PlayerNumber.Two), sprites.create(img``))
mp.getPlayerSprite(mp.playerSelector(mp.PlayerNumber.One))
```

## Información

```cards
mp.playerSelector(mp.PlayerNumber.One)
mp.setPlayerState(mp.playerSelector(mp.PlayerNumber.One), MultiplayerState.score, 0)
mp.getPlayerState(mp.playerSelector(mp.PlayerNumber.One), MultiplayerState.score)
mp.changePlayerStateBy(mp.playerSelector(mp.PlayerNumber.One), MultiplayerState.score, 0)
mp.getPlayerByIndex(0)
mp.getPlayerByNumber(0)
```

## Control del juego

```cards
mp.gameOverPlayerWin(mp.playerSelector(mp.PlayerNumber.One))
mp.setPlayerIndicatorsVisible(true)
```

## Controles

```cards
mp.isButtonPressed(mp.playerSelector(mp.PlayerNumber.One), mp.MultiplayerButton.A)
mp.moveWithButtons(mp.playerSelector(mp.PlayerNumber.One))
mp.onButtonEvent(mp.MultiplayerButton.B, ControllerButtonEvent.Pressed, function (player) {})
```

## Eventos

```cards
mp.onLifeZero(function (player) {})
mp.onScore(100, function (player) {})
mp.onControllerEvent(ControllerEvent.Connected, function (player) {})
```

## Véase también

[fijar sprite del jugador](/reference/multiplayer/set-player-sprite), [sprite del jugador](/reference/multiplayer/get-player-sprite),
[selector de jugador](/reference/multiplayer/player-selector), [fijar estado del jugador](/reference/multiplayer/set-player-state), [obtener estado del jugador](/reference/multiplayer/get-player-state),
[cambiar estado del jugador por](/reference/multiplayer/change-player-state-by), [jugador por índice](/reference/multiplayer/get-player-by-index),
[jugador por número](/reference/multiplayer/get-player-by-number), [fin del juego, gana el jugador](/reference/multiplayer/game-over-player-win),
[fijar indicadores de jugador](/reference/multiplayer/set-player-indicators-visible), [botón presionado](/reference/multiplayer/is-button-pressed),
[mover con botones](/reference/multiplayer/move-with-buttons), [cuando botón](/reference/multiplayer/on-button-event),
[cuando se quede sin vidas](/reference/multiplayer/on-life-zero), [cuando puntaje](/reference/multiplayer/on-score),
[cuando evento del control](/reference/multiplayer/on-controller-event)

```package
multiplayer
```
