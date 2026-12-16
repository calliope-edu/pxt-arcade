# loop

Reproduce una melodía integrada en bucle sin fin.

```sig
music.baDing.loop()
```

Una melodía se reproduce y se repite una y otra vez hasta que se detiene con la función [stop](/reference/music/melody/stop).

Hay varias melodías integradas que puedes reproducir en tu juego. En bloques eliges una melodía de una lista desplegable. En JavaScript haces referencia en tu código a una instancia de una de las melodías integradas. Llamas a la función **loop** desde esa instancia de la melodía, así:

```typescript
music.baDing.loop()
```

Tu programa sigue ejecutándose en cuanto la melodía empieza a sonar en bucle.

## ~ hint

En la página para desarrolladores [Sound](/developer/sound) puedes ver cómo se crean las melodías para Arcade.

## ~

## Parámetros

* **volume**: un volumen opcional para la melodía en bucle. El rango va de `0` a `255`. El valor por defecto es `128`.

## Ejemplos #example

### 'BaDing' en bucle #ex1

Reproduce el sonido integrado `BaDing` en bucle sin fin.

```blocks
music.baDing.loop()
```

### 'Power Up' a todo volumen en bucle #ex2

Reproduce el sonido ``power up`` con un volumen de `255`.

```blocks
music.powerUp.loop(255)
```

## Véase también #seealso

[play](/reference/music/melody/play),
[play until done](/reference/music/melody/play-until-done),
[stop](/reference/music/melody/stop)

```package
mixer
```
