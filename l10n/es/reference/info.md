# Información

Cuenta puntos, haz que corra la cuenta atrás y lleva la cuenta de las vidas.

## Puntuación

```cards
info.setScore(0)
info.changeScoreBy(1)
info.score()
info.highScore()
```

## Número de vidas

```cards
info.setLife(0)
info.changeLifeBy(1)
info.life()
info.onLifeZero(function () {})
```

## Cuenta atrás

```cards
info.startCountdown(0)
info.stopCountdown()
info.onCountdownEnd(function () {})
```

## Multijugador

```cards
info.player1.onLifeZero(function () {})
info.player1.hasLife()
info.player1.changeLifeBy(-1)
info.player1.setLife(3)
info.player1.life()
info.player1.changeScoreBy(1)
info.player1.setScore(0)
info.player1.score()
```

## Véase también

[fijar puntaje](/reference/info/set-score),
[cambiar puntaje por](/reference/info/change-score-by),
[puntuación](/reference/info/score),
[mayor puntaje](/reference/info/high-score),
[fijar vidas](/reference/info/set-life),
[cambiar vidas](/reference/info/change-life-by),
[vidas](/reference/info/life),
[si no quedan vidas](/reference/info/on-life-zero),
[iniciar cuenta atrás](/reference/info/start-countdown),
[detener cuenta regresiva](/reference/info/stop-countdown),
[cuando termine de la cuenta regresiva](/reference/info/on-countdown-end)
