# cuando termine de la cuenta regresiva

Ejecuta código cuando la cuenta atrás del juego llegue a cero.

```sig
info.onCountdownEnd(function () {})
```

Si quieres hacer algo en cuanto el tiempo de la cuenta atrás llegue a `0`, puedes poner código en la función **onCountdownEnd**. Quizás no quieras que el juego termine cuando la cuenta atrás llegue a `0`, sino reiniciar el tiempo o empezar de nuevo con otro tiempo. Depende de las reglas que quieras poner en tu juego.

Si has iniciado la cuenta atrás del juego (con [startCountdown](/reference/info/start-countdown)) y baja hasta `0`, pero no tienes ninguna función **onCountdownEnd** en tu programa, el juego termina automáticamente.

## Parámetros

* **handler**: el código que se ejecuta cuando el temporizador del juego llega a `0`.

## Ejemplo #example

### Mensaje cuando el tiempo llega a cero #ex1

Inicia la cuenta atrás con `3` segundos. Muestra un mensaje cuando la cuenta atrás llegue a `0`.

```blocks
info.startCountdown(3)
info.onCountdownEnd(function () {
    game.showLongText("Timer count is zero!", DialogLayout.Bottom)
})
```

### Se acabó el tiempo, fin del juego #ex2

Pon el tiempo de juego en `5` segundos. Deja que se acabe el tiempo y termina el juego.

```blocks
info.startCountdown(5)
```

## Véase también #seealso

[iniciar cuenta atrás](/reference/info/start-countdown),
[detener cuenta regresiva](/reference/info/stop-countdown)
