# play

Reproduce una melodía integrada.

```sig
music.baDing.play()
```

Hay varias melodías integradas que puedes reproducir en tu juego. En bloques eliges una melodía de una lista desplegable. En JavaScript haces referencia en tu código a una instancia de una de las melodías integradas. Llamas a la función **play** desde esa instancia de la melodía, así:

```typescript
music.baDing.play()
```

Tu programa sigue ejecutándose en cuanto la melodía empieza a sonar. Si quieres que el código espere después de la función **play**, puedes usar en su lugar [playUntilDone](/reference/mixer/melody/play-until-done).

## ~ hint

En la página para desarrolladores [Sound](/developer/sound) puedes ver cómo se crean las melodías para Arcade.

## ~

## Parámetros

* **volume**: un volumen opcional para la melodía. El rango va de `0` a `255`. El valor por defecto es `128`.

## Ejemplos #example

### Reproducir 'BaDing' #ex1

Reproduce el sonido integrado `BaDing`.

```blocks
music.baDing.play()
```

### Reproducir 'Power Up' a todo volumen #ex2

Reproduce el sonido ``power up`` con un volumen de `255`.

```blocks
music.powerUp.play(255)
```

## Véase también #seealso

[play until done](/reference/music/melody/play-until-done),
[loop](/reference/music/melody/loop),
[stop](/reference/music/melody/stop)

```package
mixer
```
