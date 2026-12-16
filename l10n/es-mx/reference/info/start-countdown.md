# iniciar cuenta regresiva

Inicia la cuenta regresiva del tiempo de juego. La partida actual dura ese tiempo.

```sig
info.startCountdown(0)
```

El tiempo de juego se indica en segundos. Cuando se acaba el tiempo, aparece un mensaje de "Game Over" y la partida actual termina.

## Parámetros

* **duration**: el [número](/types/number) de segundos que debe durar el juego.

## Ejemplo #example

Pon el tiempo de juego en `30` segundos.

```blocks
info.startCountdown(30)
```

## Véase también #seealso

[fijar puntaje](/reference/info/set-score),
[detener cuenta regresiva](/reference/info/stop-countdown),
[cuando termine de la cuenta regresiva](/reference/info/on-countdown-end)
