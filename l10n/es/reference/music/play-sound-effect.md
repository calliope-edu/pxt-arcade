# play Sound Effect

Reproduce un sonido creado a partir de una expresión de sonido.

```sig
music.playSoundEffect("", SoundExpressionPlayMode.UntilDone)
```

Así se reproduce un objeto **[sonido](/types/sound)** creado a partir de una expresión de sonido. El sonido suena durante el tiempo que se fija en la expresión de sonido. Puede salir por el altavoz o por un pin configurado para la salida de sonido.

También puedes reproducir [efectos de sonido integrados](/reference/music/builtin-sound-effect) como `giggle`, `happy` o `twinkle`.

Tu programa puede esperar a que el sonido termine antes de hacer el siguiente paso. Para ello, pon el modo de reproducción en `until done`. Si no, usa `background` para que el programa siga enseguida después de empezar el sonido.

### ~ reminder

#### Funciona con micro:bit V2

![Imagen: solo funciona con micro:bit V2](https://makecode.com/not-found/HEAD/static/v2/v2-only.png)

Este bloque necesita el hardware [micro:bit V2](/device/v2). Si usas este bloque con una micro:bit v1, verás el código de error **927** en la pantalla.

### ~

## Parámetros

* **sound**: una [cadena](/types/string) con la expresión de sonido del sonido que quieres reproducir.
* **mode**: el modo de reproducción del sonido, `until done` o `background`.

## Ejemplos

### Sonido con onda sencilla

Reproduce durante `1` segundo el efecto de sonido de una expresión de sonido de onda senoidal.

```blocks
music.playSoundEffect(music.createSoundEffect(WaveShape.Sine, 2000, 0, 1023, 0, 1000, SoundExpressionEffect.None, InterpolationCurve.Linear), SoundExpressionPlayMode.UntilDone)
```

### Sonido con onda compleja

Reproduce un efecto de sonido con onda `triangle`, `vibrato` e interpolación `curve`.

```typescript
music.playSoundEffect(music.createSoundEffect(
    WaveShape.Triangle,
    1000,
    2700,
    255,
    255,
    500,
    SoundExpressionEffect.Vibrato,
    InterpolationCurve.Curve
    ), SoundExpressionPlayMode.UntilDone)
```

## Véase también

[create sound effect](/reference/music/create-sound-effect)
