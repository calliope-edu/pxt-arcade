# create Sound Effect

Crea una cadena de expresión de sonido para un efecto de sonido.

```sig
music.createSoundEffect(WaveShape.Sine, 2000, 0, 1023, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear)
```

Una expresión de sonido es una serie de parámetros que describen un **[efecto de sonido](/types/sound-effect)** que dura un tiempo determinado. Estos parámetros fijan una forma de onda básica, un rango de frecuencias, el volumen y los efectos. Los datos del sonido se crean como un objeto [efecto de sonido](/types/sound-effect) y luego se pueden [reproducir](/reference/music/play) por el altavoz, los auriculares o en un pin de salida.

## Parámetros

* **waveShape**: la forma básica de la onda:
>* `sine`: onda senoidal
>* `sawtooth`: onda de diente de sierra
>* `triangle`: onda triangular
>* `square`: onda cuadrada
>* `noise`: onda de ruido aleatorio
* **startFrequency**: un [número](/types/number) que indica la frecuencia de la onda al principio de la expresión de sonido.
* **endFrequency**: un [número](/types/number) que indica la frecuencia de la onda al final de la expresión de sonido.
* **startVolume**: un [número](/types/number) para el volumen inicial de la expresión de sonido.
* **endVolume**: un [número](/types/number) para el volumen final de la expresión de sonido.
* **duration**: un [número](/types/number) para la duración de la expresión de sonido en milisegundos.
* **effect**: un efecto que se añade a la onda. Son estos:
>* `tremolo`: añade pequeñas variaciones de volumen a la expresión de sonido.
>* `vibrato`: añade pequeñas variaciones de frecuencia a la expresión de sonido.
>* `warble`: parecido a `vibrato`, pero con variaciones de frecuencia más rápidas.
* **interpolation**: controla lo rápido que cambia la frecuencia en la expresión de sonido.
>* `linear`: la frecuencia cambia de forma uniforme durante toda la duración.
>* `curve`: la frecuencia cambia más rápido al principio y más despacio hacia el final.
>* `logarithmic`: la frecuencia cambia muy rápido justo al principio del sonido.

## Devuelve

* un objeto [soundEffect](/types/sound-effect) con los parámetros del efecto de sonido que quieres.

## Ejemplos

### Sonido de onda senoidal

Crea una cadena de expresión de sonido y asígnala a una variable. Reproduce el sonido de la expresión de sonido.

```blocks
let mySound = music.createSoundEffect(WaveShape.Sine, 2000, 0, 1023, 0, 500, SoundExpressionEffect.None, InterpolationCurve.Linear)
music.playSoundEffect(mySound, SoundExpressionPlayMode.UntilDone)
```

### Sonido con onda compleja

Crea una expresión de sonido con onda `triangle`, `vibrato` e interpolación `curve`. Reproduce el sonido hasta que termine.

```typescript
let mySound = music.createSoundEffect(
    WaveShape.Triangle,
    1000,
    2700,
    255,
    255,
    500,
    SoundExpressionEffect.Vibrato,
    InterpolationCurve.Curve
    )
music.playSoundEffect(mySound, SoundExpressionPlayMode.UntilDone)
```

## Véase también

[reproducir](/reference/music/play)
