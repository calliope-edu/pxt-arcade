# stop

Detiene una melodía integrada.

```sig
music.baDing.stop()
```

Si la melodía integrada está sonando, se detiene. Si vuelves a reproducir la melodía, empieza otra vez desde el principio. No continúa en el punto donde la detuviste.

Hay varias melodías integradas que puedes reproducir en tu juego. En bloques eliges una melodía de una lista desplegable. En JavaScript haces referencia en tu código a una instancia de una de las melodías integradas. Llamas a la función **stop** desde esa instancia de la melodía, así:

```typescript
music.baDing.stop()
```

## ~ hint

En la página para desarrolladores [Sound](/developer/sound) puedes ver cómo se crean las melodías para Arcade.

## ~

## Ejemplo #example

Reproduce la melodía ``power up`` en bucle sin fin. Espera 5 segundos y luego detenla.

```blocks
music.powerUp.loop()
pause(5000)
music.powerUp.stop()
```

## Véase también #seealso

[play](/reference/music/melody/play),
[play until done](/reference/music/melody/play-until-done),
[loop](/reference/music/melody/loop)

```package
mixer
```
