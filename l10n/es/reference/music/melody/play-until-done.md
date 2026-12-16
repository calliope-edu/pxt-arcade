# play Until Done

Reproduce una melodía integrada hasta que termine.

```sig
music.baDing.playUntilDone()
```

Hay varias melodías integradas que puedes reproducir en tu juego. En bloques eliges una melodía de una lista desplegable. En JavaScript haces referencia en tu código a una instancia de una de las melodías integradas. Llamas a la función **playUntilDone** desde esa instancia de la melodía, así:

```typescript
music.baDing.playUntilDone()
```

La parte de tu programa que llama a **playUntilDone** espera hasta que la melodía termine de sonar. Después tu código sigue. Si quieres que el código siga enseguida después de la función **playUntilDone**, puedes usar en su lugar [play](/reference/mixer/melody/play-until-done).

## ~ hint

En la página para desarrolladores [Sound](/developer/sound) puedes ver cómo se crean las melodías para Arcade.

## ~

## Parámetros

* **volume**: un volumen opcional para la melodía. El rango va de `0` a `255`. El valor por defecto es `128`.

## Ejemplos #example

### Reproducir 'BaDing' #ex1

Reproduce el sonido integrado `BaDing`.

```blocks
music.baDing.playUntilDone()
```

### Reproducir 'Power Up' bajito #ex2

Reproduce el sonido ``power up`` con un volumen de `75`.

```blocks
music.powerUp.playUntilDone(75)
```

## Véase también #seealso

[play](/reference/music/melody/play),
[loop](/reference/music/melody/loop),
[stop](/reference/music/melody/stop)

```package
mixer
```
