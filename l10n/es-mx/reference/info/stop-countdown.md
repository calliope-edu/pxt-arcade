# detener cuenta regresiva

Detiene la cuenta regresiva, pero el juego sigue.

```sig
info.stopCountdown()
```

Si detienes el temporizador, el juego sigue, pero ya no hay límite de tiempo. No puedes continuar la cuenta regresiva desde el tiempo anterior. Tienes que volver a iniciar la cuenta regresiva para poner otra vez un límite de tiempo al juego.

## Ejemplo #example

Pon el tiempo de juego en `30` segundos. Espera `5` segundos, detén la cuenta regresiva, espera `2` segundos y termina el juego.

```blocks
info.startCountdown(30)
pause(5000)
info.stopCountdown()
pause(2000)
game.gameOver(false)
```

## Véase también #seealso

[iniciar cuenta regresiva](/reference/info/start-countdown),
[cuando termine de la cuenta regresiva](/reference/info/on-countdown-end)
