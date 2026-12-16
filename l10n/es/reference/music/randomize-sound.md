# sonido aleatorio

Crea un sonido nuevo parecido al original, pero con algunas diferencias.

```sig
music.randomizeSound(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear))
```

En el nuevo efecto de sonido, algunos parámetros del efecto original cambian al azar, así que suena distinto al sonido original.

## Parámetros

* **sound**: el [efecto de sonido](/types/sound-effect) original.

## Devuelve

* un nuevo [efecto de sonido](/types/sound-effect) con algunas diferencias respecto al **sound** original.

## Ejemplo

Cambia al azar un efecto de sonido de onda sinusoidal y reprodúcelo.

```blocks
music.play(music.randomizeSound(music.createSoundEffect(WaveShape.Sine, 5000, 0, 255, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear)), music.PlaybackMode.UntilDone)
```

## Véase también

[reproducir](/reference/music/play),
[crear efecto de sonido](/reference/music/create-sound-effect)
