# cambiar cuenta regresiva por

Aumenta o disminuye el tiempo actual de la cuenta regresiva del juego en esta cantidad.

```sig
info.changeCountdownBy(0)
```

El tiempo actual de la cuenta regresiva aumenta en el valor del cambio si es mayor que cero (positivo). Si el número es menor que cero (negativo), la cuenta regresiva disminuye en ese valor.

## Parámetros

* **value**: un [número](/types/number) de segundos que cambia la cuenta regresiva.

## Ejemplo #example

Disminuye el tiempo de la cuenta regresiva del juego en `3` segundos.

```blocks
info.changeCountdown(-3)
```

## Véase también #seealso

[cuenta regresiva](/reference/info/score),
[cuando termine de la cuenta regresiva](/reference/info/on-countdown-end)
